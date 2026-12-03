from dataclasses import dataclass

@dataclass
class ProductoRepository:
    Productos: list

    def add_producto(self, producto):
        self.productos.append(producto)

    def get_productos(self):
        return self.productos

    def delete_producto(self, producto):
        self.productos.remove(producto)

    def modify_producto(self, producto, new_producto):
        index = self.productos.index(producto)
        self.productos[index] = new_producto
