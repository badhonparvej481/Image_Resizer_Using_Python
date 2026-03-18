from PIL import Image
import subprocess
from pathlib import Path
import shutil


def compress_png_to_target(input_file, output_file, target_kb=3000,
                           scale_step=0.9, min_scale=0.3, quality="65-95"):
    input_path = Path(input_file)
    output_path = Path(output_file)

    # Skip if already below target
    if input_path.stat().st_size / 3024 <= target_kb:
        print(f"✅ Already below target: {input_path}")
        return

    tmp_file = input_path.parent / ("tmp_" + input_path.name)

    # Backup original if not exists
    backup_file = input_path.parent / ("backup_" + input_path.name)
    if not backup_file.exists():
        shutil.copy2(input_path, backup_file)

    scale = 1.0
    while scale >= min_scale:
        # Step 1: Resize
        img = Image.open(input_path)
        new_w = int(img.width * scale)
        new_h = int(img.height * scale)
        img_resized = img.resize((new_w, new_h), Image.LANCZOS)
        img_resized.save(tmp_file, format="PNG", optimize=True)

        # Step 2: pngquant compress
        subprocess.run([
            "pngquant", "--quality", quality, "--output", str(
                tmp_file), "--force", str(tmp_file)
        ], check=True)

        size_kb = tmp_file.stat().st_size / 1024
        print(f"Scale={scale:.2f} -> {size_kb:.2f} KB")

        if size_kb <= target_kb:
            shutil.move(tmp_file, output_path)
            print(f"✅ Compressed to target: {size_kb:.2f} KB -> {output_path}")
            return

        scale *= scale_step

    # If still not small enough, move last result
    shutil.move(tmp_file, output_path)
    print(
        f"⚠ Could not reach target. Final size: {size_kb:.2f} KB -> {output_path}")


def main():
    import argparse

    parser = argparse.ArgumentParser(
        description="Compress PNG until target filesize with pngquant")
    parser.add_argument("input_file", help="Source PNG file")
    parser.add_argument("output_file", help="Output PNG file")
    parser.add_argument("--target-kb", type=int, default=3000,
                        help="Target size in KB (default: 3000)")
    parser.add_argument("--scale-step", type=float, default=0.9,
                        help="Downscale multiplier per iteration")
    parser.add_argument("--min-scale", type=float,
                        default=0.3, help="Minimum scale factor")
    parser.add_argument("--quality", default="65-95",
                        help="pngquant quality range")

    args = parser.parse_args()

    compress_png_to_target(
        args.input_file,
        args.output_file,
        target_kb=args.target_kb,
        scale_step=args.scale_step,
        min_scale=args.min_scale,
        quality=args.quality,
    )


if __name__ == "__main__":
    main()
