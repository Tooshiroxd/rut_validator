from src.services.rut_validator import validate_rut

def main () -> None:

    print('----- Validador de RUT Chile -----')
    print('Escribe \'salir\' para tarminar')

    while True:

        raw_input_rut = input('Digite RUT que desea validar:').strip()
        if raw_input_rut.lower() in {'salir', 'quit', 'q'}:
            break

        is_valid = validate_rut(raw_rut= raw_input_rut)
        status = 'valido' if is_valid else 'incorrecto'
        print(f'Su rut es {status}\n')

if __name__ == '__main__':
    main()
