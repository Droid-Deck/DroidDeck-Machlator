#!/usr/bin/env python3
"""Moves the patch queue to another upstream release.

    tools/bump.py v0.4.20            rewrite BASE.env and RELEASE.env, drop the patches upstream carries
    tools/bump.py latest --report    print what a move to upstream's latest release would do, change nothing

A patch is dropped when it reverses cleanly on the new release, or when it does not apply and the upstream pull request
PATCHES.md names for it was merged into that release. Any other patch that does not apply is reported, and the command
fails: rebase it on the new release by hand (tools/apply.sh, then git format-patch).
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATCHES = ROOT / "patches"
INDEX = ROOT / "PATCHES.md"


def env(path: Path) -> dict:
    out = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if "=" in line and not line.lstrip().startswith("#"):
            k, v = line.split("=", 1)
            out[k.strip()] = v.strip()
    return out


def github(path: str):
    req = urllib.request.Request(f"https://api.github.com/{path}", headers={"Accept": "application/vnd.github+json"})
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def git(*args, cwd=None, check=True) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *args], cwd=cwd, check=check, text=True, capture_output=True)


def upstream_prs() -> dict:
    """patches/<name> -> (owner/repo, number) of its upstream pull request, from PATCHES.md."""
    prs, current = {}, None
    for line in INDEX.read_text(encoding="utf-8").splitlines():
        m = re.match(r"- `patches/([^`]+)`", line)
        if m:
            current = m.group(1)
            continue
        m = re.match(r"\s+upstream: https://github.com/([^/]+/[^/]+)/pull/(\d+)", line)
        if m and current:
            prs[current] = (m.group(1), int(m.group(2)))
    return prs


def merged_into(repo: str, number: int, commit: str) -> bool:
    try:
        pr = github(f"repos/{repo}/pulls/{number}")
        if not pr.get("merged_at"):
            return False
        status = github(f"repos/{repo}/compare/{pr['merge_commit_sha']}...{commit}")["status"]
        return status in ("ahead", "identical")
    except Exception as error:  # noqa: BLE001 - an unreachable API only loses the hint
        print(f"could not check {repo}#{number}: {error}", file=sys.stderr)
        return False


def drop_from_index(names: set) -> None:
    out, skip = [], False
    for line in INDEX.read_text(encoding="utf-8").splitlines(keepends=True):
        m = re.match(r"- `patches/([^`]+)`", line)
        if m:
            skip = m.group(1) in names
        elif not line.startswith((" ", "\t")):
            skip = False
        if not skip:
            out.append(line)
    INDEX.write_text("".join(out), encoding="utf-8", newline="\n")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("tag", help="an upstream release tag, or latest")
    ap.add_argument("--report", action="store_true", help="print a Markdown report and change nothing")
    args = ap.parse_args()

    base = env(ROOT / "BASE.env")
    repo = base["MACHLATOR_REPO"]
    tag = github(f"repos/{repo}/releases/latest")["tag_name"] if args.tag == "latest" else args.tag
    if not re.fullmatch(r"v\d+(\.\d+)*", tag):
        sys.exit(f"{tag} is not a vX.Y.Z release tag")

    work = Path(tempfile.mkdtemp())
    try:
        src = work / "src"
        git("init", "-q", str(src))
        git("fetch", "-q", "--depth=1", f"https://github.com/{repo}.git", f"refs/tags/{tag}", cwd=src)
        git("checkout", "-q", "--detach", "FETCH_HEAD", cwd=src)
        commit = git("rev-parse", "HEAD", cwd=src).stdout.strip()

        prs = upstream_prs()
        kept, dropped, failed = [], [], []
        ident = {**os.environ, "GIT_COMMITTER_NAME": "DroidDeck", "GIT_COMMITTER_EMAIL": "droiddeck@users.noreply.github.com"}
        for patch in sorted(PATCHES.glob("*.patch")):
            if git("apply", "--check", "-R", str(patch), cwd=src, check=False).returncode == 0:
                dropped.append((patch.name, "upstream carries it"))
                continue
            am = subprocess.run(["git", "am", "-q", str(patch)], cwd=src, env=ident, text=True, capture_output=True)
            if am.returncode == 0:
                kept.append(patch.name)
                continue
            git("am", "--abort", cwd=src, check=False)
            pr = prs.get(patch.name)
            if pr and merged_into(*pr, commit):
                dropped.append((patch.name, f"{pr[0]}#{pr[1]} is merged into {tag}"))
            else:
                failed.append(patch.name)
    finally:
        shutil.rmtree(work, ignore_errors=True)

    version = tag[1:] + "-1"
    lines = [f"Moving to {repo} {tag} ({commit}), release {version}:", ""]
    lines += [f"- drop `{n}`: {why}" for n, why in dropped]
    lines += [f"- keep `{n}`: applies" for n in kept]
    lines += [f"- **rebase `{n}`**: does not apply" for n in failed]
    print("\n".join(lines))
    if args.report:
        return 0

    base_file = ROOT / "BASE.env"
    base_file.write_text(
        base_file.read_text(encoding="utf-8")
        .replace(f"MACHLATOR_TAG={base['MACHLATOR_TAG']}", f"MACHLATOR_TAG={tag}")
        .replace(f"MACHLATOR_COMMIT={base['MACHLATOR_COMMIT']}", f"MACHLATOR_COMMIT={commit}"),
        encoding="utf-8", newline="\n")
    release = ROOT / "RELEASE.env"
    text = re.sub(r"(?m)^VERSION=.*$", f"VERSION={version}", release.read_text(encoding="utf-8"))
    release.write_text(text, encoding="utf-8", newline="\n")
    for name, _ in dropped:
        (PATCHES / name).unlink()
    drop_from_index({n for n, _ in dropped})
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
