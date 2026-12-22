# Patches

Applied with `git am`, in name order, on top of `BASE.env`'s commit. Each entry gives `source`, where the patch was
taken from (pinned to a commit), and `upstream`, the pull request that submits it to Machlator. A patch without an
upstream pull request still needs one. The format is Armada's (`packages/machlator` in armada-os/armada), so patches
move between the two queues as they are.

- `patches/0001-metal-honor-sRGB-CAMetalLayer-pixelFormat-on-direct-.patch`
  source: https://github.com/K1rAQu/Machlator/commit/e1ae448 (Kevin Hester)
  upstream: https://github.com/K1rAQu/Machlator/pull/128, merged after v0.5.38
- `patches/0002-PR-128-follow-up-no-sRGB-swapchain-on-Android-or-wit.patch`
  source: https://github.com/K1rAQu/Machlator/commit/2439b49 (K1rAQu)
  upstream: on main after v0.5.38, the follow-up to https://github.com/K1rAQu/Machlator/pull/128
- `patches/0003-darwin-translate-macOS-locale-categories-and-keep-wi.patch`
  source: this repository (maxjivi05)
  upstream: not submitted yet
