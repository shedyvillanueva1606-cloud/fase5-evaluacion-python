# Evaluación Final POA - Nivel de Compromiso de Clientes

def calcular_compromiso(duracion, clics):
    """Calcula la clasificación de compromiso según duración y clics."""
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"

# Matriz inicial: [ID del Cliente, Duración (segundos), Número de clics]
sesiones = [,  # Alto (> 180s y > 8 clics),    # Bajo (< 60s),   # Medio (caso intermedio),   # Bajo (< 3 clics),   # Alto (> 180s y > 8 clics)
    [106, 95, 4]     # Medio (caso intermedio)
]

# Generación del informe final
print("--- INFORME DE COMPROMISO DE CLIENTES ---")
for fila in sesiones:
    id_cliente = fila[0]
    duracion = fila[1]
    clics = fila[2]
    
    clasificacion = calcular_compromiso(duracion, clics)
    print(f"Cliente ID: {id_cliente} | Clasificación: {clasificacion}")
