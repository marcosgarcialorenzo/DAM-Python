class CategoriaRepository:
    def __init__(self):
        self._categorias = []

    def add_categoria(self, categoria):
        self._categorias.append(categoria)

    def listar(self):
        return list(self._categorias)

    def obtener_categoria(self, id_categoria):
        for categoria in self._categorias:
            if categoria.id == id_categoria:
                return categoria
        return None

    def eliminar(self, id_categoria):
        for categoria in self._categorias:
            if categoria.id == id_categoria:
                self._categorias.remove(categoria)
                return True
        return False

    def siguiente_id(self):
        if not self._categorias:
            return 1
        return max(categoria.id for categoria in self._categorias) + 1