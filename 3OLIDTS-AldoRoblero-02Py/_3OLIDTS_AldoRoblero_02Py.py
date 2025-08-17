import tkinter as ttk

ventana = ttk.Tk()
ventana.title("Practica 02 Python")
ventana.geometry("520x480")
Etiqueta1 = ttk.Label (ventana,text="Ingrese Nombre: ")
Etiqueta1.place(x=120,y=100)
entrada = ttk.Entry()
entrada.place(x=120,y=160, width=200)
btnAceptar = ttk.Button(text="Aceptar")
btnAceptar.place(x=120, y=190)
btnCancelar = ttk.Button(text="Cancelar")
btnCancelar.place(x=180, y=190)
ventana.mainloop()