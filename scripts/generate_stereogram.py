#!/usr/bin/env python3
"""Generate a sample depth map and autostereogram image."""

from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter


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


def generate_stereogram(
    depth_map: Image.Image,
    pattern_width: int = 100,
    max_shift: int = 30,
    seed: int | None = 7,
) -> Image.Image:
    """Create a single-image random-dot autostereogram from a depth map."""
    depth = np.array(depth_map.convert("L"), dtype=np.float32) / 255.0
    height, width = depth.shape
    rng = np.random.default_rng(seed)

    pattern = rng.integers(0, 256, (height, pattern_width), dtype=np.uint8)
    output = np.zeros((height, width), dtype=np.uint8)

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
        "--out-dir", type=Path, default=Path("assets/generated"), help="Output directory."
    )
    parser.add_argument("--width", type=int, default=900, help="Sample depth width.")
    parser.add_argument("--height", type=int, default=520, help="Sample depth height.")
    parser.add_argument("--pattern-width", type=int, default=100)
    parser.add_argument("--max-shift", type=int, default=30)
    parser.add_argument("--seed", type=int, default=7)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    args.out_dir.mkdir(parents=True, exist_ok=True)

    if args.depth:
        depth_map = Image.open(args.depth).convert("L")
    else:
        depth_map = make_sample_depth_map(args.width, args.height)

    depth_path = args.out_dir / "depth.png"
    stereogram_path = args.out_dir / "stereogram.png"

    depth_map.save(depth_path)
    generate_stereogram(
        depth_map,
        pattern_width=args.pattern_width,
        max_shift=args.max_shift,
        seed=args.seed,
    ).save(stereogram_path)

    print(f"depth: {depth_path}")
    print(f"stereogram: {stereogram_path}")


if __name__ == "__main__":
    main()
