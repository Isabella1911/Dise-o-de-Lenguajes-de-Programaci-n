

class ElementoLexico:

    def __init__(self, categoria, valor, fila, columna_pos):
        self.categoria = categoria
        self.valor = valor
        self.fila = fila
        self.columna_pos = columna_pos

    def mostrar(self):
        return (
            f"ElementoLexico({self.categoria:15s}, "
            f"'{self.valor:20s}', "
            f"Fila: {self.fila:3d}, Col: {self.columna_pos:3d})"
        )

    def __repr__(self):
        return self.mostrar()
