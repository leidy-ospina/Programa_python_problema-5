# Nombre del estudiante: Leidy Tatiana Ospina Muñoz
# Grupo: 163
# Programa: Fundamentos de programación
# Código Fuente: Problema 5
# Cálculo y clasificación de horas semanales versión 1 datos imaginarios/prestablecidos en la matriz


# Matriz con datos imaginarios [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
equipo = [
    ["Ana", 8, 7, 8, 7, 6],
    ["Luis", 9, 9, 8, 9, 8],
    ["Marta", 6, 7, 6, 7, 6],
    ["Pedro", 10, 9, 10, 9, 8]
]

# Función para calcular total y clasificación
def calcular_jornada(recurso):
    nombre = recurso[0]
    horas = recurso[1:]  # horas de lunes a viernes
    total = sum(horas)
    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar"
    return nombre, horas, total, clasificacion

# Mostrar matriz original
print("Matriz de horas trabajadas:")
for r in equipo:
    print(r)

print("\nTabla de resultados:")
print("Nombre | Lunes | Martes | Miércoles | Jueves | Viernes | Total | Clasificación")
print("-"*80)

# Procesar cada recurso
for r in equipo:
    nombre, horas, total, clasificacion = calcular_jornada(r)
    print(f"{nombre:6} | {horas[0]:5} | {horas[1]:6} | {horas[2]:9} | {horas[3]:6} | {horas[4]:7} | {total:5} | {clasificacion}")

    