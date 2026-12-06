from repositories.producto_repository import ProductoRepository
from repositories.categoria_repository import CategoriaRepository
from views.menu import mostrar_menu


def main():
    repo_productos = ProductoRepository()
    repo_categorias = CategoriaRepository()
    mostrar_menu(repo_productos, repo_categorias)


if __name__ == '__main__':
    main()