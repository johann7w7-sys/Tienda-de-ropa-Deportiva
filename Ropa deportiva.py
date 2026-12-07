import tkinter as tk
from tkinter import messagebox

# Lista para almacenar productos
productos = []

# Función para registrar productos
def registrar_producto():
    nombre = entrada_nombre.get()
    precio = entrada_precio.get()

    if nombre and precio:
        try:
            precio = float(precio)

            producto = f"{nombre} - ${precio:.2f}"
            productos.append(producto)

            lista_productos.insert(tk.END, producto)

            entrada_nombre.delete(0, tk.END)
            entrada_precio.delete(0, tk.END)

            messagebox.showinfo(
                "Registro exitoso",
                "Producto registrado correctamente."
            )

        except ValueError:
            messagebox.showerror(
                "Error",
                "Ingrese un precio válido."
            )

    else:
        messagebox.showwarning(
            "Campos vacíos",
            "Complete todos los campos."
        )

# Función para mostrar cantidad de productos
def mostrar_total():
    total = len(productos)

    messagebox.showinfo(
        "Inventario",
        f"Productos registrados: {total}"
    )

# Función para eliminar producto seleccionado
def eliminar_producto():
    seleccion = lista_productos.curselection()

    if seleccion:
        indice = seleccion[0]

        lista_productos.delete(indice)
        productos.pop(indice)

        messagebox.showinfo(
            "Eliminado",
            "Producto eliminado correctamente."
        )

    else:
        messagebox.showwarning(
            "Aviso",
            "Seleccione un producto."
        )

# Ventana principal
ventana = tk.Tk()
ventana.title("Tienda de Ropa Deportiva")
ventana.geometry("500x450")
ventana.configure(bg="#E8F0FE")

# Título
titulo = tk.Label(
    ventana,
    text="TIENDA DE ROPA DEPORTIVA",
    font=("Arial", 16, "bold"),
    bg="#E8F0FE"
)
titulo.pack(pady=10)

# Nombre
tk.Label(
    ventana,
    text="Nombre del producto:",
    bg="#E8F0FE"
).pack()

entrada_nombre = tk.Entry(ventana, width=30)
entrada_nombre.pack()

# Precio
tk.Label(
    ventana,
    text="Precio:",
    bg="#E8F0FE"
).pack()

entrada_precio = tk.Entry(ventana, width=30)
entrada_precio.pack()

# Botones
btn_registrar = tk.Button(
    ventana,
    text="Registrar Producto",
    command=registrar_producto,
    bg="green",
    fg="white"
)
btn_registrar.pack(pady=5)

btn_total = tk.Button(
    ventana,
    text="Mostrar Inventario",
    command=mostrar_total,
    bg="blue",
    fg="white"
)
btn_total.pack(pady=5)

btn_eliminar = tk.Button(
    ventana,
    text="Eliminar Producto",
    command=eliminar_producto,
    bg="red",
    fg="white"
)
btn_eliminar.pack(pady=5)

# Lista de productos
lista_productos = tk.Listbox(
    ventana,
    width=50,
    height=12
)
lista_productos.pack(pady=10)

# Iniciar aplicación
ventana.mainloop()

