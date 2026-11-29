# The World Today — 28 November 2026

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3](https://img.shields.io/badge/python-3-blue.svg)](https://www.python.org/)
[![Made with Pillow](https://img.shields.io/badge/made%20with-Pillow-green.svg)](https://python-pillow.org/)

A one-page newspaper image: eight real news stories from Saturday,
28 November 2026, drawn with Pillow onto a 1024×1024 canvas.

## Render

```sh
python3 render_news.py
```

This writes `entry.png` next to the script. Rendering is deterministic —
running it twice produces byte-identical output.

## Entry point

`main.py` (pure standard library) copies `entry.png` into
`$MAKEFUN_OUTPUT_DIR` (or the current directory) with mode 0644.
