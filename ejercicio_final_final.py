def mostrar_menu():
    print("""=== MENÚ PRINCIPAL ===
1. Registrar préstamo
2. Buscar préstamo
3. Eliminar préstamo
4. Actualizar seguimiento
5. Mostrar préstamos
6. Salir""")

def leer_opcion():
    while True:
        try:
            opcion = int(input("ingrese opción (1-6)"))
            if 1 <= opcion <= 6:
                return opcion
            print("Error: opción debe estar entre 1 y 6.")
        except:
            print("!Opcinon incorrecta")

def mostrar_prestamos(lista):
    if not lista:
        print("No existen prestamos")
        return
    for prestamo in lista:
        print("Código de prestamo:", prestamo["codigo_prestamo"] )
        print("Titulo del libro:", prestamo["titulo_libro"] )
        print("Categoria:", prestamo["categoria"] )
        print("dias prestamo", prestamo["dias_prestamo"] )
        print("Multa pendiente", prestamo["multa_pendiente"] )
        print("Seguimiento", prestamo["seguimiento"] )

def registrar_prestamo(lista):
    while True:
        codigo_prestamo = input("Ingrese código prestamo: ")
        if validar_codigo_prestamo(codigo_prestamo, lista):
            break
        print("Error: código invalido.")
    while True:
        titulo_libro = input("Ingrese el titulo del libro: ")
        if validar_titulo_libro(titulo_libro):
            break
        print("Error titulo de libro incorrecto.")
    while True:
        categoria = input("ingrese la categoria (A-L-C): ")
        if validar_categoria(categoria):
            break
        print("Error categoria incorrecta.")
    while True:
        dias_prestamo = input("Ingrese la cantidad de dias: ")
        if validar_dias_prestamo(dias_prestamo):
            break
        print("Error cantidad de persona incorrecta.")
    while True:
        multa_pendiente = input("Ingrese las multas de prestamo: ")
        if validar_multa_prestamo(multa_pendiente):
            break
        print("Error cantidad de multas incorrecta.")
    prestamo = {
        "codigo_prestamo": codigo_prestamo,
        "titulo_libro": titulo_libro,
        "categoria": categoria,
        "dias_prestamo": dias_prestamo,
        "multa_pendiente": multa_pendiente,
        "seguimiento": False 
    }
    lista.append(prestamo)
    print("Prestamo registro con exíto.")

def validar_codigo_prestamo(valor, lista):
    if valor.upper()[0] != "P":
        return False
    if len(valor) != 6 or " " in valor:
        return False
    for prestamo in lista:
        if prestamo["codigo_prestamo"]==valor:
            return False
    return True

def validar_titulo_libro(valor):
    if len(valor)<5:
        return False
    for letra in valor:
        if letra.isdigit():
            return False
    return True

def validar_categoria(valor):
    if valor.upper() in("A", "L", "C"):
        return False
    return True

def validar_dias_prestamo(valor):
    try:
        dias_prestamo = int(valor)
        if 1 <= dias_prestamo <= 30:
            return True
        return False
    except:
        return False

def validar_multa_prestamo(valor):
    try:
        multa_pendiente = int(valor)
        if multa_pendiente <= 0:
            return True
        return False
    except:
        return False


def buscar_prestamo(lista, valor):
    for  posicion in range(len(lista)):
        if lista[posicion]["codigo_prestamo"]==valor:
            return posicion

def eliminar_prestamo(lista, valor):
    posicion = buscar_prestamo(lista, valor)
    if posicion == -1:
        print("código no existe.")
    else:
        lista.pop(posicion)
        print("Prestamo eliminado con exíto.")

def actualizar_seguimineto(lista):
    for prestamo in lista:
        if prestamo["dias_prestamos"] >= 5000:
            prestamo["seguiminto"] = True
        else:
            prestamo["segimineto"] = False
    print("Estado de seguimiento actualizados.")


prestamo = []

while True:
    mostrar_menu()
    opcion = leer_opcion()
    if opcion == 1:
        registrar_prestamo()
    elif opcion == 2:
        codigo_prestamo = input("Ingrese codigo prestamo: ")
        posicion = buscar_prestamo(prestamo,codigo_prestamo)
        if posicion == -1:
            print("código de prestamo invalido.")
        else:
            print("prestamo", prestamo[posicion] )
    elif opcion == 3:
        codigo_prestamo = input("Ingrese código prestamo a eliminar: ")
        eliminar_prestamo(prestamo, codigo_prestamo)
    elif opcion ==4:
        actualizar_seguimineto(prestamo)
    elif opcion ==5:
        mostrar_prestamos(prestamo)
    else:
        print("Adios :) ")
        break
    