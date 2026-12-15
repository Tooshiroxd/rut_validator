import re

RUT_PATTERN = re.compile(r'^[1-9]\d{6,7}[0-9K]$')

def parse_rut(cleaned_rut: str) -> tuple[str, str] | None:
    if not RUT_PATTERN.fullmatch(cleaned_rut):
        return None

    body = cleaned_rut[:-1]
    dv = cleaned_rut[-1]

    return body, dv

def calculate_dv(body: str) -> str:
    reversed_digits = map(int, reversed(body))
    factors = [2, 3, 4, 5, 6, 7]

    total = sum(
        digit * factors[idx % len(factors)]
        for idx, digit in enumerate(reversed_digits)
    )

    remainder = 11 - (total % 11)

    if remainder == 11:
        return "0"
    if remainder == 10:
        return "K"
    return str(remainder)