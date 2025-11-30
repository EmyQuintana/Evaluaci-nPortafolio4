
# Uso de funciones para la reutilización de código. CALCULO DE DIFERENTES AREAS GEOMETRICAS.

import math

def area_cuadrado(lado):
    """Calcula el área de un cuadrado."""
    return lado * lado

def area_rectangulo(base, altura):
    """Calcula el área de un rectángulo."""
    return base * altura

def area_circulo(radio):
    """Calcula el área de un círculo."""
    return math.pi * (radio ** 2)

def area_triangulo(base, altura):
    """Calcula el área de un triángulo."""
    return (base * altura) / 2


def mostrar_menu():
    print('\n' + "="*40)
    print("   CALCULADORA DE ÁREAS GEOMETRICAS")
    print('='*40)
    print("1. Cuadrado")
    print("2. Rectángulo")
    print("3. Círculo")
    print("4. Triángulo")
    print("5. Salir")
    print('----------------------------------------')

def main():
    while True:
        mostrar_menu()
        opcion = input("Selecciona una opción (1-5): ")
        
        if opcion == "5":
            print("\n¡Calculos finalizados! Hasta luego.")
            break
            
        try:
            if opcion == "1":
                lado = float(input("Ingrese el lado del cuadrado: "))
                print(f"El área del cuadrado es: {area_cuadrado(lado):.2f}")
                
            elif opcion == "2":
                base = float(input("Ingrese la base del rectángulo: "))
                altura = float(input("Ingrese la altura del rectángulo: "))
                print(f"El área del rectángulo es: {area_rectangulo(base, altura):.2f}")
                
            elif opcion == "3":
                radio = float(input("Ingrese el radio del círculo: "))
                print(f"El área del círculo es: {area_circulo(radio):.2f}")
                
            elif opcion == "4":
                base = float(input("Ingrese la base del triángulo: "))
                altura = float(input("Ingrese la altura del triángulo: "))
                print(f"El área del triángulo es: {area_triangulo(base, altura):.2f}")
                
            else:
                print("\n Opción no válida. Por favor, ingrese un número del 1 al 5.")
                
        except ValueError:
            print("\nError: Entrada inválida. Por favor, ingrese solo valores numéricos.")
            
if __name__ == "__main__":
    main()