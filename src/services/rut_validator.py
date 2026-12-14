from src.utils.sanitizers import clean_rut
from src.core.rut_engine import parse_rut, calculate_dv

def validate_rut(raw_rut: object) -> bool:

    cleaned = clean_rut(raw_rut)
    if cleaned is None:
        return False

    parsed = parse_rut(cleaned_rut=cleaned)
    if parsed is None:
        return False

    body, dv = parsed
    return calculate_dv(body) == dv