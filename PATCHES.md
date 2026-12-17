# Patches

Applied with `git am`, in name order, on top of `BASE.env`'s commit. Each entry gives `source`, where the patch was
taken from (pinned to a commit), and `upstream`, the pull request that submits it to Machlator. A patch without an
upstream pull request still needs one. The format is Armada's (`packages/machlator` in armada-os/armada), so patches
move between the two queues as they are.

- `patches/0001-linux-a-freed-block-glibc-had-mapped-stays-readable-.patch`
  source: https://github.com/xXJSONDeruloXx/machlator/commit/4eab239
  upstream: https://github.com/K1rAQu/Machlator/pull/68
- `patches/0002-linux-the-package-carries-a-decode-only-FFmpeg-8-for.patch`
  source: https://github.com/xXJSONDeruloXx/machlator/commit/155fc19
  upstream: https://github.com/K1rAQu/Machlator/pull/63
- `patches/0003-vulkan-name-the-engine-Machlator-in-the-application-.patch`
  source: https://github.com/xXJSONDeruloXx/machlator/commit/4c478a8
  upstream: https://github.com/K1rAQu/Machlator/pull/64
- `patches/0004-game-stubs-for-patched-instructions-go-in-any-free-g.patch`
  source: https://github.com/xXJSONDeruloXx/machlator/commit/53c8226
  upstream: https://github.com/K1rAQu/Machlator/pull/69
