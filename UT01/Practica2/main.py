from models.Producto import Producto
from repositories.ProductoRepository import ProductoRepository

repo = ProductoRepository()
repo.guardar(Producto(1, "Ratón", "", 9.5, 10, 1))
repo.guardar(Producto(2, "Teclado", "", 45.0, 5, 1))
repo.guardar(Producto(3, "Monitor", "", 120.0, 2, 1))

print(repo.obtener_producto(1))   # ¿Qué producto esperas? ¿Cuál sale?
repo.eliminar(1)
print(repo.obtener_producto(2))   # ¿Qué ocurre ahora?