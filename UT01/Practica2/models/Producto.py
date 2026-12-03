from dataclasses import dataclass

@dataclass
class Producto:
    nombre: str
    descripcion: str
    precio: float
    stock: int
    categoria: str



    def __init__(self, id, nombre, descripcion, precio, stock, catgoria):
        self.id = id
        self.nombre = nombre
        self.descripcion = descripcion
        self.precio = precio
        self.stock = stock
        self.catgoria = catgoria
