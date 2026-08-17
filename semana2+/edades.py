try:
    edad = int(input("Ingresa tu edad: "))
    
    if edad < 0:
        print("Error: La edad no puede ser negativa.")
    elif edad <= 12:
        print("Categoría: Niño")
    elif edad <= 19:
        print("Categoría: Adolescente")
    elif edad <= 39:
        print("Categoría: Adulto Joven")
    elif edad <= 59:
        print("Categoría: Adulto")
    else:
        print("Categoría: Adulto Mayor")
except ValueError:
    print("Error: Debes ingresar un número entero válido.")