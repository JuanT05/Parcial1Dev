def contar_perdidas(notas):
    """
    Recibe una lista de notas (entre 0 y 5) y retorna
    la cantidad de notas menores a 3.
    """
    contador = 0

    for nota in notas:
        if nota < 3:
            contador += 1

    return contador