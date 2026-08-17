# ==========================================
# 1. CLASE PERSONA
# ==========================================
print("--- EJERCICIO 1: Clase Persona ---")

class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad
        
    def mostrar_datos(self):
        print(f"Nombre: {self.nombre}, Edad: {self.edad} años")

# Creación de dos objetos
persona1 = Persona("Carlos", 20)
persona2 = Persona("Ana", 19)

print("Datos de la primera persona:")
persona1.mostrar_datos()
print("Datos de la segunda persona:")
persona2.mostrar_datos()
print()


# ==========================================
# 2. CLASE RECTÁNGULO
# ==========================================
print("--- EJERCICIO 2: Clase Rectángulo ---")

class Rectangulo:
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura
        
    def calcular_area(self):
        area = self.base * self.altura
        print(f"El área del rectángulo es: {area}")

try:
    base_usuario = float(input("Ingrese la base del rectángulo: "))
    altura_usuario = float(input("Ingrese la altura del rectángulo: "))
    
    rectangulo1 = Rectangulo(base_usuario, altura_usuario)
    rectangulo1.calcular_area()
except ValueError:
    print("Error: Ingrese valores numéricos válidos.")
print()


# ==========================================
# 3. CLASE ESTUDIANTE
# ==========================================
print("--- EJERCICIO 3: Clase Estudiante ---")

class Estudiante:
    def __init__(self, nombre, nota1, nota2):
        self.nombre = nombre
        self.nota1 = nota1
        self.nota2 = nota2
        
    def calcular_promedio(self):
        return (self.nota1 + self.nota2) / 2
        
    def verificar_estado(self):
        promedio = self.calcular_promedio()
        print(f"Estudiante: {self.nombre}")
        print(f"Promedio: {promedio:.2f}")
        if promedio >= 6.0:
            print("Estado: Aprobado\n")
        else:
            print("Estado: Reprobado\n")

try:
    nombre_est = input("Ingrese el nombre del estudiante: ")
    n1 = float(input("Ingrese la nota 1: "))
    n2 = float(input("Ingrese la nota 2: "))
    
    estudiante_obj = Estudiante(nombre_est, n1, n2)
    estudiante_obj.verificar_estado()
except ValueError:
    print("Error: Ingrese notas numéricas válidas.\n")


# ==========================================
# 4. CLASE CUENTA BANCARIA
# ==========================================
print("--- EJERCICIO 4: Clase Cuenta Bancaria ---")

class CuentaBancaria:
    def __init__(self, titular, saldo_inicial):
        self.titular = titular
        self.saldo = saldo_inicial
        
    def depositar(self, monto):
        if monto > 0:
            self.saldo += monto
            print(f"Depósito exitoso. Nuevo saldo: ${self.saldo:.2f}")
        else:
            print("Error: El monto a depositar debe ser mayor a cero.")
            
    def retirar(self, monto):
        if 0 < monto <= self.saldo:
            self.saldo -= monto
            print(f"Retiro exitoso. Nuevo saldo: ${self.saldo:.2f}")
        else:
            print("Error: Saldo insuficiente o monto inválido.")
            
    def mostrar_saldo(self):
        print(f"Titular: {self.titular} | Saldo disponible: ${self.saldo:.2f}")

try:
    titular_cuenta = input("Ingrese el nombre del titular de la cuenta: ")
    saldo_inicial = float(input("Ingrese el saldo inicial: "))
    
    cuenta = CuentaBancaria(titular_cuenta, saldo_inicial)
    
    cuenta.mostrar_saldo()
    
    monto_deposito = float(input("Ingrese una cantidad a depositar: "))
    cuenta.depositar(monto_deposito)
    
    monto_retiro = float(input("Ingrese una cantidad a retirar: "))
    cuenta.retirar(monto_retiro)
    
    cuenta.mostrar_saldo()
except ValueError:
    print("Error: Ingrese valores numéricos válidos para las transacciones.")