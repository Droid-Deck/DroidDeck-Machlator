# Patches

Applied with `git am`, in name order, on top of `BASE.env`'s commit. Each entry gives `source`, where the patch was
taken from (pinned to a commit), and `upstream`, the pull request that submits it to Machlator. A patch without an
upstream pull request still needs one. The format is Armada's (`packages/machlator` in armada-os/armada), so patches
move between the two queues as they are.

- `patches/0001-linux-replace-the-cloud-s-home-only-from-the-copy-th.patch`
  source: https://github.com/K1rAQu/Machlator/commit/220a24697a366b3f915cc4798de8090817a3cebd
  upstream: https://github.com/K1rAQu/Machlator/pull/23
- `patches/0002-ci-linux-test-cloud-sync-between-two-devices-against.patch`
  source: https://github.com/K1rAQu/Machlator/commit/a0e23de78636e87799533bfe902fe53fe06a7755
  upstream: https://github.com/K1rAQu/Machlator/pull/23
- `patches/0003-linux-keep-the-user-s-Vulkan-layers-visible-to-the-r.patch`
  source: https://github.com/armada-os/armada/blob/6a914420519ca994f40266170c3ec6e7ace7393f/packages/machlator/patches/0003-linux-keep-the-user-s-Vulkan-layers-visible-to-the-r.patch
  upstream: https://github.com/K1rAQu/Machlator/pull/40
- `patches/0004-linux-offer-HDR-output-when-the-panel-supports-it.patch`
  source: https://github.com/armada-os/armada/blob/6a914420519ca994f40266170c3ec6e7ace7393f/packages/machlator/patches/0004-linux-offer-HDR-output-when-the-panel-supports-it.patch
  upstream: https://github.com/K1rAQu/Machlator/pull/41
- `patches/0005-graphics-no-indexed-draw-split-for-Turnip-on-msm.patch`
  source: https://github.com/armada-os/armada/blob/6a914420519ca994f40266170c3ec6e7ace7393f/packages/machlator/patches/0005-graphics-no-indexed-draw-split-for-Turnip-on-msm.patch
  upstream: https://github.com/K1rAQu/Machlator/pull/43
- `patches/0006-darwin-accept-thread-stacks-below-the-host-s-minimum.patch`
  source: https://github.com/armada-os/armada/blob/939a05a6e371b60283e2da5ffebb472273ddb16d/packages/machlator/patches/0006-darwin-accept-thread-stacks-below-the-host-s-minimum.patch
- `patches/0007-audio-ignore-a-second-dispose-of-an-AudioUnit.patch`
  source: https://github.com/armada-os/armada/blob/939a05a6e371b60283e2da5ffebb472273ddb16d/packages/machlator/patches/0007-audio-ignore-a-second-dispose-of-an-AudioUnit.patch
- `patches/0008-darwin-present-a-case-insensitive-volume.patch`
  source: https://github.com/armada-os/armada/blob/939a05a6e371b60283e2da5ffebb472273ddb16d/packages/machlator/patches/0008-darwin-present-a-case-insensitive-volume.patch
- `patches/0009-cpu-run-acquire-loads-as-LDAR.patch`
  source: https://github.com/armada-os/armada/blob/939a05a6e371b60283e2da5ffebb472273ddb16d/packages/machlator/patches/0009-cpu-run-acquire-loads-as-LDAR.patch
- `patches/0010-graphics-poll-swapchain-acquires-with-timeout-0.patch`
  source: https://github.com/armada-os/armada/blob/939a05a6e371b60283e2da5ffebb472273ddb16d/packages/machlator/patches/0010-graphics-poll-swapchain-acquires-with-timeout-0.patch
