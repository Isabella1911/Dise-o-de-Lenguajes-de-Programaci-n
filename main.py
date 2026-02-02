from scanner_lexico import ScannerLexico
from ejemplo_codigo import CODIGO_EJEMPLO


def main():
    scanner = ScannerLexico(CODIGO_EJEMPLO)
    tokens = scanner.analizar()

    print("\nTOKENS ENCONTRADOS")
    print("=" * 60)
    for i, token in enumerate(tokens, 1):
        print(f"{i:3d}. {token}")

    print(scanner.registro_ids.mostrar_registro())


if __name__ == "__main__":
    main()
