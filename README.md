# svs-label-renamer

A command-line tool to view embedded label images in Aperio `.svs` whole-slide files and rename them interactively — without opening QuPath or ImageScope.

Built for pathology and cancer biology labs that need a fast, simple way to batch-rename scanned slides based on their physical labels.

---

## Why this tool?

`.svs` files contain an embedded photo of the physical slide label, but there is no easy way to view it without opening heavy software like QuPath. This tool extracts and displays that label image directly from the terminal, letting you rename files one by one in seconds.

---

## Requirements

- Python 3.8+
- [OpenSlide](https://openslide.org/) (C library)
- `openslide-python` and `Pillow` (Python packages)

---

## Installation

### 1. Install OpenSlide (C library)

**macOS (Homebrew):**
```bash
brew install openslide
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get install openslide-tools
```

**Windows:**
Download the binaries from https://openslide.org/download/ and add them to your PATH.

---

### 2. Clone this repository

```bash
git clone https://github.com/FexpositoR/svs-label-renamer.git
cd svs-label-renamer
```

---

### 3. Install Python dependencies

```bash
pip install -r requirements.txt
```

---

## Usage

**Basic — will prompt you for the folder path:**
```bash
python rename_svs_slides.py
```

**Pass the folder directly:**
```bash
python rename_svs_slides.py /path/to/your/slides
```

---

## How it works

For each `.svs` file in the folder, the tool will:

1. Extract the embedded `label` image (falls back to `macro` image if no label is found)
2. Open it in your default image viewer
3. Display the current filename in the terminal
4. Wait for you to type a new name and press Enter

```
Found 5 .svs file(s) in: /path/to/slides
────────────────────────────────────────────────────────────
[1/5] 2024_01_15_scan001.svs
  Showing 'label' image — check your image viewer.
  New name (no extension) or Enter to skip, 'q' to quit: Mouse1_TumorA_EGFR
  → Renamed to: Mouse1_TumorA_EGFR.svs

[2/5] 2024_01_15_scan002.svs
  Showing 'label' image — check your image viewer.
  New name (no extension) or Enter to skip, 'q' to quit:
  → Skipped.
...
────────────────────────────────────────────────────────────
Done. Renamed: 1  |  Skipped: 1
```

### Tips
- The label image opens alongside the terminal — you can look at it while typing
- Press **Enter** with no input to skip a file and keep its current name
- Type **`q`** and press Enter to quit early at any time
- If a new name already exists in the folder, the tool automatically appends `_2`, `_3`, etc. to avoid overwriting

---

## Supported formats

This tool uses [OpenSlide](https://openslide.org/), which supports:

| Format | Extension |
|--------|-----------|
| Aperio | `.svs` |
| Hamamatsu | `.ndpi`, `.vms`, `.vmu` |
| Leica | `.scn` |
| MIRAX | `.mrxs` |
| Ventana | `.bif`, `.tif` |
| Generic TIFF | `.tif`, `.tiff` |

Although designed for `.svs`, the script can be easily adapted for other formats.

---

## Citation

If you use this tool in your research, please cite it as:

```
Exposito Rincon, F. (2026). svs-label-renamer: A command-line tool to view and
rename Aperio .svs whole-slide images by their embedded label.
Yale University School of Medicine.
GitHub: https://github.com/FexpositoR/svs-label-renamer
```

---

## Author

Francisco Exposito Rincon — Yale University School of Medicine

---

## License

MIT — free to use, modify, and share. See [LICENSE](LICENSE) for details.
