# Programa: Calculo de horas trabajadas y clasificacion laboral

# Matriz con los datos de los cuatro recursos
recursos = [
    ["Ana", 8, 8, 8, 8, 8],
    ["Carlos", 9, 9, 8, 9, 8],
    ["Maria", 7, 8, 8, 8, 7],
    ["Pedro", 10, 9, 9, 9, 8]
]

# Funcion para calcular las horas y clasificar la jornada
def calcular_jornada(recurso):
    total_horas = sum(recurso[1:])

    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estandar"

    return total_horas, clasificacion


# Mostrar el informe de resultados
print("==========================================")
print("   INFORME DE HORAS TRABAJADAS")
print("==========================================")

for recurso in recursos:
    total, jornada = calcular_jornada(recurso)

    print("Recurso:", recurso[0])
    print("Total de horas:", total)
    print("Clasificacion:", jornada)
    print("------------------------------------------")