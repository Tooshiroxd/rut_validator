import pytest

from src.core.rut_engine import parse_rut


@pytest.mark.parametrize(
    ("cleaned_rut", "expected"),
    [
        ("123456789", ("12345678", "9")),
        ("12345678K", ("12345678", "K")),
        ("98765430", ("9876543", "0")),
        ("10000000K", ("10000000", "K")),
        ("999999999", ("99999999", "9")),
    ],
)
def test_parse_rut_valid_structures(cleaned_rut, expected):
    assert parse_rut(cleaned_rut) == expected


@pytest.mark.parametrize(
    "invalid_rut",
    [
        "",
        "1234567",        # Muy corto (7 caracteres)
        "1234567890",     # Muy largo (10 caracteres)
        "012345678",      # Empieza con 0
        "0123456K",       # Empieza con 0 (largo 8)
        "12345678k",      # 'k' en minúscula (debe venir sanitizado)
        "12345678A",      # DV con letra distinta de 'K'
        "12.345.678-9",   # Con puntos y guion (sin sanitizar)
        "ABCDEFGH",       # Solo letras
    ],
)
def test_parse_rut_returns_none_for_invalid_structures(invalid_rut):
    assert parse_rut(invalid_rut) is None