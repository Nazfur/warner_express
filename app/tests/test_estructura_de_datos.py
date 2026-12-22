import pytest
import sys

sys.path.append("app/src/warner_express")

from nucleo.estructura_de_datos import vector, punto, ruta

@pytest.mark.unitarias
def test_creacion():
    assert vector(1, 1) == "x:1 y:1"
    assert punto(vector(1, 1), "atracción", 15) == "coordenadas: (1, 1), tipo: atracción, tiempo de estancia: 15 minutos"
    assert ruta(punto(vector(1, 1), 15), punto(vector(5, 1), 15)) == "Ruta: coordenadas: (1, 1), coordenadas: (5, 1)"


