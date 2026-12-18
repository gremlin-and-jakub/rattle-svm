# Opus Genesis

The [PNG](../../docs/assets/rattle-svm-opus-genesis.png) is drawn by [opus_genesis.py](opus_genesis.py). No reference image, network request or program execution is used. The 14 v3 opcode bytes and a three-slot program are typeset into the vanes around a gold iris. The two margin labels are the first and last words.

| Slot | Encoded bytes in memory order | Meaning |
|---|---|---|
| 0 | `b7 00 00 00 05 00 00 00` | Move 5 into r0 |
| 1 | `17 00 00 00 02 00 00 00` | Subtract 2 from r0 under v3 |
| 2 | `95 00 00 00 00 00 00 00` | Exit |

The path is an illustration. The code texture also includes mnemonic fragments. The generator never runs the program. The technical example and its compute budgets are in the [engineering guide](../../docs/ENGINE.md).

## Rebuild outside the proof toolchain

The script is optional and independent of all Rattle targets. It needs Python 3.11, NumPy, Pillow and OpenCV. The reference environment used NumPy 1.24.4, Pillow 10.0.1 and OpenCV 4.9.0. Install the packages in a separate art environment if needed. A locally available monospaced font is required. No font files are distributed here.

```sh
python3 tools/art/opus_genesis.py --out preview.png
```

The original uses Consolas Bold on Windows. On Linux the fallback is DejaVu Sans Mono Bold. Pass `--font /path/to/a/monospace-bold.ttf` to select another font. Changing the font or renderer changes the pixels. The output is 1280 × 640. Upload the PNG separately in the repository's social preview settings. Changing a Markdown image only changes the README.
