#!/usr/bin/env python3
"""Generate depth maps and Magic Eye style autostereograms."""

from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

try:
    from scipy.ndimage import gaussian_filter
except ImportError:  # pragma: no cover - fallback for minimal environments.
    gaussian_filter = None


def make_sample_depth_map(width: int = 900, height: int = 520) -> Image.Image:
    """Create a simple grayscale depth map: black is far, white is near."""
    canvas = Image.new("L", (width, height), 0)
    draw = ImageDraw.Draw(canvas)

    cx, cy = width // 2, height // 2
    size = min(width, height)

    draw.ellipse(
        (
            cx - int(size * 0.28),
            cy - int(size * 0.28),
            cx + int(size * 0.28),
            cy + int(size * 0.28),
        ),
        fill=185,
    )
    draw.rounded_rectangle(
        (
            cx - int(size * 0.12),
            cy - int(size * 0.42),
            cx + int(size * 0.12),
            cy + int(size * 0.08),
        ),
        radius=int(size * 0.05),
        fill=235,
    )
    draw.polygon(
        [
            (cx - int(size * 0.34), cy + int(size * 0.2)),
            (cx, cy - int(size * 0.14)),
            (cx + int(size * 0.34), cy + int(size * 0.2)),
            (cx, cy + int(size * 0.42)),
        ],
        fill=120,
    )

    return canvas.filter(ImageFilter.GaussianBlur(radius=7))


def resize_image(image: Image.Image, width: int | None, height: int | None) -> Image.Image:
    if width is None and height is None:
        return image

    source_width, source_height = image.size
    if width is None:
        width = round(source_width * (height / source_height))
    if height is None:
        height = round(source_height * (width / source_width))

    return image.resize((width, height), Image.Resampling.LANCZOS)


def smooth_depth_array(depth: np.ndarray, sigma: float) -> np.ndarray:
    if sigma <= 0:
        return depth

    if gaussian_filter is not None:
        return gaussian_filter(depth, sigma=sigma)

    blurred = Image.fromarray(np.clip(depth * 255, 0, 255).astype(np.uint8)).filter(
        ImageFilter.GaussianBlur(radius=sigma)
    )
    return np.array(blurred, dtype=np.float32) / 255.0


def make_depth_map_from_image(
    source: Image.Image,
    width: int | None = None,
    height: int | None = None,
    smooth_sigma: float = 2.0,
) -> Image.Image:
    """Build a usable depth map from an RGBA/RGB source image."""
    image = resize_image(source.convert("RGBA"), width, height)
    rgba = np.array(image, dtype=np.float32)
    alpha = rgba[:, :, 3] / 255.0
    luma = (
        rgba[:, :, 0] * 0.2126 + rgba[:, :, 1] * 0.7152 + rgba[:, :, 2] * 0.0722
    ) / 255.0

    depth = alpha * (0.65 + luma * 0.35)
    depth = smooth_depth_array(depth, smooth_sigma)
    return Image.fromarray(np.clip(depth * 255, 0, 255).astype(np.uint8))


def save_source_preview(source: Image.Image, path: Path, size: tuple[int, int]) -> None:
    canvas = Image.new("RGB", size, (20, 20, 20))
    image = resize_image(source.convert("RGBA"), size[0], size[1])
    canvas.paste(image.convert("RGB"), mask=image.getchannel("A"))
    canvas.save(path)


def make_pattern(
    height: int,
    pattern_width: int,
    rng: np.random.Generator,
    color: bool = True,
    texture: Image.Image | None = None,
) -> np.ndarray:
    if texture is not None:
        texture = texture.convert("RGBA").resize((pattern_width, height), Image.Resampling.LANCZOS)
        background = Image.new("RGBA", texture.size, (255, 255, 255, 255))
        texture = Image.alpha_composite(background, texture)
        return np.array(texture.convert("RGB"), dtype=np.uint8)

    if color:
        return rng.integers(0, 256, (height, pattern_width, 3), dtype=np.uint8)

    return rng.integers(0, 256, (height, pattern_width), dtype=np.uint8)


def generate_stereogram(
    depth_map: Image.Image,
    pattern_width: int = 100,
    max_shift: int = 30,
    seed: int | None = 7,
    color: bool = True,
    texture: Image.Image | None = None,
    smooth_sigma: float = 2.0,
) -> Image.Image:
    """Create a single-image random-dot autostereogram from a depth map."""
    depth = np.array(depth_map.convert("L"), dtype=np.float32) / 255.0
    depth = smooth_depth_array(depth, smooth_sigma)
    height, width = depth.shape
    rng = np.random.default_rng(seed)

    pattern = make_pattern(height, pattern_width, rng, color=color, texture=texture)
    output = np.zeros((height, width, 3), dtype=np.uint8) if pattern.ndim == 3 else np.zeros(
        (height, width), dtype=np.uint8
    )

    for y in range(height):
        for x in range(width):
            shift = int(depth[y, x] * max_shift)
            if x < pattern_width:
                output[y, x] = pattern[y, x]
            else:
                output[y, x] = output[y, x - pattern_width + shift]

    return Image.fromarray(output)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate a depth map and Magic Eye style autostereogram."
    )
    parser.add_argument("--depth", type=Path, help="Optional input depth map.")
    parser.add_argument(
        "--source-image",
        type=Path,
        help="Build a depth map from an RGBA/RGB source image, such as proj_spec/pica.png.",
    )
    parser.add_argument("--texture", type=Path, help="Optional image to use as the pattern.")
    parser.add_argument(
        "--out-dir", type=Path, default=Path("assets/generated"), help="Output directory."
    )
    parser.add_argument("--width", type=int, help="Output width.")
    parser.add_argument("--height", type=int, help="Output height.")
    parser.add_argument("--prefix", default="", help="Optional output filename prefix.")
    parser.add_argument("--pattern-width", type=int, default=100)
    parser.add_argument("--max-shift", type=int, default=30)
    parser.add_argument("--smooth-sigma", type=float, default=2.0)
    parser.add_argument("--seed", type=int, default=7)
    parser.add_argument("--grayscale", action="store_true", help="Generate grayscale dots.")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    args.out_dir.mkdir(parents=True, exist_ok=True)

    source_img = None
    if args.depth:
        depth_map = Image.open(args.depth).convert("L")
        if args.width or args.height:
            depth_map = resize_image(depth_map, args.width, args.height)
    elif args.source_image:
        source_img = Image.open(args.source_image)
        depth_map = make_depth_map_from_image(
            source_img,
            width=args.width,
            height=args.height,
            smooth_sigma=args.smooth_sigma,
        )
    else:
        depth_map = make_sample_depth_map(args.width or 900, args.height or 520)

    prefix = f"{args.prefix}_" if args.prefix else ""
    depth_path = args.out_dir / f"{prefix}depth.png"
    stereogram_path = args.out_dir / f"{prefix}stereogram.png"
    source_path = args.out_dir / f"{prefix}source.png"

    depth_map.save(depth_path)
    if source_img is not None:
        save_source_preview(source_img, source_path, depth_map.size)

    texture = Image.open(args.texture) if args.texture else None
    generate_stereogram(
        depth_map,
        pattern_width=args.pattern_width,
        max_shift=args.max_shift,
        seed=args.seed,
        color=not args.grayscale,
        texture=texture,
        smooth_sigma=args.smooth_sigma,
    ).save(stereogram_path)

    if source_img is not None:
        print(f"source: {source_path}")
    print(f"depth: {depth_path}")
    print(f"stereogram: {stereogram_path}")


if __name__ == "__main__":
    main()
