import pytest
from pydantic import ValidationError
from models.producto import Producto
from models.categoria import Categoria


# ---------- Producto ----------
def test_producto_valido():
    p = Producto(id=1, nombre="Pan", precio=1.5, stock=10, categoria_id=1)
    assert p.nombre == "Pan"
    assert p.precio == 1.5
    assert p.descripcion is None


def test_producto_con_descripcion():
    p = Producto(id=1, nombre="Pan", descripcion="Pan de molde", precio=1.5, stock=10, categoria_id=1)
    assert p.descripcion == "Pan de molde"


def test_producto_nombre_vacio_lanza_error():
    with pytest.raises(ValidationError):
        Producto(id=1, nombre="", precio=1.5, stock=10, categoria_id=1)


def test_producto_precio_negativo_lanza_error():
    with pytest.raises(ValidationError):
        Producto(id=1, nombre="Pan", precio=-5, stock=10, categoria_id=1)


def test_producto_precio_cero_lanza_error():
    # La regla es gt=0 (mayor que cero), así que 0 no vale
    with pytest.raises(ValidationError):
        Producto(id=1, nombre="Pan", precio=0, stock=10, categoria_id=1)


def test_producto_stock_negativo_lanza_error():
    with pytest.raises(ValidationError):
        Producto(id=1, nombre="Pan", precio=1.5, stock=-1, categoria_id=1)


def test_producto_stock_cero_es_valido():
    # La regla es ge=0 (mayor o igual que cero), así que 0 sí vale
    p = Producto(id=1, nombre="Pan", precio=1.5, stock=0, categoria_id=1)
    assert p.stock == 0


def test_producto_asignar_precio_negativo_lanza_error():
    # Comprueba que validate_assignment funciona
    p = Producto(id=1, nombre="Pan", precio=1.5, stock=10, categoria_id=1)
    with pytest.raises(ValidationError):
        p.precio = -3


def test_producto_asignar_valor_valido():
    p = Producto(id=1, nombre="Pan", precio=1.5, stock=10, categoria_id=1)
    p.precio = 2.0
    assert p.precio == 2.0


# ---------- Categoria ----------
def test_categoria_valida():
    c = Categoria(id=1, nombre="Panadería")
    assert c.nombre == "Panadería"
    assert c.descripcion is None


def test_categoria_nombre_vacio_lanza_error():
    with pytest.raises(ValidationError):
        Categoria(id=1, nombre="")