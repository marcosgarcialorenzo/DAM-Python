from repositories.producto_repository import ProductoRepository
from repositories.categoria_repository import CategoriaRepository
from views.gui import App

repo_productos = ProductoRepository()
repo_categorias = CategoriaRepository()
app = App(repo_productos, repo_categorias)
app.mainloop()