#!/usr/bin/env bash
# Checks out upstream Machlator into DIR and applies patches/ in name order.
#   tools/apply.sh DIR                 BASE.env's commit with every patch
#   tools/apply.sh DIR REF             another upstream ref (a tag, a branch or a commit) with every patch
#   tools/apply.sh DIR REF --upstream  REF alone
set -euo pipefail
root=$(cd "$(dirname "$0")/.." && pwd)
# shellcheck source=../BASE.env
source "$root/BASE.env"

dir=${1:?usage: tools/apply.sh DIR [REF] [--upstream]}
ref=${2:-$MACHLATOR_COMMIT}
patched=1
[ "${3:-}" = --upstream ] && patched=0

rm -rf "$dir"
git init -q "$dir"
git -C "$dir" fetch -q --depth=1 "https://github.com/$MACHLATOR_REPO.git" "$ref"
git -C "$dir" checkout -q --detach FETCH_HEAD
echo "upstream $MACHLATOR_REPO $ref: $(git -C "$dir" rev-parse HEAD)"
[ "$patched" = 1 ] || exit 0

shopt -s nullglob
for patch in "$root"/patches/*.patch; do
  if ! GIT_COMMITTER_NAME=DroidDeck GIT_COMMITTER_EMAIL=droiddeck@users.noreply.github.com \
      git -C "$dir" am -q "$patch"; then
    git -C "$dir" am --abort || true
    echo "patches/${patch##*/} does not apply to $ref" >&2
    exit 1
  fi
  echo "applied ${patch##*/}"
done
