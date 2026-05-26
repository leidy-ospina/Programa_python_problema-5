# Nombre del estudiante: Leidy Tatiana Ospina Muñoz
# Grupo: 163
# Programa: Fundamentos de programación
# Código Fuente: Problema 5
# Cálculo y clasificación de horas semanales versión Ingreso de datos de manera manual


# Función para calcular total y clasificación
def calcular_jornada(nombre, horas):
    total = sum(horas)
    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar"
    return nombre, horas, total, clasificacion

# Definir lista para almacenar datos
equipo = []

# Ingreso manual de datos
print("Ingrese los datos de 4 recursos (nombre y horas de lunes a viernes):\n")

for i in range(4):
    nombre = input(f"Nombre del recurso {i+1}: ")
    horas = []
    dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]
    for d in dias:
        h = int(input(f"Ingrese horas trabajadas el {d}: "))
        horas.append(h)
    equipo.append([nombre] + horas)

# Mostrar matriz original
print("\nMatriz de horas trabajadas:")
for r in equipo:
    print(r)

# Mostrar tabla organizada
print("\nTabla de resultados:")
print("Nombre | Lunes | Martes | Miércoles | Jueves | Viernes | Total | Clasificación")
print("-"*85)

for r in equipo:
    nombre, horas, total, clasificacion = calcular_jornada(r[0], r[1:])
    print(f"{nombre:6} | {horas[0]:5} | {horas[1]:6} | {horas[2]:9} | {horas[3]:6} | {horas[4]:7} | {total:5} | {clasificacion}")
    