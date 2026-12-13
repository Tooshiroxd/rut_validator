import pytest

from src.utils.sanitizers import clean_rut

@pytest.mark.parametrize(
    ("raw_input", "expected"),
    [
        ("12.345.678-9", "123456789"),
        ("12.345.678-k", "12345678K"),
        ("  12345678-K  ", "12345678K"),
        ("9.876.543-0", "98765430"),
        (123456789, "123456789"),
    ],
)

def test_clean_rut_valid_inputs(raw_input, expected):
    assert clean_rut(raw_input) == expected

@pytest.mark.parametrize(
    "empty_or_null",
    [
        None,
        "",
        "   ",
        "...",
        "---",
        float("nan"),
    ],
)
def test_clean_rut_returns_none_for_invalid_or_empty(empty_or_null):
    assert clean_rut(empty_or_null) is None