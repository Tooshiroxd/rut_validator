import pandas as pd

def validar_rut(rut):

    if pd.isna(rut):
        return False

    rut = (
        str(rut)
        .replace('.','')
        .replace('-','')
        .upper()
        .strip()
    )

    if len(rut) not in [8, 9]:
        return False

    cuerpo = rut[:-1]
    dv = rut[-1]

    try:
        cuerpo = int(cuerpo)
    except ValueError:
        return False

    suma = 0
    multiplicador = 2

    for digito in reversed(str(cuerpo)):
        suma += int(digito) * multiplicador
        multiplicador +=1

        if multiplicador > 7:
            multiplicador = 2

    resto = 11 - (suma % 11)

    if resto == 11:
        dv_esperado = '0'
    elif resto == 10: 
        dv_esperado = 'K'
    else:
        dv_esperado = str(resto)

    print(resto)
    print(dv_esperado)
    return dv == dv_esperado


