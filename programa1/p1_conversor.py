
# Conversor de Divisas con variables, operadores, estructuras básicas y control de flujo simple.

print("--- R1: Conversor de Divisas ---")
print("Convierte Pesos Chilenos (CLP) a Dólares (USD) y Bolívares (Bs).")

# Tasas de cambio fijas
TASA_CLP_A_USD = 0.00115
TASA_USD_A_Bs = 36.50

# Solicitud de Monto CLP
while True:
    monto_clp_str = input("\nIngrese el monto a convertir en Pesos Chilenos (CLP): ")
    try:
        monto_clp = float(monto_clp_str) 
        
        if monto_clp < 0:
            print("El monto debe ser positivo.")
            continue
        break
    except ValueError:
        print("Error: Ingrese un valor numérico válido.")

# Cálculos de Conversión
monto_usd = monto_clp * TASA_CLP_A_USD
monto_bs = monto_usd * TASA_USD_A_Bs

# condicionales y selector de opciones
while True:
    print("\n¿A qué moneda desea convertir?")
    print("1. Dólares (USD)")
    print("2. Bolívares (Bs)")
    
    opcion_destino = input("Ingrese 1 o 2: ")
    
    # Alternativas
    if opcion_destino == '1':
        valor_final = monto_usd
        moneda = "USD"
        break
    elif opcion_destino == '2':
        valor_final = monto_bs
        moneda = "Bs"
        break
    else:
        print("Opción no válida. Intente de nuevo.")

# Print de Resultados
print("\n" + "="*40)
print("RESULTADOS DE LA CONVERSIÓN FINAL")
print(f"Monto Base (CLP): ${monto_clp:,.2f}")
print("-" * 40)
print(f"El monto convertido es: {valor_final:.2f} {moneda}")
print("Transacción exitosa!")
print("="*40)