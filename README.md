# QR Code Generator with Logo

This project generates a QR code for a given URL and optionally embeds a logo in the center.

## Requirements
- Python 3.8+
- uv (for dependency management)
- qrcode
- Pillow

## Installation
1. Clone or download this project.
2. In the project directory, run:
   ```sh
   uv pip install -r requirements.txt
   ```
   Or, if using `pyproject.toml`:
   ```sh
   uv pip install -r pyproject.toml
   ```

## Usage
```sh
python main.py --url "https://example.com" --output "myqr.png" --logo "logo.png"
```
- `--url`: The URL to encode in the QR code (required)
- `--output`: Output file name (default: `qrcode.png`)
- `--logo`: Path to logo image to embed (optional)

## Sharing
- Zip the project folder or share via Git.
- Your friend should install dependencies as above and run the script.
