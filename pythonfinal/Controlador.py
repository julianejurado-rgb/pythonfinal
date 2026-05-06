from Numero_modelo import Numero
from Vista_formulario import Vista_formulario


class Controlador:

    def __init__(self):
        self.obj_numero = Numero()
        self.obj_vista = Vista_formulario()

    def tomar_numero(self):
        numero = self.obj_vista.pedir_numero()
        self.obj_numero.set_numero(numero)

    def imprimir_numero(self):
        numero = self.obj_numero.get_numero()
        resultado = self.obj_numero.validar_numero()

        self.obj_vista.imprimir_numero(numero)
        self.obj_vista.imprimir_mensaje(resultado)