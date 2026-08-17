# ==========================================
# EJERCICIO 1 – CLASIFICACIÓN DE TRIÁNGULOS
# ==========================================
print("--- EJERCICIO 1: Clasificación de Triángulos ---")
try:
    lado1 = float(input("Ingrese el primer lado: "))
    lado2 = float(input("Ingrese el segundo lado: "))
    lado3 = float(input("Ingrese el tercer lado: "))
    
    if lado1 == lado2 and lado2 == lado3:
        print("El triángulo es Equilátero.\n")
    elif lado1 == lado2 or lado1 == lado3 or lado2 == lado3:
        print("El triángulo es Isósceles.\n")
    else:
        print("El triángulo es Escaleno.\n")
except ValueError:
    print("Error: Ingrese valores numéricos válidos para los lados.\n")


# ==========================================
# EJERCICIO 2 – VERIFICACIÓN DE CONTRASEÑA
# ==========================================
print("--- EJERCICIO 2: Verificación de Contraseña ---")
contrasena_correcta = "secreto123"
contrasena_ingresada = input("Ingrese la contraseña: ")

if contrasena_ingresada == contrasena_correcta:
    print("Acceso permitido\n")
else:
    print("Acceso denegado\n")


# ==========================================
# EJERCICIO 3 – CÁLCULO DE DESCUENTO ADICIONAL
# ==========================================
print("--- EJERCICIO 3: Cálculo de Descuento Adicional ---")
try:
    precio = float(input("Ingrese el precio del artículo: "))
    descuento_usuario = float(input("Ingrese el porcentaje de descuento: "))
    
    # Cálculo del descuento inicial ingresado por el usuario
    monto_desc_usuario = precio * (descuento_usuario / 100)
    precio_con_desc_usuario = precio - monto_desc_usuario
    
    descuento_adicional_aplicado = False
    
    # Condición para descuento adicional (precio >= 1000 Y descuento >= 10)
    if precio >= 1000 and descuento_usuario >= 10:
        descuento_adicional_aplicado = True
        # Aplicando un 5% de descuento adicional sobre el precio base o acumulado
        monto_desc_adicional = precio * 0.05
        precio_final = precio_con_desc_usuario - monto_desc_adicional
    else:
        precio_final = precio_con_desc_usuario
        
    print(f"\nDescuento ingresado: {descuento_usuario}%")
    if descuento_adicional_aplicado:
        print("Descuento adicional aplicado: 5%")
    else:
        print("Descuento adicional aplicado: 0%")
        
    print(f"Precio final: ${precio_final:.2f}\n")
except ValueError:
    print("Error: Ingrese valores numéricos válidos.\n")


# ==========================================
# EJERCICIO 4 – COMPARACIÓN DE NÚMEROS
# ==========================================
print("--- EJERCICIO 4: Comparación de Números ---")
try:
    num1 = int(input("Ingrese el primer número: "))
    num2 = int(input("Ingrese el segundo número: "))
    
    if num1 > num2:
        print(f"El número {num1} es mayor que {num2}.\n")
    elif num2 > num1:
        print(f"El número {num2} es mayor que {num1}.\n")
    else:
        print("Los números son iguales.\n")
except ValueError:
    print("Error: Ingrese números enteros válidos.\n")