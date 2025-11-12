# Solicitar datos al usuario
nombre = input("¿Cúal es tu nombre?")
año_nacimiento = int(input("¿En qué año naciste?"))

# Calcular edad (año actual aproximado: 2025)

año_actual = 2025
edad = año_actual - año_nacimiento

# Verificar mayoría de edad

es_mayor = edad >= 18

# Mostrar resultado por consola

print(f"Hola {nombre}, tienes aproximadamente {edad} años.")

if es_mayor:
    print("Eres mayor de edad.")
else:
    print("Eres menor de edad.")