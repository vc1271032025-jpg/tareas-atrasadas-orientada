try:
    dia = int(input("Ingresa un número del 1 al 7 para conocer el día de la semana: "))
    
    if dia == 1:
        print("Lunes")
    elif dia == 2:
        print("Martes")
    elif dia == 3:
        print("Miércoles")
    elif dia == 4:
        print("Jueves")
    elif dia == 5:
        print("Viernes")
    elif dia == 6:
        print("Sábado")
    elif dia == 7:
        print("Domingo")
    else:
        print("Error: El número está fuera del rango (debe ser del 1 al 7).")
except ValueError:
    print("Error: Debes ingresar un número entero válido.")