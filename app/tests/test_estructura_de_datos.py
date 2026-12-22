import pytest
import sys

sys.path.append("app/src/warner_express")

from nucleo.estructura_de_datos import vector, punto, ruta

@pytest.mark.unitarias
def test_crear_vector():
    assert vector(1, 1.0) == "vector(x=1.0, y=1.0)"
    assert vector(1.0, 2) == vector(1, 2.0)

def test_sumar_vector():
    assert vector(1, 1) + vector(2, 2) == vector(3, 3)
    assert vector(2.5, 2.5) + vector(1.5, 1.5) == vector(4, 4)

def test_restar_vector():
    assert vector(1, 1) - vector(2, 2) == vector(-1, -1)
    assert vector(2.5, 2.5) - vector(1.5, 1.5) == vector(1, 1)

def test_multiplicar_vector():
    assert vector(2, 2) * 2 == vector(4, 4)
    assert vector(1, 5) * -1 == vector(-1, -5)

def test_modulo_vector():
    assert abs(vector(10, 0)) == 10.0
    assert abs(vector(0, -10)) == 10.0

"""
@pytest.mark.unitarias
def test_crear_punto():
    assert punto(vector(1, 1), "atracción", 15) == "coordenadas: (1, 1), tipo: atracción, tiempo de estancia: 15 minutos"

@pytest.mark.unitarias
def test_crear_ruta():
    assert ruta(punto(vector(1, 1), 15), punto(vector(5, 1), 15)) == "Ruta: coordenadas: (1, 1), coordenadas: (5, 1)"
"""

