import re

RUT_PATTERN = re.compile(r'^[1-9]\d{6,7}[0-9K]$')

def parse_rut(cleaned_rut: str) -> tuple[str, str] | None:
    if not RUT_PATTERN.fullmatch(cleaned_rut):
        return None

    body = cleaned_rut[:-1]
    dv = cleaned_rut[-1]

    return body, dv