import pytest

from src.core.rut_engine import (
    calculate_dv,
    parse_rut
)

#--------------------------------------------------
# Tests para parse_rut
#--------------------------------------------------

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

#--------------------------------------------------
# Tests para calculate_dv
#--------------------------------------------------

@pytest.mark.parametrize(
    ("body", "expected_dv"),
    [
        ("12345678", "5"),   # Caso estándar numérico
        ("11111111", "1"),   # Cuerpo de 8 dígitos -> DV 1
        ("22222222", "2"),   # Cuerpo de 8 dígitos -> DV 2
        ("7654321", "6"),    # Cuerpo de 7 dígitos -> DV 6
        ("10000004", "0"),   # Borde remainder == 11 -> DV '0'
        ("10000030", "K"),   # Borde remainder == 10 -> DV 'K' (8 dígitos)
        ("24965107", "9"),   # Cuerpo real 24.965.107-9
        ("1000005", "K"),    # Borde remainder == 10 -> DV 'K' (7 dígitos)
    ],
)

def test_calculate_dv(body, expected_dv):
    assert calculate_dv(body) == expected_dv