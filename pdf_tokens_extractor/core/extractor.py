"""Extraction of AcroForm field tokens from PDF files."""

from pathlib import Path
from typing import Any

from pypdf import PdfReader
from pypdf.generic import IndirectObject


def _normalize_value(value: Any) -> Any:
    if value is None:
        return None
    if isinstance(value, IndirectObject):
        value = value.get_object()

    text = str(value)
    if text.startswith("/"):
        text = text[1:]
    return text if text != "" else None


def extract_form_tokens(pdf_path: str | Path) -> dict[str, Any]:
    """Read a PDF's AcroForm fields and return them as a flat dict.

    Keys are field names; values are the field's current value, or None
    if the field exists but has not been filled in.

    Raises FileNotFoundError if the path doesn't exist, and ValueError if
    the PDF has no AcroForm fields at all.
    """
    path = Path(pdf_path)
    if not path.is_file():
        raise FileNotFoundError(f"No such file: {path}")

    reader = PdfReader(str(path))
    fields = reader.get_fields()

    if not fields:
        raise ValueError("No form fields (AcroForm) found in this PDF.")

    return {name: _normalize_value(field.value) for name, field in fields.items()}
