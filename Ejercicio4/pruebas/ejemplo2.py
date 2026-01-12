"""
Ejemplo de archivo Python para probar el editor
"""

def saludar(nombre):
    """Función que saluda a una persona"""
    return f"Hola, {nombre}!"

def calcular_suma(a, b):
    """Calcula la suma de dos números"""
    return a + b

# Programa principal
if __name__ == "__main__":
    nombre = "Usuario"
    print(saludar(nombre))

    resultado = calcular_suma(5, 3)
    print(f"5 + 3 = {resultado}")

    # Lista de números
    numeros = [1, 2, 3, 4, 5]
    suma_total = sum(numeros)
    print(f"Suma de {numeros} = {suma_total}")
