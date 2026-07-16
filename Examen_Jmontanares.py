from Examen_JMontanares_Funciones import *

def main():

    productos = {
        'M001': ['Alimento Premium', 'comida', 'DogPlus', 10, True, False],
        'M002': ['Arena Aglomerante', 'higiene', 'CatClean', 8, False, False],
        'M003': ['Snack Dental', 'snack', 'BiteJoy', 1, True, True],
        'M004': ['Shampoo Suave', 'higiene', 'PetCare', 0.5, False, True],
        'M005': ['Correa Nylon', 'accesorio', 'WalkPro', 0.3, True, False],
        'M006': ['Cama Mediana', 'accesorio', 'CozyPet', 2, False, False]
    }

    stock = {
        'M001': [32990, 12],
        'M002': [9990, 0],
        'M003': [5490, 25],
        'M004': [7990, 5],
        'M005': [11990, 7],
        'M006': [24990, 3]
    }

    while True:

        mostrar_menu()

        opcion = leer_opcion()

        if opcion == 1:

            categoria = input("Ingrese categoría a consultar: ")
            unidades_categoria(categoria, productos, stock)

        elif opcion == 2:

            while True:
                try:
                    p_min = int(input("Ingrese precio mínimo: "))
                    p_max = int(input("Ingrese precio máximo: "))

                    if p_min >= 0 and p_max >= 0 and p_min <= p_max:
                        break
                    else:
                        print("Rango inválido")

                except ValueError:
                    print("Debe ingresar valores enteros")

            busqueda_precio(p_min, p_max, productos, stock)

        elif opcion == 3:

            while True:

                codigo = input("Ingrese código del producto: ")

                while True:
                    try:
                        nuevo_precio = int(input("Ingrese nuevo precio: "))
                        if nuevo_precio > 0:
                            break
                        else:
                            print("El precio debe ser mayor que cero.")
                    except ValueError:
                        print("Debe ingresar un número entero.")

                if actualizar_precio(codigo, nuevo_precio, productos, stock):
                    print("Precio actualizado")
                else:
                    print("El código no existe")

                seguir = input("¿Desea actualizar otro precio (s/n)?: ")

                if seguir.lower() == "n":
                    break

        elif opcion == 4:

            codigo = input("Ingrese código: ")
            nombre = input("Ingrese nombre: ")
            categoria = input("Ingrese categoría: ")
            marca = input("Ingrese marca: ")
            peso = input("Ingrese peso (kg): ")
            importado = input("¿Es importado? (s/n): ")
            cachorro = input("¿Es para cachorro? (s/n): ")
            precio = input("Ingrese precio: ")
            unidades = input("Ingrese unidades: ")

            if not validar_codigo(codigo, productos):
                print("Código inválido")

            elif not validar_texto(nombre):
                print("Nombre inválido")

            elif not validar_texto(categoria):
                print("Categoría inválida")

            elif not validar_texto(marca):
                print("Marca inválida")

            elif not validar_peso(peso):
                print("Peso inválido")

            elif not validar_sn(importado):
                print("Dato de importación inválido")

            elif not validar_sn(cachorro):
                print("Dato de cachorro inválido")

            elif not validar_precio(precio):
                print("Precio inválido")

            elif not validar_unidades(unidades):
                print("Unidades inválidas")

            else:

                if agregar_producto(
                    codigo,
                    nombre,
                    categoria,
                    marca,
                    peso,
                    importado,
                    cachorro,
                    precio,
                    unidades,
                    productos,
                    stock
                ):
                    print("Producto agregado")
                else:
                    print("El código ya existe")

        elif opcion == 5:

            codigo = input("Ingrese código del producto: ")

            if eliminar_producto(codigo, productos, stock):
                print("Producto eliminado")
            else:
                print("El código no existe")

        elif opcion == 6:

            print("Programa finalizado.")
            break


main()