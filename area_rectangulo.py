"""
Programa: Cálculo del área de un rectángulo
Autor: Miguel Palma
Descripción:
Este programa solicita al usuario la base y la altura de un rectángulo,
calcula su área y muestra el resultado en pantalla.
Se utilizan diferentes tipos de datos y buenas prácticas de nomenclatura.
"""

# Función para calcular el área del rectángulo
def calcular_area_rectangulo(base, altura):
    area = base * altura
    return area


# Solicitud de datos al usuario
nombre_usuario = input("Ingrese su nombre: ")          # String
base_rectangulo = float(input("Ingrese la base: "))     # Float
altura_rectangulo = float(input("Ingrese la altura: ")) # Float

# Cálculo del área
area_resultado = calcular_area_rectangulo(base_rectangulo, altura_rectangulo)

# Variable booleana
area_valida = area_resultado > 0  # Boolean

# Mostrar resultados
print("\n--- RESULTADOS ---")
print(f"Usuario: {nombre_usuario}")
print(f"El área del rectángulo es: {area_resultado}")
print(f"¿El área es válida?: {area_valida}")