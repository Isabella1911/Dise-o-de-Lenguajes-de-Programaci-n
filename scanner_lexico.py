from elementos import ElementoLexico
from registro_ids import RegistroIdentificadores


class ScannerLexico:

    TERMINOS_RESERVADOS = {
        "if", "else", "while", "for", "return", "int", "float",
        "double", "char", "void", "class", "public", "private",
        "static", "new", "this", "true", "false", "null"
    }

    SIMBOLOS_OPERACION = {
        "+", "-", "*", "/", "%", "=", "==", "!=", "<", ">", "<=", ">=",
        "&&", "||", "!", "++", "--"
    }

    SIMBOLOS_DELIMITADORES = {
        "(", ")", "{", "}", "[", "]", ";", ",", "."
    }

    def __init__(self, texto_fuente):
        self.texto_fuente = texto_fuente
        self.indice = 0
        self.fila = 1
        self.col = 1
        self.tokens = []
        self.registro_ids = RegistroIdentificadores()


    def actual(self):
        if self.indice < len(self.texto_fuente):
            return self.texto_fuente[self.indice]
        return None

    def avanzar(self):
        if self.actual() == "\n":
            self.fila += 1
            self.col = 1
        else:
            self.col += 1
        self.indice += 1

    def ver_siguiente(self):
        pos = self.indice + 1
        if pos < len(self.texto_fuente):
            return self.texto_fuente[pos]
        return None


    def es_letra(self, c):
        return c is not None and (c.isalpha() or c == "_")

    def es_digito(self, c):
        return c is not None and c.isdigit()

    def es_blanco(self, c):
        return c in {" ", "\t", "\n", "\r"}

    
    def ignorar_blancos(self):
        while self.actual() and self.es_blanco(self.actual()):
            self.avanzar()

    def capturar_identificador(self):
        fila, col = self.fila, self.col
        lexema = ""

        while self.actual() and (self.es_letra(self.actual()) or self.es_digito(self.actual())):
            lexema += self.actual()
            self.avanzar()

        if lexema in self.TERMINOS_RESERVADOS:
            tipo = "TERMINO_RESERVADO"
        else:
            tipo = "IDENTIFICADOR"
            self.registro_ids.agregar(lexema, fila, col)

        return ElementoLexico(tipo, lexema, fila, col)

    def capturar_numero(self):
        fila, col = self.fila, self.col
        numero = ""

        while self.actual() and self.es_digito(self.actual()):
            numero += self.actual()
            self.avanzar()

        if self.actual() == ".":
            numero += "."
            self.avanzar()
            while self.actual() and self.es_digito(self.actual()):
                numero += self.actual()
                self.avanzar()
            return ElementoLexico("VALOR_DECIMAL", numero, fila, col)

        return ElementoLexico("VALOR_ENTERO", numero, fila, col)



    def analizar(self):
        while self.indice < len(self.texto_fuente):
            self.ignorar_blancos()
            c = self.actual()
            if not c:
                break

            if self.es_letra(c):
                self.tokens.append(self.capturar_identificador())
            elif self.es_digito(c):
                self.tokens.append(self.capturar_numero())
            elif c in self.SIMBOLOS_DELIMITADORES:
                self.tokens.append(
                    ElementoLexico("DELIMITADOR", c, self.fila, self.col)
                )
                self.avanzar()
            elif c in "+-*/=!<>":
                self.tokens.append(
                    ElementoLexico("OPERADOR", c, self.fila, self.col)
                )
                self.avanzar()
            else:
                self.tokens.append(
                    ElementoLexico("NO_RECONOCIDO", c, self.fila, self.col)
                )
                self.avanzar()

        return self.tokens
