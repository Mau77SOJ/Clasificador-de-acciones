# 🎯 Clasificador de Acciones de Usuarios

Sistema simple de clasificación basado en **reglas SI-ENTONCES** para analizar el comportamiento de usuarios en una aplicación.

## 📋 Descripción

Este proyecto implementa un clasificador basado en reglas que analiza acciones de usuarios considerando:
- Tipo de acción realizada
- Duración de la sesión
- Resultado obtenido

A partir de estos datos, aplica 5 conjuntos de reglas para clasificar el comportamiento y obtener insights útiles.

## 🚀 Instalación

No requiere instalación de dependencias. Solo necesitas Python 3.6+

```bash
# Clona el repositorio
git clone https://github.com/tu-usuario/clasificador-acciones.git
cd clasificador-acciones

# Ejecuta el script
python clasificador.py
```

## 💡 Uso

El script analiza automáticamente los datos de ejemplo incluidos:

```python
python clasificador.py
```

### Datos de Entrada

| Usuario | Acción | Duración (seg) | Resultado |
|---------|--------|----------------|-----------|
| user01 | Combate | 120 | Victoria |
| user02 | Exploración | 300 | Descubrimiento |
| user03 | Interacción social | 180 | Mensaje enviado |
| user04 | Combate | 90 | Derrota |
| user05 | Exploración | 240 | Sin hallazgos |

## 🔍 Reglas Implementadas

### Regla 1: Tipo de Acción
- **SI** acción = 'Combate' **ENTONCES** → Alto Riesgo
- **SI** acción = 'Exploración' **ENTONCES** → Descubrimiento
- **SI** acción = 'Interacción social' **ENTONCES** → Social

### Regla 2: Duración
- **SI** duración < 120s **ENTONCES** → Sesión Corta
- **SI** 120s ≤ duración < 240s **ENTONCES** → Sesión Media
- **SI** duración ≥ 240s **ENTONCES** → Sesión Larga

### Regla 3: Resultado
- **SI** resultado ∈ ['Victoria', 'Descubrimiento'] **ENTONCES** → Exitoso ✓
- **SI** resultado = 'Derrota' **ENTONCES** → Fallido ✗
- **SINO** → Neutral •

### Regla 4: Eficiencia
- **SI** (Combate Y duración < 100s Y Victoria) **ENTONCES** → Alta Eficiencia
- **SI** (Exploración Y duración < 200s Y Descubrimiento) **ENTONCES** → Alta Eficiencia
- **SI** (mucho tiempo Y poco resultado) **ENTONCES** → Baja Eficiencia
- **SINO** → Eficiencia Normal

### Regla 5: Nivel de Compromiso
- **SI** duración > 200s **ENTONCES** → Usuario Comprometido
- **SI** duración < 100s **ENTONCES** → Usuario Casual
- **SINO** → Usuario Moderado

## 📊 Ejemplo de Salida

```
============================================================
ANÁLISIS: user01
============================================================
Acción: Combate | Duración: 120s | Resultado: Victoria

--- CLASIFICACIONES ---

REGLA 1 - Tipo de Acción:
  → Acción de ALTO RIESGO (involucra combate)

REGLA 2 - Duración de la sesión:
  → SESIÓN MEDIA (entre 2 y 4 minutos)

REGLA 3 - Resultado obtenido:
  → EXITOSO ✓ (objetivo cumplido)

REGLA 4 - Eficiencia (tiempo vs resultado):
  → EFICIENCIA NORMAL

REGLA 5 - Nivel de compromiso del usuario:
  → Usuario MODERADO (engagement equilibrado)
```

## 🛠️ Personalización

Para analizar tus propios datos, modifica la lista `usuarios` en el script:

```python
usuarios = [
    {'usuario': 'user01', 'accion': 'Combate', 'duracion': 120, 'resultado': 'Victoria'},
    # Agrega más usuarios aquí...
]
```

## ✅ Ventajas del Enfoque

- ✓ **Interpretable**: Cada clasificación es explicable
- ✓ **Sin entrenamiento**: No requiere datos previos
- ✓ **Transparente**: Lógica clara y auditable
- ✓ **Rápido**: Ejecución instantánea

## ⚠️ Limitaciones

- ✗ No se adapta automáticamente a nuevos patrones
- ✗ Requiere actualización manual de reglas
- ✗ No captura relaciones complejas entre variables
