from models.producto import Producto
from models.categoria import Categoria
from repositories.producto_repository import ProductoRepository
from repositories.categoria_repository import CategoriaRepository


def crear_producto(id=1, categoria_id=1):
    return Producto(id=id, nombre="Producto " + str(id), precio=1.5, stock=10, categoria_id=categoria_id)


def crear_categoria(id=1):
    return Categoria(id=id, nombre="Categoría " + str(id))


# ---------- ProductoRepository ----------
def test_producto_siguiente_id_repositorio_vacio():
    repo = ProductoRepository()
    assert repo.siguiente_id() == 1


def test_producto_siguiente_id_con_productos():
    repo = ProductoRepository()
    repo.add_producto(crear_producto(id=1))
    repo.add_producto(crear_producto(id=2))
    assert repo.siguiente_id() == 3


def test_producto_siguiente_id_con_hueco():
    # Si se borra el 2, el siguiente sigue siendo max + 1
    repo = ProductoRepository()
    repo.add_producto(crear_producto(id=1))
    repo.add_producto(crear_producto(id=5))
    assert repo.siguiente_id() == 6


def test_producto_add_y_obtener():
    repo = ProductoRepository()
    producto = crear_producto(id=1)
    repo.add_producto(producto)
    assert repo.obtener_producto(1) == producto


def test_producto_obtener_inexistente_devuelve_none():
    repo = ProductoRepository()
    assert repo.obtener_producto(99) is None


def test_producto_listar():
    repo = ProductoRepository()
    repo.add_producto(crear_producto(id=1))
    repo.add_producto(crear_producto(id=2))
    assert len(repo.listar()) == 2


def test_producto_listar_devuelve_copia():
    # Modificar la lista devuelta no debe afectar al repositorio
    repo = ProductoRepository()
    repo.add_producto(crear_producto(id=1))
    lista = repo.listar()
    lista.clear()
    assert len(repo.listar()) == 1


def test_producto_eliminar_existente():
    repo = ProductoRepository()
    repo.add_producto(crear_producto(id=1))
    assert repo.eliminar(1) is True
    assert repo.obtener_producto(1) is None


def test_producto_eliminar_inexistente():
    repo = ProductoRepository()
    assert repo.eliminar(99) is False


def test_producto_buscar_por_categoria():
    repo = ProductoRepository()
    repo.add_producto(crear_producto(id=1, categoria_id=1))
    repo.add_producto(crear_producto(id=2, categoria_id=2))
    repo.add_producto(crear_producto(id=3, categoria_id=1))
    resultado = repo.buscar_por_categoria(1)
    assert len(resultado) == 2
    assert all(p.categoria_id == 1 for p in resultado)


def test_producto_buscar_por_categoria_sin_resultados():
    repo = ProductoRepository()
    repo.add_producto(crear_producto(id=1, categoria_id=1))
    assert repo.buscar_por_categoria(99) == []


# ---------- CategoriaRepository ----------
def test_categoria_siguiente_id_repositorio_vacio():
    repo = CategoriaRepository()
    assert repo.siguiente_id() == 1


def test_categoria_siguiente_id_con_categorias():
    repo = CategoriaRepository()
    repo.add_categoria(crear_categoria(id=1))
    repo.add_categoria(crear_categoria(id=2))
    assert repo.siguiente_id() == 3


def test_categoria_add_y_obtener():
    repo = CategoriaRepository()
    categoria = crear_categoria(id=1)
    repo.add_categoria(categoria)
    assert repo.obtener_categoria(1) == categoria


def test_categoria_obtener_inexistente_devuelve_none():
    repo = CategoriaRepository()
    assert repo.obtener_categoria(99) is None


def test_categoria_listar():
    repo = CategoriaRepository()
    repo.add_categoria(crear_categoria(id=1))
    repo.add_categoria(crear_categoria(id=2))
    assert len(repo.listar()) == 2


def test_categoria_eliminar_existente():
    repo = CategoriaRepository()
    repo.add_categoria(crear_categoria(id=1))
    assert repo.eliminar(1) is True
    assert repo.obtener_categoria(1) is None


def test_categoria_eliminar_inexistente():
    repo = CategoriaRepository()
    assert repo.eliminar(99) is False