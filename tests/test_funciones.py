from src.funciones import contar_perdidas


def test_sin_perdidas():
    notas = [3.0, 4.0, 5.0]
    assert contar_perdidas(notas) == 0


def test_con_perdidas():
    notas = [2.5, 4.0, 1.0, 3.5]
    assert contar_perdidas(notas) == 2


def test_arreglo_vacio():
    notas = []
    assert contar_perdidas(notas) == 0