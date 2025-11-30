
# Uso de condicionales if, elif, else

print("\n--- Analizador de Números ---")
print("Este programa verifica si un número es positivo, negativo o cero.")
print("-" * 50) 


numero_str = input("Ingrese un número (entero o decimal): ")
try:
    # Intentar convertir la entrada a un número
    numero = float(numero_str) 

    if numero > 0:
        print(f"El número {numero} es POSITIVO.")
        
    elif numero < 0:
        print(f"El número {numero} es NEGATIVO.")
        
    else:
        print("El número ingresado es CERO.")
        
except ValueError:
    # Bloque de manejo de error 
    print("\nError: El valor ingresado no es un número válido.")