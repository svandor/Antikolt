#!/usr/bin/env python3
# SPDX-License-Identifier: MPL-2.0
"""Regenerate Antikolt's logo, icon and store artwork from the supplied base image.

    python3 scripts/make-icons.py          # derive sources and write every asset
    python3 scripts/make-icons.py --check  # verify sizes/frames without writing

Sources:
    assets/source/antikolt-medallion-base.jpg   the supplied astrolabe + wordmark base
    assets/antikolt-emblem-small.svg            hand-simplified 16 px medallion

Derived and written:
    assets/antikolt-emblem.png                  circular medallion, transparent corners (1024²)
    assets/antikolt-logo.png                    horizontal lockup, transparent (1600×560)
    assets/antikolt.ico                         16, 20, 24, 32, 40, 48, 64, 128, 256 (PNG frames)
    packaging/linux/icons/antikolt-*.png        16..512, native sizes for panels/tray/title bars
    packaging/msix/assets/*.png                 Store/tile/splash images

Requires Python 3 with `cairosvg` and `Pillow` (development-time only; the build does not need them).
"""
from __future__ import annotations

import argparse
import io
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / "assets" / "source" / "antikolt-medallion-base.jpg"
EMBLEM = ROOT / "assets" / "antikolt-emblem.png"
LOGO = ROOT / "assets" / "antikolt-logo.png"
SMALL_SVG = ROOT / "assets" / "antikolt-emblem-small.svg"
ICO = ROOT / "assets" / "antikolt.ico"
LINUX_DIR = ROOT / "packaging" / "linux" / "icons"
MSIX_DIR = ROOT / "packaging" / "msix" / "assets"

# Pixel boxes in the 2048×2048 base image (measured from its content, see the S172 log).
EMBLEM_CROP = (329, 222, 1717, 1610)
EMBLEM_CIRCLE = 635          # emblem rim radius in the crop (~1388 px square)
WORDMARK_CROP = (500, 1640, 1546, 1925)

LINUX_SIZES = (16, 22, 24, 28, 32, 36, 40, 48, 56, 64, 72, 96, 128, 192, 256, 512)
ICO_SIZES = (16, 20, 24, 32, 40, 48, 64, 128, 256)

# MSIX: the plain app-icon images are transparent; the tiles/splash use a dark plate + artwork.
MSIX_ICONS = {
    "Square44x44Logo.png": 44,
    "StoreLogo.png": 50,
}
MSIX_TILES = {
    # name: (width, height, artwork, artwork width)
    "Square150x150Logo.png": (150, 150, "emblem", 128),
    "Wide310x150Logo.png": (310, 150, "logo", 268),
    "SplashScreen.png": (620, 300, "logo", 520),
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


def _render_small(size: int) -> bytes:
    cairosvg, _, _, _ = _deps()
    return cairosvg.svg2png(url=str(SMALL_SVG), output_width=size, output_height=size)


def _png_bytes(image) -> bytes:
    buffer = io.BytesIO()
    image.save(buffer, format="PNG")
    return buffer.getvalue()


def _emblem(size: int):
    """The detailed medallion. Below 48 px a light unsharp mask keeps the compass readable after the
    large downscale; above it the base image already has enough pixels."""
    _, Image, _, ImageFilter = _deps()
    with Image.open(EMBLEM) as source:
        image = source.convert("RGBA").resize((size, size), Image.Resampling.LANCZOS)
    if size <= 48:
        image = image.filter(ImageFilter.UnsharpMask(radius=0.5, percent=70, threshold=2))
    return image


def _icon_png(size: int) -> bytes:
    # 16 px is the one size where the detailed texture turns into noise, so it keeps the hand-simplified
    # vector. From 22 px up the real medallion is used: that is the size the tray, the title bar and the
    # task manager ask for at 1.25-1.5 display scaling, and the 24px simplified coin read as a different,
    # lower-quality mark there (S173).
    if size <= 16:
        return _render_small(size)
    return _png_bytes(_emblem(size))


def _alpha_lut() -> list[int]:
    """Luminance → alpha for the wordmark: the base background sits around 30–36, the gold above 80."""
    lut = []
    for value in range(256):
        alpha = max(0.0, min(1.0, (value - 36.0) / (80.0 - 36.0)))
        alpha = alpha * alpha * (3.0 - 2.0 * alpha)  # smoothstep, no hard pixel edge
        lut.append(int(round(alpha * 255)))
    return lut


def derive_sources() -> None:
    """Cut the medallion and the wordmark out of the base image and write the two source PNGs."""
    _, Image, ImageDraw, _ = _deps()
    with Image.open(BASE) as base:
        base = base.convert("RGB")

        emblem = base.crop(EMBLEM_CROP).convert("RGBA").resize(
            (1024, 1024), Image.Resampling.LANCZOS
        )
        # A circular mask drawn at 4× and downsized keeps the rim smooth at every icon size.
        scale = 4
        mask = Image.new("L", (1024 * scale, 1024 * scale), 0)
        radius = EMBLEM_CIRCLE * 1024 / (EMBLEM_CROP[2] - EMBLEM_CROP[0]) * scale
        centre = 1024 * scale / 2
        ImageDraw.Draw(mask).ellipse(
            (centre - radius, centre - radius, centre + radius, centre + radius), fill=255
        )
        emblem.putalpha(mask.resize((1024, 1024), Image.Resampling.LANCZOS))
        emblem.save(EMBLEM)

        wordmark = base.crop(WORDMARK_CROP).convert("RGBA")
        alpha = base.crop(WORDMARK_CROP).convert("L").point(_alpha_lut())
        wordmark.putalpha(alpha)

        logo = Image.new("RGBA", (1600, 560), (0, 0, 0, 0))
        logo.alpha_composite(emblem.resize((460, 460), Image.Resampling.LANCZOS), (70, 50))
        logo.alpha_composite(wordmark.resize((980, 267), Image.Resampling.LANCZOS), (560, 146))
        logo.save(LOGO)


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


def _tile(width: int, height: int, artwork: str, artwork_width: int, Image, ImageDraw, ImageFilter):
    """A dark, softly lit plate with the emblem (square tile) or the horizontal lockup centred."""
    background = _vertical_gradient(width, height, (43, 35, 28), (17, 14, 12), Image)
    glow = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    gx, gy = width / 2, height / 2
    rx, ry = width * 0.42, height * 0.46
    ImageDraw.Draw(glow).ellipse((gx - rx, gy - ry, gx + rx, gy + ry), fill=(190, 120, 56, 54))
    background = Image.alpha_composite(background, glow.filter(ImageFilter.GaussianBlur(width * 0.10)))

    art = _emblem(artwork_width) if artwork == "emblem" else Image.open(LOGO).convert("RGBA")
    if artwork == "logo":
        art = art.resize((artwork_width, round(artwork_width * art.height / art.width)), Image.Resampling.LANCZOS)

    shadow = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    shadow_art = Image.new("RGBA", art.size, (0, 0, 0, 0))
    shadow_art.putalpha(art.getchannel("A").point(lambda value: int(value * 0.32)))
    shadow.paste(
        shadow_art,
        ((width - art.width) // 2, (height - art.height) // 2 + max(2, artwork_width // 34)),
    )
    background = Image.alpha_composite(
        background, shadow.filter(ImageFilter.GaussianBlur(max(2, artwork_width * 0.035)))
    )
    background.alpha_composite(art, ((width - art.width) // 2, (height - art.height) // 2))
    return background


def generate() -> None:
    _, Image, ImageDraw, ImageFilter = _deps()
    derive_sources()

    LINUX_DIR.mkdir(parents=True, exist_ok=True)
    for size in LINUX_SIZES:
        (LINUX_DIR / f"antikolt-{size}.png").write_bytes(_icon_png(size))
    for old in LINUX_DIR.glob("antikolt-*.png"):
        if old.name not in {f"antikolt-{size}.png" for size in LINUX_SIZES}:
            old.unlink()

    write_ico([(size, _icon_png(size)) for size in ICO_SIZES])

    for name, size in MSIX_ICONS.items():
        _emblem(size).save(MSIX_DIR / name)
    for name, (width, height, artwork, artwork_width) in MSIX_TILES.items():
        _tile(width, height, artwork, artwork_width, Image, ImageDraw, ImageFilter).save(MSIX_DIR / name)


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

    report(BASE.exists() and SMALL_SVG.exists(), "sources assets/source/antikolt-medallion-base.jpg + antikolt-emblem-small.svg")
    report(EMBLEM.exists() and _png_size(EMBLEM.read_bytes()) == (1024, 1024), "assets/antikolt-emblem.png = 1024x1024")
    report(LOGO.exists() and _png_size(LOGO.read_bytes()) == (1600, 560), "assets/antikolt-logo.png = 1600x560")

    for size in LINUX_SIZES:
        path = LINUX_DIR / f"antikolt-{size}.png"
        report(path.exists() and _png_size(path.read_bytes()) == (size, size), f"{path.relative_to(ROOT)} = {size}x{size}")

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

    for name, size in MSIX_ICONS.items():
        path = MSIX_DIR / name
        report(path.exists() and _png_size(path.read_bytes()) == (size, size), f"{path.relative_to(ROOT)} = {size}x{size}")
    for name, (width, height, _, _) in MSIX_TILES.items():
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
        print("icons generated from assets/source/antikolt-medallion-base.jpg")
    return check()


if __name__ == "__main__":
    sys.exit(main())
