# Datos de usuarios
usuarios = [
    {'usuario': 'user01', 'accion': 'Combate', 'duracion': 120, 'resultado': 'Victoria'},
    {'usuario': 'user02', 'accion': 'Exploración', 'duracion': 300, 'resultado': 'Descubrimiento'},
    {'usuario': 'user03', 'accion': 'Interacción social', 'duracion': 180, 'resultado': 'Mensaje enviado'},
    {'usuario': 'user04', 'accion': 'Combate', 'duracion': 90, 'resultado': 'Derrota'},
    {'usuario': 'user05', 'accion': 'Exploración', 'duracion': 240, 'resultado': 'Sin hallazgos'}
]

def clasificar_accion(usuario, accion, duracion, resultado):
    """
    Aplica reglas SI-ENTONCES para clasificar las acciones
    """
    print(f"\n{'='*60}")
    print(f"ANÁLISIS: {usuario}")
    print(f"{'='*60}")
    print(f"Acción: {accion} | Duración: {duracion}s | Resultado: {resultado}")
    print(f"\n--- CLASIFICACIONES ---\n")
    
    # REGLA 1: Clasificar por tipo de acción
    print("REGLA 1 - Tipo de Acción:")
    if accion == 'Combate':
        print("  → Acción de ALTO RIESGO (involucra combate)")
    elif accion == 'Exploración':
        print("  → Acción de DESCUBRIMIENTO (búsqueda activa)")
    elif accion == 'Interacción social':
        print("  → Acción SOCIAL (comunicación)")
    
    # REGLA 2: Clasificar por duración
    print("\nREGLA 2 - Duración de la sesión:")
    if duracion < 120:
        print(f"  → SESIÓN CORTA (menos de 2 minutos)")
    elif duracion >= 120 and duracion < 240:
        print(f"  → SESIÓN MEDIA (entre 2 y 4 minutos)")
    else:
        print(f"  → SESIÓN LARGA (más de 4 minutos)")
    
    # REGLA 3: Clasificar por resultado
    print("\nREGLA 3 - Resultado obtenido:")
    if resultado in ['Victoria', 'Descubrimiento']:
        print(f"  → EXITOSO ✓ (objetivo cumplido)")
    elif resultado == 'Derrota':
        print(f"  → FALLIDO ✗ (objetivo no cumplido)")
    else:
        print(f"  → NEUTRAL • (sin logro significativo)")
    
    # REGLA 4: Clasificar eficiencia
    print("\nREGLA 4 - Eficiencia (tiempo vs resultado):")
    if accion == 'Combate' and duracion < 100 and resultado == 'Victoria':
        print("  → ALTA EFICIENCIA (victoria rápida)")
    elif accion == 'Exploración' and duracion < 200 and resultado == 'Descubrimiento':
        print("  → ALTA EFICIENCIA (descubrimiento rápido)")
    elif (accion == 'Combate' and duracion > 150) or \
         (accion == 'Exploración' and duracion > 280 and resultado == 'Sin hallazgos'):
        print("  → BAJA EFICIENCIA (mucho tiempo, pocos resultados)")
    else:
        print("  → EFICIENCIA NORMAL")
    
    # REGLA 5: Nivel de compromiso
    print("\nREGLA 5 - Nivel de compromiso del usuario:")
    if duracion > 200:
        print("  → Usuario COMPROMETIDO (alta dedicación)")
    elif duracion < 100:
        print("  → Usuario CASUAL (sesiones cortas)")
    else:
        print("  → Usuario MODERADO (engagement equilibrado)")


# Aplicar clasificación a todos los usuarios
print(" "*15 + "CLASIFICADOR DE ACCIONES")


for u in usuarios:
    clasificar_accion(u['usuario'], u['accion'], u['duracion'], u['resultado'])

print(f"\n{'='*60}")
print("RESUMEN DE REGLAS APLICADAS:")
print(f"{'='*60}")
print("""
1. Tipo de Acción
   SI accion = 'Combate' → Alto Riesgo
   SI accion = 'Exploración' → Descubrimiento
   SI accion = 'Interacción social' → Social

2. Duración
   SI duracion < 120 → Sesión Corta
   SI 120 ≤ duracion < 240 → Sesión Media
   SI duracion ≥ 240 → Sesión Larga

3. Resultado
   SI resultado en ['Victoria', 'Descubrimiento'] → Exitoso
   SI resultado = 'Derrota' → Fallido
   SINO → Neutral

4. Eficiencia
   SI (Combate Y duracion < 100 Y Victoria) → Alta Eficiencia
   SI (Exploración Y duracion < 200 Y Descubrimiento) → Alta Eficiencia
   SI (mucho tiempo Y poco resultado) → Baja Eficiencia
   SINO → Eficiencia Normal

5. Compromiso
   SI duracion > 200 → Usuario Comprometido
   SI duracion < 100 → Usuario Casual
   SINO → Usuario Moderado
""")