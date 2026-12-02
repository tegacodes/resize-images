"""
resize_images.py
Resize every image in a folder to a square and save the results in a new folder.

Example:
    python resize_images.py photos resized --size 64 --mode crop

Needs only Pillow:  python -m pip install Pillow
"""
import argparse
import os

from PIL import Image, ImageOps

VALID_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".tif", ".tiff", ".webp"}


def resize_image(img, size, mode):
    """Return a square version of img, size x size pixels."""
    target = (size, size)
    if mode == "crop":
        # Keep proportions; trim the edges to fill the square.
        return ImageOps.fit(img, target, method=Image.Resampling.LANCZOS)
    if mode == "pad":
        # Keep the whole picture; add black borders to fill the square.
        return ImageOps.pad(img, target, method=Image.Resampling.LANCZOS,
                            color=(0, 0, 0))
    # "stretch": squeeze or stretch the picture to fit (changes proportions).
    return img.resize(target, Image.Resampling.LANCZOS)


def main():
    parser = argparse.ArgumentParser(description="Resize a folder of images to squares.")
    parser.add_argument("input_dir", help="Folder containing your images")
    parser.add_argument("output_dir", help="Folder to put the resized images in")
    parser.add_argument("--size", type=int, default=32,
                        help="Width and height in pixels (default 32)")
    parser.add_argument("--mode", choices=["stretch", "crop", "pad"], default="crop",
                        help="How to make images square (default crop)")
    args = parser.parse_args()

    if args.size < 1:
        parser.error("--size must be at least 1")
    if not os.path.isdir(args.input_dir):
        parser.error(f"Input folder not found: {args.input_dir}")

    # Make the output folder if it doesn't exist yet.
    os.makedirs(args.output_dir, exist_ok=True)

    count = 0
    for filename in sorted(os.listdir(args.input_dir)):
        name, ext = os.path.splitext(filename)
        path = os.path.join(args.input_dir, filename)
        if ext.lower() not in VALID_EXTENSIONS or not os.path.isfile(path):
            continue  # skip anything that isn't an image
        try:
            with Image.open(path) as original:
                # Fix phone photos that are secretly rotated, and use plain RGB color.
                img = ImageOps.exif_transpose(original).convert("RGB")
            small = resize_image(img, args.size, args.mode)
            # Save as PNG so the files are all the same simple format.
            small.save(os.path.join(args.output_dir, name + ".png"))
            count += 1
        except Exception as error:
            print(f"Skipped {filename}: {error}")

    print(f"Done. Resized {count} images to {args.size}x{args.size} "
          f"({args.mode}) in '{args.output_dir}'.")


if __name__ == "__main__":
    main()
