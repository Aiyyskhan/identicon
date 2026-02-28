# identicon.py
# pip install pillow
from __future__ import annotations

import hashlib
from dataclasses import dataclass
from typing import Tuple, Optional

from PIL import Image, ImageDraw


@dataclass(frozen=True)
class IdenticonOptions:
    size: int = 128          # итоговый размер PNG (квадрат)
    grid: int = 5            # 5 или 7 обычно
    padding: int = 8         # отступ по краям
    bg: Optional[Tuple[int, int, int, int]] = None  # None -> прозрачный фон (RGBA)
    use_hsl: bool = True     # если False — RGB из хеша


def _sha256_bytes(seed: str) -> bytes:
    return hashlib.sha256(seed.encode("utf-8")).digest()


def _hsl_to_rgb(h: float, s: float, l: float) -> Tuple[int, int, int]:
    # h: 0..360, s/l: 0..1
    c = (1 - abs(2 * l - 1)) * s
    hp = (h / 60.0) % 6
    x = c * (1 - abs(hp % 2 - 1))
    if 0 <= hp < 1:
        r1, g1, b1 = c, x, 0
    elif 1 <= hp < 2:
        r1, g1, b1 = x, c, 0
    elif 2 <= hp < 3:
        r1, g1, b1 = 0, c, x
    elif 3 <= hp < 4:
        r1, g1, b1 = 0, x, c
    elif 4 <= hp < 5:
        r1, g1, b1 = x, 0, c
    else:
        r1, g1, b1 = c, 0, x
    m = l - c / 2
    r, g, b = (r1 + m), (g1 + m), (b1 + m)
    return (int(round(r * 255)), int(round(g * 255)), int(round(b * 255)))


def _color_from_hash(hb: bytes, use_hsl: bool) -> Tuple[int, int, int]:
    b0, b1, b2, b3 = hb[0], hb[1], hb[2], hb[3]
    if use_hsl:
        hue = ((b0 << 8) + b1) % 360
        sat = (45 + (b2 % 31)) / 100.0   # 0.45..0.75
        light = (40 + (b3 % 21)) / 100.0 # 0.40..0.60
        return _hsl_to_rgb(hue, sat, light)
    # RGB с небольшим "клампом" чтобы не было слишком темно
    r = 40 + (b0 % 176)
    g = 40 + (b1 % 176)
    b = 40 + (b2 % 176)
    return (r, g, b)


def _build_grid_bits(hb: bytes, grid: int) -> list[list[bool]]:
    half = (grid + 1) // 2
    total_bits = grid * half

    bits: list[bool] = []
    i = 0
    while len(bits) < total_bits:
        byte = hb[i % len(hb)]
        i += 1
        for bit in range(8):
            bits.append(((byte >> bit) & 1) == 1)
            if len(bits) >= total_bits:
                break

    grid_bits = [[False] * grid for _ in range(grid)]
    k = 0
    for y in range(grid):
        for x in range(half):
            v = bits[k]
            k += 1
            grid_bits[y][x] = v
            grid_bits[y][grid - 1 - x] = v
    return grid_bits


def generate_identicon(seed: str, opts: IdenticonOptions = IdenticonOptions()) -> Image.Image:
    if not (3 <= opts.grid <= 15):
        raise ValueError(f"grid must be in [3..15], got {opts.grid}")
    if opts.size <= 0:
        raise ValueError("size must be positive")
    if opts.padding < 0:
        raise ValueError("padding must be >= 0")
    if opts.size <= opts.padding * 2:
        raise ValueError("size is too small for the given padding")

    hb = _sha256_bytes(seed)
    fg = _color_from_hash(hb, opts.use_hsl)

    grid_bits = _build_grid_bits(hb, opts.grid)

    # RGBA всегда, чтобы можно было прозрачно
    img = Image.new("RGBA", (opts.size, opts.size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    if opts.bg is not None:
        draw.rectangle([0, 0, opts.size, opts.size], fill=opts.bg)

    inner = opts.size - 2 * opts.padding
    cell = inner / opts.grid

    # Рисуем квадратами
    for y in range(opts.grid):
        for x in range(opts.grid):
            if not grid_bits[y][x]:
                continue
            x0 = opts.padding + x * cell
            y0 = opts.padding + y * cell
            x1 = opts.padding + (x + 1) * cell
            y1 = opts.padding + (y + 1) * cell
            draw.rectangle([x0, y0, x1, y1], fill=(fg[0], fg[1], fg[2], 255))

    return img


def save_identicon_png(seed: str, path: str, opts: IdenticonOptions = IdenticonOptions()) -> None:
    img = generate_identicon(seed, opts)
    img.save(path, format="PNG")


if __name__ == "__main__":
    # Примеры:

    seed = "user_4"
    dir_name = "identicons"

    # save_identicon_png(
    #     seed,
    #     f"{dir_name}/identicon_128_{seed}.png",
    #     IdenticonOptions(size=128, grid=5, padding=10, bg=(255, 255, 255, 255), use_hsl=True),
    # )
    save_identicon_png(
        seed,
        f"{dir_name}/identicon_256_{seed}.png",
        IdenticonOptions(size=256, grid=7, padding=16, bg=None, use_hsl=True),
    )
    print("Saved identicons.")