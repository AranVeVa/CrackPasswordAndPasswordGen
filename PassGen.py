import secrets
import string

def generar_contrasena_segura(longitud=16):
    # Definición del conjunto de caracteres (Las 94 Posibilidades que definimos como el todo en mi proyecto)
    caracteres = string.ascii_letters + string.digits + string.punctuation
    
    # Agregamos al menos 1 de cada tipo
    contrasena = [
        secrets.choice(string.ascii_lowercase),
        secrets.choice(string.ascii_uppercase),
        secrets.choice(string.digits),
        secrets.choice(string.punctuation)
    ]
    
    # Rellena el resto de la longitud con caracteres aleatorios. Tenemos 4 porque ya los agregamos con anterioridad
    if longitud > 4:
        contrasena += [secrets.choice(caracteres) for _ in range(longitud - 4)]
        
    # Mezclamos la lista para evitar patrones predecibles
    secrets.SystemRandom().shuffle(contrasena)

    return "".join(contrasena)

# Editar la longitud requerida aquí
LONGITUD_REQUERIDA = 18
contrasena_fuerte = generar_contrasena_segura(LONGITUD_REQUERIDA)

print("--- PassGen: Generador de Contraseñas Seguras ---")
print(f"Longitud Requerida: {LONGITUD_REQUERIDA}")
print(f"Contraseña Generada: {contrasena_fuerte}")
print(f"Nota: Esta contraseña tiene alta entropía (aprox. 105 bits).")