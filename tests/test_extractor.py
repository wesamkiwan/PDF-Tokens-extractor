from pathlib import Path

import pytest

from pdf_tokens_extractor.core.extractor import extract_form_tokens

FIXTURES = Path(__file__).parent / "fixtures"


def test_extract_form_tokens_reads_filled_and_empty_fields():
    tokens = extract_form_tokens(FIXTURES / "sample_form.pdf")

    assert tokens == {
        "name": "Jane Doe",
        "email": None,
        "subscribe": "Yes",
    }


def test_extract_form_tokens_missing_file_raises():
    with pytest.raises(FileNotFoundError):
        extract_form_tokens(FIXTURES / "does_not_exist.pdf")
