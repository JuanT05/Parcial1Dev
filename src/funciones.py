def promedio_notas(notas):     
    if not notas:
        return 0

    for nota in notas:
        if nota < 0 or nota > 5:
            raise ValueError("Las notas deben estar entre 0 y 5")

    promedio = sum(notas) / len(notas)
        
    return round(promedio, 2)
