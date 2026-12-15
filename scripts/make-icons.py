#!/usr/bin/env python3
# SPDX-License-Identifier: MPL-2.0
"""Regenerate Antikolt's raster icons from the vector sources.

    python3 scripts/make-icons.py          # write every asset
    python3 scripts/make-icons.py --check  # verify sizes/frames without writing

Sources:
    assets/antikolt.svg         the main icon (32 px and up: Windows, Linux, MSIX tiles)
    assets/antikolt-small.svg   the simplified 16/24 px companion (panel/title-bar legibility)

Outputs:
    assets/antikolt.ico                       16, 24, 32, 48, 64, 128, 256 (PNG-compressed frames)
    packaging/linux/icons/antikolt-*.png      16, 24, 32, 48, 64, 128, 256, 512
    packaging/msix/assets/*.png               Store/tile/splash images

Requires Python 3 with `cairosvg` and `Pillow` (development-time only; the build does not need them).
"""
from __future__ import annotations

import argparse
import io
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAIN_SVG = ROOT / "assets" / "antikolt.svg"
SMALL_SVG = ROOT / "assets" / "antikolt-small.svg"
ICO = ROOT / "assets" / "antikolt.ico"
LINUX_DIR = ROOT / "packaging" / "linux" / "icons"
MSIX_DIR = ROOT / "packaging" / "msix" / "assets"

LINUX_SIZES = (16, 24, 32, 48, 64, 128, 256, 512)
ICO_SIZES = (16, 24, 32, 48, 64, 128, 256)
MSIX_SIZES = {
    "Square150x150Logo.png": 150,
    "Square44x44Logo.png": 44,
    "StoreLogo.png": 50,
}
TILE_ASSETS = {
    # name: (width, height, icon side)
    "Wide310x150Logo.png": (310, 150, 106),
    "SplashScreen.png": (620, 300, 176),
}


def _deps():
    try:
        import cairosvg
        from PIL import Image, ImageDraw, ImageFilter
    except ImportError as exc:  # pragma: no cover - developer tool
        raise SystemExit(
            "make-icons.py needs Python packages cairosvg and Pillow: "
            "python3 -m pip install cairosvg Pillow"
        ) from exc
    return cairosvg, Image, ImageDraw, ImageFilter


def _svg_for(size: int) -> Path:
    return SMALL_SVG if size <= 24 else MAIN_SVG


def _render(svg: Path, size: int) -> bytes:
    cairosvg, _, _, _ = _deps()
    return cairosvg.svg2png(url=str(svg), output_width=size, output_height=size)


def _render_file(svg: Path, size: int, out: Path) -> None:
    out.write_bytes(_render(svg, size))


def write_ico(frames: list[tuple[int, bytes]]) -> None:
    """Write a Vista+ ICO: PNG-compressed frames, one directory entry each."""
    header = struct.pack("<HHH", 0, 1, len(frames))
    offset = 6 + 16 * len(frames)
    entries = []
    for size, png in frames:
        dimension = 0 if size >= 256 else size
        entries.append(
            struct.pack("<BBBBHHII", dimension, dimension, 0, 0, 1, 32, len(png), offset)
        )
        offset += len(png)
    ICO.write_bytes(header + b"".join(entries) + b"".join(png for _, png in frames))


def _vertical_gradient(width: int, height: int, top: tuple[int, int, int], bottom: tuple[int, int, int], Image):
    strip = Image.new("RGB", (1, height))
    for y in range(height):
        t = y / max(1, height - 1)
        strip.putpixel((0, y), tuple(round(a + (b - a) * t) for a, b in zip(top, bottom)))
    return strip.resize((width, height), Image.Resampling.BILINEAR).convert("RGBA")


def _tile(width: int, height: int, icon_side: int, Image, ImageDraw, ImageFilter):
    """A full-bleed dark tile with the icon centred on a soft accent glow and a light shadow."""
    _, _, _, _ = _deps()
    background = _vertical_gradient(width, height, (44, 56, 72), (17, 21, 27), Image)
    glow = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    cx, cy = width / 2, height / 2
    radius = icon_side * 0.72
    ImageDraw.Draw(glow).ellipse(
        (cx - radius, cy - radius * 0.92, cx + radius, cy + radius * 0.92),
        fill=(93, 146, 242, 70),
    )
    glow = glow.filter(ImageFilter.GaussianBlur(icon_side * 0.22))
    background = Image.alpha_composite(background, glow)

    icon = Image.open(io.BytesIO(_render(MAIN_SVG, icon_side))).convert("RGBA")
    shadow = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    shadow_icon = Image.new("RGBA", icon.size, (0, 0, 0, 0))
    shadow_icon.putalpha(icon.getchannel("A").point(lambda value: int(value * 0.35)))
    shadow.paste(shadow_icon, ((width - icon_side) // 2, (height - icon_side) // 2 + max(2, icon_side // 28)))
    shadow = shadow.filter(ImageFilter.GaussianBlur(icon_side * 0.06))
    background = Image.alpha_composite(background, shadow)
    background.alpha_composite(icon, ((width - icon_side) // 2, (height - icon_side) // 2))
    return background


def generate() -> None:
    cairosvg, Image, ImageDraw, ImageFilter = _deps()

    LINUX_DIR.mkdir(parents=True, exist_ok=True)
    for size in LINUX_SIZES:
        _render_file(_svg_for(size), size, LINUX_DIR / f"antikolt-{size}.png")
    for old in LINUX_DIR.glob("antikolt-*.png"):
        if old.name not in {f"antikolt-{size}.png" for size in LINUX_SIZES}:
            old.unlink()

    write_ico([(size, _render(_svg_for(size), size)) for size in ICO_SIZES])

    for name, size in MSIX_SIZES.items():
        _render_file(MAIN_SVG, size, MSIX_DIR / name)
    for name, (width, height, icon_side) in TILE_ASSETS.items():
        _tile(width, height, icon_side, Image, ImageDraw, ImageFilter).save(MSIX_DIR / name)


def _png_size(data: bytes) -> tuple[int, int]:
    _, Image, _, _ = _deps()
    with Image.open(io.BytesIO(data)) as image:
        return image.size


def check() -> int:
    _, Image, _, _ = _deps()
    failures = 0

    def report(ok: bool, what: str) -> None:
        nonlocal failures
        print(f"{'ok  ' if ok else 'FAIL'} {what}")
        if not ok:
            failures += 1

    report(MAIN_SVG.exists() and SMALL_SVG.exists(), "vector sources assets/antikolt.svg + antikolt-small.svg")
    for size in LINUX_SIZES:
        path = LINUX_DIR / f"antikolt-{size}.png"
        ok = path.exists() and _png_size(path.read_bytes()) == (size, size)
        report(ok, f"{path.relative_to(ROOT)} = {size}x{size}")

    if ICO.exists():
        data = ICO.read_bytes()
        _, kind, count = struct.unpack_from("<HHH", data, 0)
        found = []
        frames_ok = kind == 1 and count == len(ICO_SIZES)
        for index in range(count):
            width, height, _, _, planes, bpp, size, offset = struct.unpack_from("<BBBBHHII", data, 6 + 16 * index)
            dim = width or 256
            png = data[offset : offset + size]
            found.append(dim)
            frames_ok = frames_ok and (height or 256) == dim and planes == 1 and bpp == 32
            frames_ok = frames_ok and _png_size(png) == (dim, dim)
        report(frames_ok and tuple(found) == ICO_SIZES, f"{ICO.relative_to(ROOT)} frames {found}")
    else:
        report(False, f"{ICO.relative_to(ROOT)} missing")

    for name, size in MSIX_SIZES.items():
        path = MSIX_DIR / name
        report(path.exists() and _png_size(path.read_bytes()) == (size, size), f"{path.relative_to(ROOT)} = {size}x{size}")
    for name, (width, height, _) in TILE_ASSETS.items():
        path = MSIX_DIR / name
        report(path.exists() and _png_size(path.read_bytes()) == (width, height), f"{path.relative_to(ROOT)} = {width}x{height}")

    print("icons=ok" if failures == 0 else f"icons=FAILED ({failures})")
    return 0 if failures == 0 else 1


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="verify the outputs, do not write")
    args = parser.parse_args()
    if not args.check:
        generate()
        print("icons generated from assets/antikolt.svg + assets/antikolt-small.svg")
    return check()


if __name__ == "__main__":
    sys.exit(main())
