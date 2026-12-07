#Problema 5, Fase 5, Fundamentos en Programación

Limite_Horas = 40

matriz = [
    ["Sebastian", 8, 8, 8, 8, 8],
    ["Fernando", 7, 8, 8, 7, 8],
    ["Mariana",  3, 9, 5, 4, 6],
    ["Ana Paula", 3, 12, 6, 8, 7],
]

def analizar_horas(matriz):
    for fila in matriz:
        nombre = fila[0]            
        total = sum(fila[1: ])      
    
        if total == Limite_Horas:
            jornada = "Horario estándas"
        elif total > Limite_Horas:
            jornada = "Sobretiempo"
        else:
            jornada = "Faltan horas laborales"
      
        print(f"{nombre}: {total} horas -> {jornada}")


analizar_horas(matriz)

print("\n¡Gracias por su atención!")