import tkinter as tk
from tkinter import ttk, messagebox
from pydantic import ValidationError

from models.categoria import Categoria
from models.producto import Producto


class TabCategorias(ttk.Frame):
    def __init__(self, padre, repo_productos, repo_categorias, al_cambiar=None):
        super().__init__(padre)
        self.repo_productos = repo_productos
        self.repo_categorias = repo_categorias
        self.al_cambiar = al_cambiar

        # --- Formulario ---
        ttk.Label(self, text="Nombre:").grid(row=0, column=0, padx=5, pady=5, sticky="e")
        self.entry_nombre = ttk.Entry(self, width=30)
        self.entry_nombre.grid(row=0, column=1, padx=5, pady=5, sticky="w")

        ttk.Label(self, text="Descripción:").grid(row=1, column=0, padx=5, pady=5, sticky="e")
        self.entry_descripcion = ttk.Entry(self, width=30)
        self.entry_descripcion.grid(row=1, column=1, padx=5, pady=5, sticky="w")

        ttk.Button(self, text="Añadir", command=self.alta).grid(row=2, column=0, padx=5, pady=5)
        ttk.Button(self, text="Eliminar seleccionada", command=self.baja).grid(row=2, column=1, padx=5, pady=5, sticky="w")

        # --- Tabla ---
        self.tabla = ttk.Treeview(self, columns=("id", "nombre", "descripcion"), show="headings", height=10)
        self.tabla.heading("id", text="Id")
        self.tabla.heading("nombre", text="Nombre")
        self.tabla.heading("descripcion", text="Descripción")
        self.tabla.column("id", width=50)
        self.tabla.grid(row=3, column=0, columnspan=3, padx=5, pady=5, sticky="nsew")
        self.columnconfigure(2, weight=1)
        self.rowconfigure(3, weight=1)

        self.refrescar()

    def refrescar(self):
        """Borra la tabla y la vuelve a rellenar con lo que haya en el repositorio."""
        for fila in self.tabla.get_children():
            self.tabla.delete(fila)
        for c in self.repo_categorias.listar():
            self.tabla.insert("", "end", values=(c.id, c.nombre, c.descripcion or ""))

    def alta(self):
        nombre = self.entry_nombre.get()
        descripcion = self.entry_descripcion.get() or None
        try:
            categoria = Categoria(id=self.repo_categorias.siguiente_id(),
                                  nombre=nombre, descripcion=descripcion)
        except ValidationError as e:
            mensaje = "\n".join(f"{error['loc'][0]}: {error['msg']}" for error in e.errors())
            messagebox.showerror("Datos no válidos", mensaje)
            return
        self.repo_categorias.add_categoria(categoria)
        self.entry_nombre.delete(0, tk.END)
        self.entry_descripcion.delete(0, tk.END)
        self.refrescar()
        if self.al_cambiar:
            self.al_cambiar()

    def baja(self):
        seleccion = self.tabla.selection()
        if not seleccion:
            messagebox.showwarning("Aviso", "Selecciona una categoría de la tabla")
            return
        id_categoria = int(self.tabla.item(seleccion[0], "values")[0])
        if self.repo_productos.buscar_por_categoria(id_categoria):
            messagebox.showerror("Error", "No se puede eliminar: tiene productos asociados")
            return
        self.repo_categorias.eliminar(id_categoria)
        self.refrescar()
        if self.al_cambiar:
            self.al_cambiar()


class TabProductos(ttk.Frame):
    def __init__(self, padre, repo_productos, repo_categorias):
        super().__init__(padre)
        self.repo_productos = repo_productos
        self.repo_categorias = repo_categorias
        self.id_seleccionado = None  # producto que se está editando

        # --- Formulario ---
        ttk.Label(self, text="Nombre:").grid(row=0, column=0, padx=5, pady=3, sticky="e")
        self.entry_nombre = ttk.Entry(self, width=30)
        self.entry_nombre.grid(row=0, column=1, padx=5, pady=3, sticky="w")

        ttk.Label(self, text="Descripción:").grid(row=1, column=0, padx=5, pady=3, sticky="e")
        self.entry_descripcion = ttk.Entry(self, width=30)
        self.entry_descripcion.grid(row=1, column=1, padx=5, pady=3, sticky="w")

        ttk.Label(self, text="Precio:").grid(row=2, column=0, padx=5, pady=3, sticky="e")
        self.entry_precio = ttk.Entry(self, width=30)
        self.entry_precio.grid(row=2, column=1, padx=5, pady=3, sticky="w")

        ttk.Label(self, text="Stock:").grid(row=3, column=0, padx=5, pady=3, sticky="e")
        self.entry_stock = ttk.Entry(self, width=30)
        self.entry_stock.grid(row=3, column=1, padx=5, pady=3, sticky="w")

        ttk.Label(self, text="Categoría:").grid(row=4, column=0, padx=5, pady=3, sticky="e")
        self.combo_categoria = ttk.Combobox(self, width=27, state="readonly")
        self.combo_categoria.grid(row=4, column=1, padx=5, pady=3, sticky="w")

        # --- Botones ---
        botones = ttk.Frame(self)
        botones.grid(row=5, column=0, columnspan=2, pady=5)
        ttk.Button(botones, text="Añadir", command=self.alta).pack(side="left", padx=3)
        ttk.Button(botones, text="Guardar cambios", command=self.guardar_cambios).pack(side="left", padx=3)
        ttk.Button(botones, text="Eliminar", command=self.baja).pack(side="left", padx=3)
        ttk.Button(botones, text="Limpiar", command=self.limpiar_formulario).pack(side="left", padx=3)

        # --- Filtro por categoría ---
        ttk.Label(self, text="Filtrar por categoría:").grid(row=6, column=0, padx=5, pady=5, sticky="e")
        self.combo_filtro = ttk.Combobox(self, width=27, state="readonly")
        self.combo_filtro.grid(row=6, column=1, padx=5, pady=5, sticky="w")
        self.combo_filtro.bind("<<ComboboxSelected>>", lambda evento: self.refrescar())

        # --- Tabla ---
        columnas = ("id", "nombre", "descripcion", "precio", "stock", "categoria")
        self.tabla = ttk.Treeview(self, columns=columnas, show="headings", height=8)
        for columna in columnas:
            self.tabla.heading(columna, text=columna.capitalize())
        self.tabla.column("id", width=40)
        self.tabla.column("precio", width=70)
        self.tabla.column("stock", width=60)
        self.tabla.grid(row=7, column=0, columnspan=3, padx=5, pady=5, sticky="nsew")
        self.tabla.bind("<<TreeviewSelect>>", self.seleccionar)
        self.columnconfigure(2, weight=1)
        self.rowconfigure(7, weight=1)

        self.refrescar_categorias()

    # ---------- Utilidades ----------
    def obtener_id_categoria(self, texto):
        """De '1 - Panadería' saca el 1. Devuelve None si no hay nada seleccionado."""
        if not texto or texto == "Todas":
            return None
        return int(texto.split(" - ")[0])

    def refrescar_categorias(self):
        """Actualiza los desplegables con las categorías actuales y repinta la tabla."""
        textos = [f"{c.id} - {c.nombre}" for c in self.repo_categorias.listar()]
        self.combo_categoria["values"] = textos
        self.combo_filtro["values"] = ["Todas"] + textos
        if self.combo_categoria.get() not in textos:
            self.combo_categoria.set("")
        if self.combo_filtro.get() not in textos:
            self.combo_filtro.set("Todas")
        self.refrescar()

    def refrescar(self):
        for fila in self.tabla.get_children():
            self.tabla.delete(fila)
        id_filtro = self.obtener_id_categoria(self.combo_filtro.get())
        if id_filtro is None:
            productos = self.repo_productos.listar()
        else:
            productos = self.repo_productos.buscar_por_categoria(id_filtro)
        for p in productos:
            categoria = self.repo_categorias.obtener_categoria(p.categoria_id)
            nombre_categoria = categoria.nombre if categoria else "Sin categoría"
            self.tabla.insert("", "end", values=(p.id, p.nombre, p.descripcion or "",
                                                 p.precio, p.stock, nombre_categoria))

    def limpiar_formulario(self):
        for entry in (self.entry_nombre, self.entry_descripcion, self.entry_precio, self.entry_stock):
            entry.delete(0, tk.END)
        self.combo_categoria.set("")
        self.id_seleccionado = None

    def leer_formulario(self, id_producto):
        """Crea un Producto con lo escrito en el formulario.
        Si hay algún error avisa al usuario y devuelve None."""
        try:
            categoria_id = self.obtener_id_categoria(self.combo_categoria.get())
            if categoria_id is None:
                messagebox.showerror("Error", "Selecciona una categoría")
                return None
            return Producto(id=id_producto,
                            nombre=self.entry_nombre.get(),
                            descripcion=self.entry_descripcion.get() or None,
                            precio=float(self.entry_precio.get()),
                            stock=int(self.entry_stock.get()),
                            categoria_id=categoria_id)
        except ValidationError as e:
            mensaje = "\n".join(f"{error['loc'][0]}: {error['msg']}" for error in e.errors())
            messagebox.showerror("Datos no válidos", mensaje)
        except ValueError:
            messagebox.showerror("Error", "Precio y stock deben ser números")
        return None

    # ---------- Eventos ----------
    def seleccionar(self, evento):
        """Al pulsar una fila, carga el producto en el formulario."""
        seleccion = self.tabla.selection()
        if not seleccion:
            return
        id_producto = int(self.tabla.item(seleccion[0], "values")[0])
        producto = self.repo_productos.obtener_producto(id_producto)
        if producto is None:
            return
        self.limpiar_formulario()
        self.id_seleccionado = producto.id
        self.entry_nombre.insert(0, producto.nombre)
        self.entry_descripcion.insert(0, producto.descripcion or "")
        self.entry_precio.insert(0, producto.precio)
        self.entry_stock.insert(0, producto.stock)
        categoria = self.repo_categorias.obtener_categoria(producto.categoria_id)
        if categoria:
            self.combo_categoria.set(f"{categoria.id} - {categoria.nombre}")

    def alta(self):
        producto = self.leer_formulario(self.repo_productos.siguiente_id())
        if producto is None:
            return
        self.repo_productos.add_producto(producto)
        self.limpiar_formulario()
        self.refrescar()

    def guardar_cambios(self):
        if self.id_seleccionado is None:
            messagebox.showwarning("Aviso", "Selecciona un producto de la tabla")
            return
        producto = self.repo_productos.obtener_producto(self.id_seleccionado)
        if producto is None:
            return
        # Primero validamos con un producto candidato; solo si es válido, asignamos
        candidato = self.leer_formulario(producto.id)
        if candidato is None:
            return
        producto.nombre = candidato.nombre
        producto.descripcion = candidato.descripcion
        producto.precio = candidato.precio
        producto.stock = candidato.stock
        producto.categoria_id = candidato.categoria_id
        self.limpiar_formulario()
        self.refrescar()

    def baja(self):
        seleccion = self.tabla.selection()
        if not seleccion:
            messagebox.showwarning("Aviso", "Selecciona un producto de la tabla")
            return
        id_producto = int(self.tabla.item(seleccion[0], "values")[0])
        self.repo_productos.eliminar(id_producto)
        self.limpiar_formulario()
        self.refrescar()


class App(tk.Tk):
    def __init__(self, repo_productos, repo_categorias):
        super().__init__()
        self.title("Catálogo de productos")
        self.geometry("800x550")

        pestañas = ttk.Notebook(self)
        pestañas.pack(fill="both", expand=True)

        # tab_productos se crea primero porque tab_categorias necesita su método
        self.tab_productos = TabProductos(pestañas, repo_productos, repo_categorias)
        self.tab_categorias = TabCategorias(pestañas, repo_productos, repo_categorias,
                                            al_cambiar=self.tab_productos.refrescar_categorias)
        pestañas.add(self.tab_productos, text="Productos")
        pestañas.add(self.tab_categorias, text="Categorías")