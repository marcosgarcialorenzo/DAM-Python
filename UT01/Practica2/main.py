from repositories.producto_repository import ProductoRepository
from repositories.categoria_repository import CategoriaRepository
from views.menu import mostrar_menu

repo_productos = ProductoRepository()
repo_categorias = CategoriaRepository()
mostrar_menu(repo_productos, repo_categorias)