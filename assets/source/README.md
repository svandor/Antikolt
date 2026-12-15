<!-- SPDX-License-Identifier: MPL-2.0 -->
# Logo and icon sources

`antikolt-medallion-base.jpg` is the supplied AI-generated base image (astrolabe medallion + wordmark).

`python3 scripts/make-icons.py` derives from it:

- `assets/antikolt-emblem.png` — the medallion cut out as a transparent circle (1024×1024);
- `assets/antikolt-logo.png` — the horizontal lockup (emblem + wordmark, transparent, 1600×560);
- `assets/antikolt.ico`, `packaging/linux/icons/antikolt-*.png` and the MSIX tiles/splash.

The 16/24 px icons use the hand-simplified `assets/antikolt-emblem-small.svg` instead, so the compass
stays readable when the detailed texture would become noise.
