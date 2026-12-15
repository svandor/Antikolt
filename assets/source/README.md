<!-- SPDX-License-Identifier: MPL-2.0 -->
# Logo and icon sources

`antikolt-medallion-base.jpg` is the supplied AI-generated base image (astrolabe medallion + wordmark).

`python3 scripts/make-icons.py` derives from it:

- `assets/antikolt-emblem.png` — the medallion cut out as a transparent circle (1024×1024);
- `assets/antikolt-logo.png` — the horizontal lockup (emblem + wordmark, transparent, 1600×560);
- `assets/antikolt.ico`, `packaging/linux/icons/antikolt-*.png` and the MSIX tiles/splash.

The 16 px icon uses the hand-simplified `assets/antikolt-emblem-small.svg`; from 22 px up every icon is
the detailed medallion. The small raster sizes get a light unsharp mask so the compass survives the
downscale. The hicolor set carries native sizes for panels, trays and title bars (16, 22, 24, 28, 32, 36,
40, 48, 56, 64, 72, 96, 128, 192, 256, 512), and the ICO adds 20/40 for Windows.
