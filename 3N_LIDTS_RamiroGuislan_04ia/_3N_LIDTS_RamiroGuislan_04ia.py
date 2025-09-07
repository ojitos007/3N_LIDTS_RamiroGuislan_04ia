# -*- coding: utf-8 -*-
import tkinter as tk
from tkinter import messagebox

# --- Funciones ---
def limpiar_campos():
    tbNombre.delete(0, tk.END)
    tbApellidos.delete(0, tk.END)
    tbEdad.delete(0, tk.END)
    tbEstatura.delete(0, tk.END)
    tbTelefono.delete(0, tk.END)
    var_genero.set(0)

def borrar_fun():
    limpiar_campos()

def guardar_valores():
    # Obtener valores desde los entrys
    nombres = tbNombre.get()
    apellidos = tbApellidos.get()
    edad = tbEdad.get()
    estatura = tbEstatura.get()
    telefono = tbTelefono.get()

    # Obtener el genero de los RadioButtons
    if var_genero.get() == 1:
        genero = "Hombre"
    elif var_genero.get() == 2:
        genero = "Mujer"
    else:
        genero = ""

    # Generar la cadena de caracteres (solo ASCII)
    datos = (
        "Nombres: " + nombres + "\n"
        + "Apellidos: " + apellidos + "\n"
        + "Edad: " + edad + " anios\n"
        + "Estatura: " + estatura + "\n"
        + "Telefono: " + telefono + "\n"
        + "Genero: " + genero
    )

    # Guardar los datos en el archivo TXT con UTF-8
    with open("302024Datos.txt", "a", encoding="utf-8") as archivo:
        archivo.write(datos + "\n\n")

    # Mostrar mensaje de confirmacion (solo ASCII)
    messagebox.showinfo("Informacion", "Datos guardados con exito:\n\n" + datos)

    # Limpiar los campos
    limpiar_campos()

# --- Ventana principal ---
ventana = tk.Tk()
ventana.geometry("500x600")
ventana.title("Formulario V1.0")
ventana.config(bg="lightblue")

# Variable para RadioButton
var_genero = tk.IntVar(value=0)

# --- Titulo ---
lblTitulo = tk.Label(ventana, text="Registro de Usuario", font=("Arial", 18, "bold"), bg="navy", fg="white", pady=10)
lblTitulo.pack(fill="x")

# --- Frame principal ---
frame = tk.Frame(ventana, bg="lightblue")
frame.pack(pady=20)

# --- Etiquetas y entradas ---
def crear_campo(texto):
    lbl = tk.Label(frame, text=texto, font=("Arial", 12), bg="lightblue")
    lbl.pack(anchor="w", pady=3)
    entry = tk.Entry(frame, font=("Arial", 12), width=30)
    entry.pack(pady=3)
    return entry

tbNombre = crear_campo("Nombre:")
tbApellidos = crear_campo("Apellidos:")
tbTelefono = crear_campo("Telefono:")
tbEdad = crear_campo("Edad:")
tbEstatura = crear_campo("Estatura:")

# --- Genero ---
lblGenero = tk.Label(frame, text="Genero:", font=("Arial", 12, "bold"), bg="lightblue")
lblGenero.pack(anchor="w", pady=5)

rbHombre = tk.Radiobutton(frame, text="Hombre", variable=var_genero, value=1, font=("Arial", 11), bg="lightblue")
rbHombre.pack(anchor="w")
rbMujer = tk.Radiobutton(frame, text="Mujer", variable=var_genero, value=2, font=("Arial", 11), bg="lightblue")
rbMujer.pack(anchor="w")

# --- Botones ---
btnFrame = tk.Frame(ventana, bg="lightblue")
btnFrame.pack(pady=20)

btnGuardar = tk.Button(btnFrame, text="Guardar", command=guardar_valores, font=("Arial", 12, "bold"),
                       bg="seagreen", fg="white", width=12)
btnGuardar.grid(row=0, column=0, padx=10)

btnBorrar = tk.Button(btnFrame, text="Borrar", command=borrar_fun, font=("Arial", 12, "bold"),
                      bg="indianred", fg="white", width=12)
btnBorrar.grid(row=0, column=1, padx=10)

# --- Main loop ---
ventana.mainloop()
