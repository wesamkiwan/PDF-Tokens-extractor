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
