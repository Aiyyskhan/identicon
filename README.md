<div style="display: flex; flex-wrap: nowrap; gap: 1px; justify-content: center; padding-block: 20px">
  <img src="identicons/identicon_256_user_0.png" alt="identicon user 0" width="100" />
  <img src="identicons/identicon_256_user_1.png" alt="identicon user 1" width="100" />
  <img src="identicons/identicon_256_user_2.png" alt="identicon user 2" width="100" />
  <img src="identicons/identicon_256_user_3.png" alt="identicon user 3" width="100" />
  <img src="identicons/identicon_256_user_4.png" alt="identicon user 4" width="100" />
</div>

# Identicon Generator

A deterministic identicon avatar generator in Python using SHA-256 and Pillow.

The same seed will always produce the same PNG avatar.

## 🚀 Features

- Deterministic generation (SHA-256 based)

- Symmetrical pixel pattern (5×5 or 7×7 grid)

- Color derived from hash (HSL or RGB mode)

- Transparent or custom background

- PNG output

- Minimal dependency (Pillow only)

## 📦 How to run

```bash
pip install -r requirements.txt
python identicon.py
```

## ⚙ Options

| Parameter | Type               | Default | Description                            |
| --------- | ------------------ | ------- | -------------------------------------- |
| `size`    | int                | 128     | Final image size (px)                  |
| `grid`    | int                | 5       | Grid size (typically 5 or 7)           |
| `padding` | int                | 8       | Outer padding                          |
| `bg`      | RGBA tuple or None | None    | Background color. `None` = transparent |
| `use_hsl` | bool               | True    | Use HSL-derived color (otherwise RGB)  |

