import tkinter as tk
from tkinter import messagebox


class Vista_formulario:

    def __init__(self, controlador):
        self.controlador = controlador

        self.ventana = tk.Tk()
        self.ventana.title("Formulario")
        self.ventana.geometry("300x200")

        self.label = tk.Label(self.ventana, text="Ingrese un numero")
        self.label.pack(pady=10)

        self.entry_numero = tk.Entry(self.ventana)
        self.entry_numero.pack(pady=10)

        self.boton = tk.Button(self.ventana, text="Validar", command=self.enviar_numero)
        self.boton.pack(pady=10)

        self.label_resultado = tk.Label(self.ventana, text="")
        self.label_resultado.pack(pady=10)

    def enviar_numero(self):
        try:
            numero = int(self.entry_numero.get())
            self.controlador.procesar_numero(numero)
        except ValueError:
            messagebox.showerror("Error", "Ingrese un numero valido")

    def mostrar_resultado(self, numero, mensaje):
        self.label_resultado.config(text=f"Numero ingresado: {numero}\n{mensaje}")

    def ejecutar(self):
        self.ventana.mainloop()