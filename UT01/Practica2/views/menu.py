from Practica2.models.producto import Producto
from Practica2.models.categoria import Categoria


def mostrar_menu(repo_productos, repo_categorias):
    opcion = -1
    while opcion != 0:
        print("\nMenú de opciones:")
        print("1. Alta de producto")
        print("2. Baja de producto")
        print("3. Modificar producto")
        print("4. Consultar productos")
        print("5. Alta de categoría")
        print("6. Baja de categoría")
        print("7. Consultar categorías")
        print("8. Buscar productos por categoría")
        print("0. Salir")
        opcion = int(input("\nSeleccione una opción: "))

        if opcion == 1:
            print("Alta de producto")
            nombre = input("Ingrese el nombre del producto: ")
            descripcion = input("Ingrese la descripción del producto: ")
            precio = float(input("Ingrese el precio del producto: "))
            stock = int(input("Ingrese el stock del producto: "))
            categoria_id = int(input("Ingrese el id de la categoría del producto: "))
            if repo_categorias.obtener_categoria(categoria_id) is None:
                print("Esa categoría no existe")
            else:
                id_producto = repo_productos.siguiente_id()
                producto = Producto(id_producto, nombre, descripcion, precio, stock, categoria_id)
                repo_productos.add_producto(producto)
                print("Producto añadido con id", id_producto)

        elif opcion == 2:
            print("Baja de producto")
            id_producto = int(input("Ingrese el id del producto a eliminar: "))
            if repo_productos.eliminar(id_producto):
                print("Producto eliminado")
            else:
                print("No existe ese producto")

        elif opcion == 3:
            print("Modificar producto")
            id_producto = int(input("Ingrese el id del producto a modificar: "))
            producto = repo_productos.obtener_producto(id_producto)
            if producto is None:
                print("No existe ese producto")
            else:
                producto.nombre = input("Nuevo nombre: ")
                producto.descripcion = input("Nueva descripción: ")
                producto.precio = float(input("Nuevo precio: "))
                producto.stock = int(input("Nuevo stock: "))
                categoria_id = int(input("Nuevo id de categoría: "))
                if repo_categorias.obtener_categoria(categoria_id) is None:
                    print("Esa categoría no existe, se mantiene la anterior")
                else:
                    producto.categoria_id = categoria_id
                print("Producto modificado")

        elif opcion == 4:
            print("Consultar productos")
            productos = repo_productos.listar()
            if len(productos) == 0:
                print("No hay productos")
            for producto in productos:
                print(producto)

        elif opcion == 5:
            print("Alta de categoría")
            nombre = input("Ingrese el nombre de la categoría: ")
            descripcion = input("Ingrese la descripción de la categoría: ")
            id_categoria = repo_categorias.siguiente_id()
            categoria = Categoria(id_categoria, nombre, descripcion)
            repo_categorias.add_categoria(categoria)
            print("Categoría añadida con id", id_categoria)

        elif opcion == 6:
            print("Baja de categoría")
            id_categoria = int(input("Ingrese el id de la categoría a eliminar: "))
            if repo_categorias.obtener_categoria(id_categoria) is None:
                print("No existe esa categoría")
            elif len(repo_productos.buscar_por_categoria(id_categoria)) > 0:
                print("No se puede eliminar, tiene productos asociados")
            else:
                repo_categorias.eliminar(id_categoria)
                print("Categoría eliminada")

        elif opcion == 7:
            print("Consultar categorías")
            categorias = repo_categorias.listar()
            if len(categorias) == 0:
                print("No hay categorías")
            for categoria in categorias:
                print(f"[{categoria.id}] {categoria.nombre} - {categoria.descripcion}")

        elif opcion == 8:
            print("Buscar productos por categoría")
            id_categoria = int(input("Ingrese el id de la categoría: "))
            productos = repo_productos.buscar_por_categoria(id_categoria)
            if len(productos) == 0:
                print("No hay productos en esa categoría")
            for producto in productos:
                print(producto)

        elif opcion == 0:
            print("Saliendo del programa...")

        else:
            print("Opción no válida")
