from src/.funciones import promedio_notas

def test_promedio():
    notas = [3, 4, 5]
    assert promedio_notas(notas) == 4

def test_promedio_vacio():
    notas = []
    assert promedio_notas(notas) == 0

def test_promedio_otro():
    notas = [2, 3, 4]
    assert promedio_notas(notas) == 3