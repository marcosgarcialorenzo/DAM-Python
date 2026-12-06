class ProductoRepository:
    def __init__(self):
        self._productos = []

    def guardar(self, producto):
        for p in self._productos:
            if p.id == producto.id:
                p.nombre = producto.nombre
                p.descripcion = producto.descripcion
                p.precio = producto.precio
                p.stock = producto.stock
                p.categoria_id = producto.categoria_id
                return
        self._productos.append(producto)

    def listar(self):
        return list(self._productos)

    def obtener_producto(self, id_producto):
        for producto in self._productos:
            if producto.id == id_producto:
                return producto
        return None

    def eliminar(self, id_producto):
        for producto in self._productos:
            if producto.id == id_producto:
                self._productos.remove(producto)
                return True
        return False

    def siguiente_id(self):
        if not self._productos:
            return 1
        else:
            return max(producto.id for producto in self._productos) + 1

    def buscar_por_categoria(self, categoria_id):
        return [producto for producto in self._productos if producto.categoria_id == categoria_id]
