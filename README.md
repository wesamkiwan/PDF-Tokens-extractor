# PDF Tokens Extractor

A desktop GUI app that reads a PDF's AcroForm fields ("tokens") and outputs
them as a JSON object mapping field name to its current value (or `null` if
the field hasn't been filled in).

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Run

```bash
python main.py
```

## Usage

1. Click **Open PDF…** and select a PDF with fillable form fields.
2. The fields and their current values are listed in the table, and the
   equivalent JSON is shown alongside.
3. Use **Copy JSON** or **Save JSON…** to export the result.

## Standalone executable

No-Python-required builds for Windows, macOS, and Linux are built
automatically by [`.github/workflows/build.yml`](.github/workflows/build.yml)
whenever a tag like `v1.0.0` is pushed (or via manual "Run workflow" in the
Actions tab). Each run uploads:

- `PDFTokensExtractor-windows.exe`
- `PDFTokensExtractor-macos`
- `PDFTokensExtractor-linux`

as workflow artifacts, and attaches them to the GitHub Release when built
from a tag.

To build one locally instead:

```bash
pip install -r requirements-build.txt
pyinstaller pdf_tokens_extractor.spec --noconfirm
```

The executable is written to `dist/`.
