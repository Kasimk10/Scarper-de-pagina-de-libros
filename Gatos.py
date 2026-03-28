#def
def validacion_positiva(num):
    while num < 0:
        print("El número no puede ser negativo.")
        try:
            num = int(input("Ingrese un número positivo: "))
        except ValueError:
            print("Entrada inválida. Debe ingresar un número entero.")
            num = -1
    return num


def ingresar_categoria():
    print("\n" + "="*40)
    print("Categorías disponibles:")
    print("Comida")
    print("Ocio")
    print("Transporte")
    print("="*40)
    categoria = input("Ingrese la categoría del gasto: ").capitalize()
    while categoria not in ["Comida", "Ocio", "Transporte"]:
        print("Categoría no válida. Por favor, elija una categoría de la lista.")
        categoria = input("Ingrese la categoría del gasto: ").capitalize()
    return categoria

def ingresar_gasto():
    categoria=ingresar_categoria()
    print(f"\nIngrese el monto del gasto para la categoría {categoria}")
    while True:
        try:
            monto = int(input("Monto: "))
            break
        except ValueError:
            print("Entrada inválida. Debe ingresar un número entero.")
    monto=validacion_positiva(monto)
    print(f"✓ Gasto de {monto} registrado en {categoria}\n")
    return [categoria, monto]

def mostar_gastos(gastos):
    print("\n" + "="*40)
    print("Gastos por categoría:")
    print("="*40)
    for categoria in gastos:
        print(f"{categoria}: ${gastos[categoria]}")
    print("="*40 + "\n")

def restar_gastos(gastos):
    categoria=ingresar_categoria()
    print(f"\nIngrese el monto a restar para la categoría {categoria}")
    while True:
        try:
            monto = int(input("Monto: "))
            break
        except ValueError:
            print("Entrada inválida. Debe ingresar un número entero.")
    monto=validacion_positiva(monto)
    if monto > gastos[categoria]:
        print(" No se puede restar un monto mayor al gasto registrado.\n")
    else:
        gastos[categoria] -= monto
        print(f" Se restaron {monto} de {categoria}\n")
    

#main
gastos = {"Comida": 0, "Ocio": 0, "Transporte": 0}

while True:
    print("\n" + "="*40)
    print("GESTOR DE GASTOS")
    print("="*40)
    print("1. Registrar gasto")
    print("2. Ver gastos")
    print("3. Restar gastos")
    print("4. Salir")
    print("="*40)
    opcion = input("Elige una opción: ")
    
    if opcion == '1':
        resultado = ingresar_gasto()
        gastos[resultado[0]] += resultado[1]     #posicion 0 es categoria y posicion 1 es monto
    elif opcion == '2':
        mostar_gastos(gastos)
    elif opcion == '3':
        restar_gastos(gastos)
    elif opcion == '4':
        print("\n¡Hasta luego!\n")
        break
    else:
        print("\n Opción no válida. Intenta de nuevo.\n")


    
