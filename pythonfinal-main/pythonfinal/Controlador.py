from Numero_modelo import Numero
from Vista_formulario import Vista_formulario


class Controlador:

    def __init__(self):
        self.obj_numero = Numero()
        self.obj_vista = Vista_formulario(self)

    def procesar_numero(self, numero):
        self.obj_numero.set_numero(numero)

        numero_guardado = self.obj_numero.get_numero()
        resultado = self.obj_numero.validar_numero()

        self.obj_vista.mostrar_resultado(numero_guardado, resultado)

    def iniciar(self):
        self.obj_vista.ejecutar()