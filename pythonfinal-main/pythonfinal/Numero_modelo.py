class Numero:

    def __init__(self):
        self.dato_numero = 0

    def set_numero(self, nuevo_numero):
        self.dato_numero = nuevo_numero

    def get_numero(self):
        return self.dato_numero

    def validar_numero(self):
        numero = self.dato_numero

        if numero > 0:
            signo = "positivo"
        elif numero < 0:
            signo = "negativo"
        else:
            signo = "neutro"

        if numero % 2 == 0:
            paridad = "par"
        else:
            paridad = "impar"

        return f"El numero es {signo} y {paridad}"