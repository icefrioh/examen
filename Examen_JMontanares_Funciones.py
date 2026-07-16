categoria = {}
productos = {}
stock = {}

def mostrar_menu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Unidades por categoría")
    print("2. Búsqueda de productos por rango de precio")
    print("3. Actualizar precio de producto")
    print("4. Agregar producto")
    print("5. Eliminar producto")
    print("6. Salir")
    print("=====================================")


def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese opcion: "))
            if 1 <= opcion <= 6:
                return opcion
            print("Debe seleccionar una opción válida")

        except ValueError:
            print("Debe seleccionar una opción válida")

def unidades_categoria(categoria, productos, stock):
    total = 0
    for codigo in productos:
        if productos[codigo][1].lower() == categoria.lower():
            total += stock[codigo][1]
    print("El total de unidades disponibles es:", total)


def buscar_codigo(codigo, productos):
    codigo = codigo.upper()
    for cod in productos:
        if cod.upper() == codigo:
            return True
    return False

def busqueda_precio(p_min, p_max, productos, stock):
    lista = []
    for codigo in stock:
        precio = stock[codigo][0]
        unidades = stock[codigo][1]
        if p_min <= precio <= p_max and unidades > 0:
            nombre = productos[codigo][0]
            lista.append(nombre + "--" + codigo)
    lista.sort()

    if len(lista) == 0:
        print("No hay productos en ese rango de precios.")
    else:
        print(lista)

def actualizar_precio(codigo, nuevo_precio, productos, stock):
    codigo = codigo.upper()
    for cod in stock:
        if cod.upper() == codigo:
            stock[cod][0] = nuevo_precio
            return True
    return False

def agregar_producto(codigo, nombre, categoria, marca,
                     peso, importado, cachorro,
                     precio, unidades,
                     productos, stock):
    codigo = codigo.upper()
    if buscar_codigo(codigo, productos):
        return False

    productos[codigo] = [
        nombre,
        categoria,
        marca,
        float(peso),
        importado.lower() == "s",
        cachorro.lower() == "s"
    ]

    stock[codigo] = [
        int(precio),
        int(unidades)
    ]
    return True

def eliminar_producto(codigo, productos, stock):
    codigo = codigo.upper()
    for cod in list(productos.keys()):
        if cod.upper() == codigo:
            del productos[cod]
            del stock[cod]
            return True
    return False

def validar_codigo(codigo, productos):
    if len(codigo.strip()) == 0:
        return False
    if buscar_codigo(codigo, productos):
        return False
    return True


def validar_texto(texto):
    return len(texto.strip()) > 0


def validar_peso(peso):
    try:
        valor = float(peso)
        return valor > 0
    except ValueError:
        return False


def validar_sn(valor):
    return valor.lower() == "s" or valor.lower() == "n"


def validar_precio(precio):
    try:
        valor = int(precio)
        return valor > 0
    except ValueError:
        return False


def validar_unidades(unidades):
    try:
        valor = int(unidades)
        return valor >= 0
    except ValueError:
        return False
