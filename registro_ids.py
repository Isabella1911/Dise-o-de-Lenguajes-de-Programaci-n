class RegistroIdentificadores:
    

    def __init__(self):
        self.registro = {}
        self.indice = 0

    def agregar(self, nombre_id, fila, col):
        if nombre_id not in self.registro:
            self.indice += 1
            self.registro[nombre_id] = {
                "numero": self.indice,
                "identificador": nombre_id,
                "categoria": "IDENTIFICADOR",
                "primera_vez": (fila, col),
                "usos": [(fila, col)],
            }
        else:
            self.registro[nombre_id]["usos"].append((fila, col))

    def buscar(self, nombre_id):
        return self.registro.get(nombre_id)

    def mostrar_registro(self):
        salida = "\n" + "=" * 80 + "\n"
        salida += "REGISTRO DE IDENTIFICADORES\n"
        salida += "=" * 80 + "\n"
        salida += (
            f"{'NUM':5s} | {'IDENTIFICADOR':20s} | {'CATEGORÍA':15s} | "
            f"{'FILA':6s} | {'COLUMNA':7s} | {'USOS':12s}\n"
        )
        salida += "-" * 80 + "\n"

        for nombre, datos in sorted(self.registro.items()):
            fila, col = datos["primera_vez"]
            usos = len(datos["usos"])
            salida += (
                f"{datos['numero']:5d} | {nombre:20s} | {datos['categoria']:15s} | "
                f"{fila:6d} | {col:7d} | {usos:12d}\n"
            )

        salida += "=" * 80 + "\n"
        salida += f"Identificadores únicos totales: {len(self.registro)}\n"
        salida += "=" * 80 + "\n"
        return salida
