def menu_principal():
    print("Menu principal")
    print("1.-unidad por categoria")
    print("2.-busqueda de herramienta por rango precio")
    print("3.-actualizar precio herramienta")
    print("4.-agregar herramienta")
    print("5.-eliminar herramienta")
    print("6.- salir")


def leer_opcion():
    try:
        opcion = int(input("Seleccione una opcion del 1 al 6: "))
        if opcion >= 1 and opcion <=6:
            return opcion
        else:
            print("selecciona una opcion entre 1 y 6.")

    except ValueError:
        print("error selecione una opcion entre 1 y 6.")

def validar_nombre(nombre):
    try:
        if nombre is None:
            return False
        nombre_sin_espacios = nombre.strip()
        if nombre_sin_espacios == "":
            return False
        else:
            return True
    except ValueError:
        return False


def validar_cantidad_horas(horas):
    try:
        numero = int(horas)
    except ValueError:
        return False
    if numero >=1:
        return True
    else:
        return False

def validar_costo(costo):
    try:
        numero = float(costo)
    except ValueError:
        return False
    if numero >=1:
        return True
    else:
        return False

def unidades_categoria(herramientas_disponibles):
    print("mostrar herramienta.")

    nombre = input("ingrese el nombre de la herramienta que desea a ver: ")
    validar_nombre(nombre)
    if not validar_nombre(nombre):
        print("el nombre no puede estar vacio.")

        return
    herramientas={
        'H001':['Taladro percutor','electrica','taladro','bosh','alemania',True],
        'H002':['Martillo carpintero','manual',',martillo','Stanley','Usa',False],
        'H003':['Sierra circular','electrica','sierra','DeWalt','Usa',True],
        'H004':['Nivel laser','medicion','nivel','Leica','Suiza',True],
        'H005':['Juego llaves','manual','llave','Tramotina','Brasil',False],
        'H006':['Lijadora orbital','electrica','lijadora','makita','Japon',True]

    }
    bodega ={
        'H001': [89990, 8],
        'H002': [12990, 15],
        'H003': [149990, 3],
        'H004': [199990, 0],
        'H005': [34990, 6],
        'H006': [79990, 4]
    }

def herramienta_por_nombre(herramientas_disponibles,buscar_nombre):
    for i in range(len(herramientas_disponibles)):
        curso = herramientas_disponibles[i]
        nombre_herramienta = herramientas_disponibles["nombre"]
        if herramientas_disponibles.lower()== buscar_nombre.lower():
            return i
    return -1

def buscar_herramienta(herramientas_disponibles):
    buscar_nombre = input("Ingrese el nombre del taller a buscar: ")
    buscar_nombre=buscar_nombre.strip()
    if buscar_nombre=="":
        print("el nombre debe contener espacios.")
        return
    posicion = herramienta_por_nombre(herramientas_disponibles,buscar_nombre)
    if posicion != -1:
        herramienta_1 = herramientas_disponibles[posicion]
        print("herramientas: "+str(posicion))
        print("categoria: "+str(herramienta_1["subcategoria"]))
        print("subcategoria: "+str(herramienta_1["subcategoria"]))
        print("precio: "+str(herramienta_1["precio"]))
        if herramienta_1["certificado"]:
            print("certificable.")
        else:
            print("no certificable.")
    else:
        print("el curso no existe.")

def eliminar_herramienta(herramientas_disponibles):
    print("eliminar curso.")
    nombre_eliminar = input("ingresa el nombre del curso que deseas eliminar: ")
    nombre_eliminar = nombre_eliminar.strip()
    if nombre_eliminar == "":
        print("el nombre no debe estar vacio.")
        return
    posicion = herramienta_por_nombre(herramientas_disponibles,nombre_eliminar)
    if posicion!=-1:
        herramienta_eliminado = herramientas_disponibles.pop(posicion)
        print("la herramienta a sido eliminada con exito.")
    else:
        print("la herramienta no se encuentra registrado.")


def mostrar_herramientas(herramientas_disponibles):
    print("lista de cursos.")
    if len(herramientas_disponibles)==0:
        print("no hay cursos registrados")
        return
    buscar_herramienta(herramientas_disponibles)
    for i in range(len(herramientas_disponibles)):
        herramienta = herramientas_disponibles[i]
        print("nombre: "+herramienta["nombre"])
        print("categoria: "+str(herramienta["categoria"]))
        print("categoria: "+str(herramienta["categoria"]))
        if herramienta["encontrada"]:
            print("esta en la lista.")
        else:
            print("no esta en la lista.")

def main():
    herramientas_disponibles = []
    while True:
        menu_principal()
        opcion = leer_opcion()
        match opcion:
            case 1:
                unidades_categoria(herramientas_disponibles)
            case 2:
                buscar_herramienta(herramientas_disponibles)
            case 4:
                buscar_herramienta(herramientas_disponibles)
            case 5:
                eliminar_herramienta(herramientas_disponibles)
            case 6:
                print("gracias por usar nuestro sistema.")
                break
main()
