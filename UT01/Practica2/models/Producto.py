class Producto:
    def __init__(self, id, nombre, descripcion, precio, stock, catgoria):
        self.id = id
        self.nombre = nombre
        self.descripcion = descripcion
        self.precio = precio
        self.stock = stock
        self.catgoria = catgoria

    def get_id(self):
        return self.id

    def set_id(self, id):
        self.id = id

    def get_nombre(self):
        return self.nombre

    def set_nombre(self, nombre):
        self.nombre = nombre

    def get_descripcion(self):
        return self.descripcion

    def set_descripcion(self, descripcion):
        self.descripcion = descripcion

    def get_precio(self):
        return self.precio

    def set_precio(self, precio):
        self.precio = precio

    def get_stock(self):
        return self.stock