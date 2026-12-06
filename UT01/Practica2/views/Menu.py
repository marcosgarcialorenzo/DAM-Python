from UT01.Practica2.repositories import ProductoRepository

def mostrar_menu():
    opcion = -1
    while opcion != 0:
        print("Menú de opciones:")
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
            # Lógica para dar de alta un producto
        elif opcion == 2:
            print("Baja de producto")
            # Lógica para dar de baja un producto
        elif opcion == 3:
            print("Modificar producto")
            # Lógica para modificar un producto
        elif opcion == 4:
            print("Consultar productos")
            # Lógica para consultar productos
        elif opcion == 5:
            print("Alta de categoría")
            # Lógica para dar de alta una categoría
        elif opcion == 6:
            print("Baja de categoría")
            # Lógica para dar de baja una categoría
        elif opcion == 7:
            print("Consultar categorías")
            # Lógica para consultar categorías
        elif opcion == 8:
            print("Buscar productos por categoría")
            # Lógica para buscar productos por categoría
        elif opcion == 0:
            print("Saliendo del programa...")
            break
