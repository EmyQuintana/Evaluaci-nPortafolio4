
# Uso de tipos de datos básicos: str, int, float y bool en un formulario de registro que se alimenta desde la consola 

print("--- Formulario de Registro de Perfil Experiencia en Python ---")

# 1. CADENA (str)
nombre_completo = input("\n1. Ingrese su Nombre Completo (str): ")

# 2. ENTERO (int) con manejo de error (sentencias básicas)
while True:
    edad_str = input("2. Ingrese su Edad (int): ")
    try:
        edad = int(edad_str) # Conversión a ENTERO
        break
    except ValueError:
        print("Error: Entrada inválida. Debe ser un número entero.")

# 3. FLOTANTE (float)
while True:
    experiencia_str = input("3. Años de experiencia en Python (float): ")
    try:
        experiencia = float(experiencia_str) # Conversión a FLOTANTE
        break
    except ValueError:
        print("Error: Ingrese un valor numérico (puede usar decimales).")

# 4. BOOLEANO (bool)
certificacion_str = input("4. ¿Tiene certificación oficial de AWS o Azure? (Sí/No): ").lower()
tiene_certificacion = (certificacion_str == "si" or certificacion_str == "sí") 

# Resumen de datos 
print("\n" + "="*40)
print("PERFIL REGISTRADO:")
print(f"Nombre: {nombre_completo} (Tipo: {type(nombre_completo)})")
print(f"Edad: {edad} años (Tipo: {type(edad)})")
print(f"Experiencia: {experiencia} años (Tipo: {type(experiencia)})")
print(f"Certificación: {tiene_certificacion} (Tipo: {type(tiene_certificacion)})")
print(f"Mensaje: {nombre_completo}, su experiencia es {experiencia} años y su estado de certificación es: {tiene_certificacion}.")
print("="*40)