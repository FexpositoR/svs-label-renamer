"""
SVS Slide Label Viewer & Renamer
---------------------------------
Loops through all .svs files in a folder, displays the embedded label image,
and lets you rename each file interactively.

Requirements:
    brew install openslide          # macOS
    pip install openslide-python Pillow

Usage:
    python rename_svs_slides.py
    python rename_svs_slides.py /path/to/your/slides
"""

import sys
import os
from pathlib import Path

# ── dependency check ──────────────────────────────────────────────────────────
try:
    import openslide
except ImportError:
    print("\n[ERROR] openslide-python is not installed.")
    print("Run:  brew install openslide && pip install openslide-python\n")
    sys.exit(1)

try:
    from PIL import Image
except ImportError:
    print("\n[ERROR] Pillow is not installed.")
    print("Run:  pip install Pillow\n")
    sys.exit(1)


# ── helpers ───────────────────────────────────────────────────────────────────
def get_label_image(svs_path: Path):
    """Return the label PIL Image from an SVS file, or None if not present."""
    try:
        slide = openslide.OpenSlide(str(svs_path))
        associated = slide.associated_images
        for key in ("label", "macro"):
            if key in associated:
                img = associated[key].convert("RGB")
                slide.close()
                return img, key
        slide.close()
    except Exception as e:
        print(f"  [Warning] Could not open {svs_path.name}: {e}")
    return None, None


def safe_rename(old_path: Path, new_stem: str) -> Path:
    """Rename file; avoid overwriting existing files by appending _2, _3 ..."""
    new_path = old_path.parent / f"{new_stem}.svs"
    counter = 2
    while new_path.exists():
        new_path = old_path.parent / f"{new_stem}_{counter}.svs"
        counter += 1
    old_path.rename(new_path)
    return new_path


# ── main ──────────────────────────────────────────────────────────────────────
def main():
    if len(sys.argv) > 1:
        slide_dir = Path(sys.argv[1])
    else:
        user_input = input("Enter path to folder containing .svs files: ").strip()
        slide_dir = Path(user_input)

    if not slide_dir.is_dir():
        print(f"\n[ERROR] Directory not found: {slide_dir}\n")
        sys.exit(1)

    svs_files = sorted(slide_dir.glob("*.svs"))
    if not svs_files:
        print(f"\n[INFO] No .svs files found in: {slide_dir}\n")
        sys.exit(0)

    print(f"\nFound {len(svs_files)} .svs file(s) in: {slide_dir}")
    print("─" * 60)
    print("For each slide:")
    print("  • The label image will open in your default image viewer")
    print("  • Type a new name and press Enter to rename")
    print("  • Press Enter with no input to skip (keep current name)")
    print("  • Type 'q' and press Enter to quit early")
    print("─" * 60 + "\n")

    renamed = 0
    skipped = 0

    for i, svs_file in enumerate(svs_files, 1):
        print(f"[{i}/{len(svs_files)}] {svs_file.name}")

        label_img, img_type = get_label_image(svs_file)

        if label_img:
            print(f"  Showing '{img_type}' image — check your image viewer.")
            label_img.show(title=svs_file.name)
        else:
            print("  [No label/macro image found in this file]")

        user_input = input("  New name (no extension) or Enter to skip, 'q' to quit: ").strip()

        if user_input.lower() == "q":
            print("\nQuitting early.")
            break
        elif user_input == "":
            print("  → Skipped.\n")
            skipped += 1
        else:
            new_stem = user_input.removesuffix(".svs")
            new_path = safe_rename(svs_file, new_stem)
            print(f"  → Renamed to: {new_path.name}\n")
            renamed += 1

    print("─" * 60)
    print(f"Done. Renamed: {renamed}  |  Skipped: {skipped}")
    print("─" * 60 + "\n")


if __name__ == "__main__":
    main()
