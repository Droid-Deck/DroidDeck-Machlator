# DroidDeck-Machlator

[Machlator](https://github.com/K1rAQu/Machlator) runs a game's macOS arm64 build on Android and on arm64 Linux. This
repository builds its arm64 Linux Steam compatibility tool for DroidDeck. It pins an upstream release, applies a short
queue of patches that upstream has not released yet, and publishes the result. DroidDeck downloads the published
tool into its `machlator` add-on pack.

It is not a fork. Upstream moves fast (several versions a day), and nearly every fix belongs there. Here we keep
only what DroidDeck needs before upstream ships it, and each patch is dropped once an upstream release carries it.

## Layout

| Path | What it is |
|---|---|
| `BASE.env` | The upstream release (`MACHLATOR_TAG`) and its commit that the patches apply to. |
| `RELEASE.env` | `VERSION`, `<upstream version>-<revision>`, such as `0.4.12-1`. |
| `patches/` | `git format-patch` files, applied with `git am` in name order. |
| `PATCHES.md` | For each patch: where it came from and the upstream pull request that submits it. |
| `tools/apply.sh` | Checks out upstream at `BASE.env`'s commit and applies the queue. |
| `tools/bump.py` | Moves to a new upstream release and drops the patches it already carries. |

The queue uses the same format as Armada's (`packages/machlator` in
[armada-os/armada](https://github.com/armada-os/armada)). Armada also ships this tool, so patches can be copied
between the two queues unchanged. Credit the author and record the source in `PATCHES.md`.

## Building

```sh
tools/apply.sh src
cd src && linux/build.sh --package --version "$(. ../RELEASE.env && echo "$VERSION")"
```

`linux/build.sh` builds upstream's cross image from `linux/docker` (glibc, aarch64, libc++ in the NDK's namespace) and
writes `linux/out/machlator-linux-arm64.tar.gz`: one `machlator/` folder holding the runtime, its `version` and
Steam's tool files. The **Build** workflow does the same on every pull request and push, runs upstream's Steam Cloud
test, and keeps the tarball as the `machlator-linux-arm64` artifact.

## Contributing a fix

1. Fix it in Machlator and open a pull request at
   [K1rAQu/Machlator](https://github.com/K1rAQu/Machlator). Upstream asks us to look after the Linux tool, so Linux
   host fixes go there too.
2. To ship it before upstream releases it, open a pull request here. It should add the commit as a patch
   (`git format-patch -1 <commit>` from a tree made by `tools/apply.sh`, renamed to the next number) and an entry in
   `PATCHES.md` with its `source` and `upstream`.
3. A patch that only DroidDeck needs is a sign the change belongs in DroidDeck instead (its `machlator-tool` launcher
   and `steam-compatibility` live in DroidDeck's `tools/linuxfs/overlay`). DroidDeck uses only the runtime binary
   and `version` from the tarball.

## When upstream releases

The **Upstream** workflow runs daily. When upstream has a release newer than `BASE.env`, it opens a
"Machlator vX.Y.Z is out" issue listing which patches that release already carries, which still apply, and which need
a rebase. It also builds upstream `main` without patches, so a runtime change that breaks the Linux build fails here
before it reaches a release.

To move:

```sh
tools/bump.py vX.Y.Z   # rewrites BASE.env and RELEASE.env (revision 1), drops patches upstream carries
tools/apply.sh src     # rebase any patch it reported: fix it in src, git format-patch, replace the file
```

Open a pull request and wait for Build to pass. Test the tarball on a device: swap it into
`/usr/local/lib/droiddeck-machlator/machlator` in a running session and start a Mac game through Steam.

## Releasing

Raise `VERSION` in `RELEASE.env` (only the revision, for a change to the queue alone), merge, then run the
**Release** workflow on `main`. It publishes `v<VERSION>` with `machlator-linux-arm64.tar.gz`, its `.sha256`, and
release notes listing the patches.

Then pin it in DroidDeck. The release notes give the three lines for `tools/packs/machlator/release.env`. The new
tool reaches players in the next DroidDeck release, whose add-on pack is pinned by checksum in the APK.

## License

Machlator is MIT licensed (`LICENSE` and `THIRD_PARTY_NOTICES.md` in the tarball). The patches are under the same
license as the code they change.
