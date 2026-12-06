from repositories.producto_repository import ProductoRepository
from repositories.categoria_repository import CategoriaRepository
from views.gui import App


def main():
    repo_productos = ProductoRepository()
    repo_categorias = CategoriaRepository()
    app = App(repo_productos, repo_categorias)
    app.mainloop()


if __name__ == '__main__':
    main()
