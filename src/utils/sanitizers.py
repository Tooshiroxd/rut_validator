import math 

def clean_rut (raw_rut: object) -> str:

    if raw_rut is None:
        return None
    if isinstance(raw_rut, float) and math.isnan(raw_rut):
        return None

    cleaned = (
        str(raw_rut)
        .replace('.','')
        .replace('-','')
        .upper()
        .strip()
    )

    return cleaned if cleaned else None