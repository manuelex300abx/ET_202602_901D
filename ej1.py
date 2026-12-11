def menu_principal():
    print("---Menu principal")
    print("1.-unidades por categoria: ")
    print("2.-busqueda de herramientas por rango de precio: ")
    print("3.-actualizar precio de herramienta: ")
    print("4.-agregar herramienta: ")
    print("5.-eliminar herramienta")
    print("6.-salir")


def leer_opcion():
    try:
        opcion = int(input("Seleccione una opcion entre 1 y 6: "))
        if opcion >=1 and opcion <= 6:
            return opcion
        else:
            print("escoja una opcion entre 1 y 6.")
    except ValueError:
        print("no se a seleccionado un dato valido.")

def validar_codigo(codigo):
    try:
        if codigo is None:
            return False
        codigo_sin_espacios = codigo.strip()
        if codigo_sin_espacios == "":
            return False
        else:
            return True
    except ValueError:
        return False

def validar_unidades(unidades):
    try:
        numero = int(unidades)
    except ValueError:
        return False
    if numero >=1:
        return True
    else:
        return False

def validar_precio(precio):
    try:
        numero = float(precio)
    except ValueError:
        return False
    if numero >=1:
        return True
    else:
        return False

def unidades_por_categoria(categoria):
    unidades = input("las unidades por categoria son: ")
    unidades = herramientas(categoria)
    herramientas ={
        'H001': ['taladro percutor','electrica','taladro','bosch','Alemania',True],
        'H002': ['martillo carpintero','manual','martillo','stanley','Usa',False],
        'H003':['Sierra circular','electrica','manual','sierra','DeWalt','Usa',True],
        'H004':['Nivel laser','medicion','nivel','leica','Suiza',True],
        'H005':['juego llaves','manual','llave','Tramontina','Brasil',False],
        'H006':['Lijadora orbital','electrica','lijadora','Makita','Japon',True]
    }
    bodega = {
        'H001':[89990, 8],
        'H002':[12990, 15],
        'H003':[14990, 3],
        'H004':[19990, 0],
        'H005':[34990, 6],
        'H006':[79990, 4]
    }

def buscar_herramientas(herramientas_disponibles):
    print("---Buscar herramientas---")
    nombre_buscar = input("")
def actualizar_precio(herramientas_disponibles):
    print("---actualizar precio---")
    precio_nuevo = validar_precio(precio)
    if precio_nuevo is None:
        print("el codigo no existe.")
    else:
        print("desea actualizar el precio(S/N): ")
        
def agregar_herramienta(herramientas_disponibles):
    herramienta_agregar = input("que herramienta desea agregar: ")

    
def eliminar_herramienta(herramientas_disponibles):
    herramienta_eliminar = input("que herramienta desea eliminar: ")
def main():
    cursos_disponibles = []
    while True:
        menu_principal()
        opcion = leer_opcion()
        match opcion:
            case 1:
                unidades_por_categoria()
            case 2:
                buscar_herramientas()
            case 3:
                actualizar_precio()
            case 4:
                agregar_herramienta()
            case 5:
                eliminar_herramienta()
            case 6:
                print("programa finalizado.")
                break

main()
