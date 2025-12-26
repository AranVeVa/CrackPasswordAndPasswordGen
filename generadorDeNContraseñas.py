import secrets
import string

def generar_contrasena_segura(longitud=16):
    # Definición del conjunto de caracteres
    caracteres = string.ascii_letters + string.digits + string.punctuation
    
    contrasena = [
        secrets.choice(string.ascii_lowercase),
        secrets.choice(string.ascii_uppercase),
        secrets.choice(string.digits),
        secrets.choice(string.punctuation)
    ]
    
    if longitud > 4:
        contrasena += [secrets.choice(caracteres) for _ in range(longitud - 4)]
        
    secrets.SystemRandom().shuffle(contrasena)
    return "".join(contrasena)

# --- Configuración ---
CANTIDAD = 5000
LONGITUD_REQUERIDA = 18

print(f"Generando {CANTIDAD} contraseñas... Por favor espera un momento.")

lista_contrasenas = []
for _ in range(CANTIDAD):
    lista_contrasenas.append(generar_contrasena_segura(LONGITUD_REQUERIDA))

# --- Generar una contraseña "Víctima" para probar ---
pass_victima = secrets.choice(lista_contrasenas)

# --- IMPRESIÓN SEGURA (USANDO repr) ---
print("\n" + "="*30)
print("COPIA DESDE LA SIGUIENTE LÍNEA:")
print("="*30)

print("COMMON_PASSWORDS = [")

for pw in lista_contrasenas:
    print(f"    {repr(pw)},")

print("]")

print("="*30)
print("COPIA HASTA LA LÍNEA DE ARRIBA")
print("="*30)

print(f"\n--- DATO PARA TU PRUEBA ---")
print(f"Usa esta contraseña (copia sin comillas) cuando te la pida CrackSim:")
print(pass_victima)
print(f"Esta contraseña está garantizada dentro del diccionario que acabas de generar.")