# Image Resize / PNG Compressor

Simple Python script to compress/rescale PNG images until a target file size is reached.

## Features

- Resizes PNG progressively using PIL (`Pillow`) with `LANCZOS` filter
- Uses `pngquant` to apply lossy PNG quantization after each resize
- Stops when output file reaches `target_kb`, or uses the best achieved size
- Keeps `backup_<filename>` of the original image on first compression

## Requirements

- Python 3.7+
- `Pillow` package
- `pngquant` command-line tool installed in PATH

## Setup virtual environment (Windows)

```powershell
cd "c:\Users\Badhon Parvej\OneDrive - Green University of Bangladesh\Desktop\Image resize"
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If execution policy prevents activation:

```powershell
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
```

### Install `pngquant`

- `pngquant` is a native executable (not a Python package), so it is not installable via `pip`.
- Windows (recommended):
  - `choco install pngquant` (with Chocolatey)
  - or download from https://pngquant.org
- macOS:
  - `brew install pngquant`
- Linux (Debian/Ubuntu):
  - `sudo apt update && sudo apt install pngquant`

## Usage

Script: `compress.py`

Function:

```python
compress_png_to_target(
    input_file,      # source PNG path
    output_file,     # destination path
    target_kb=3000,  # target maximum size in KB
    scale_step=0.9,  # downscale multiplier each iteration
    min_scale=0.3,   # minimum scale factor
    quality="65-95"  # pngquant quality range
)
```

Example:

```python
compress_png_to_target("leelu.ai.png", "leelu.png", target_kb=1000)
```

## Notes

- The script currently runs `compress_png_to_target` on hardcoded file names. Edit or wrap it as needed for batch or CLI usage.
- Output is in PNG; changing format requires code changes.

## License

MIT (copy as needed)
