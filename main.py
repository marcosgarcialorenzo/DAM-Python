def funcion1():
    print("Introduce una palabra")
    palabra = input()
    print("1. Todas a minúscula");
    print("2. Todas a mayúscula");
    print("3. La primera a mayúscula");
    print("Introduce la opción")
    opción = int(input())
    if opción == 1:
        print(palabra.lower())
    elif opción == 2:
        print(palabra.upper())
    elif opción == 3:
        print(palabra.capitalize())

funcion1()