import pytest
import sys

sys.path.append("app/src/warner_express")

from algoritmo_genetico.cromosoma import *


a = gen("carne", influencia=0.7, ID=0)
b = gen("marisco", influencia=0.9, ID=1)
c = gen("planta", influencia=0.5, ID=2)
d = gen("petroleo", influencia=0.5, ID=3)

tabla = np.array([a, b, c, d])


@pytest.mark.unitarias
def test_gen_basicos():
    assert a == 0.7
    assert a > c

@pytest.mark.unitarias
def cromosoma_tabla():
    cromosoma.tabla_de_referencia = "ola ke ase"
    assert cromosoma(0, 1, 2, 3).tabla_de_referencia == "ola ke ase"
    assert cromosoma(0, 0, 0, 0).tabla_de_referencia == "ola ke ase"
    cromosoma(0, 1, 1, 0).tabla_de_referencia = tabla
    assert cromosoma.tabla_de_referencia == tabla

@pytest.mark.unitarias
def test_cromosoma_suma_gen():
    assert cromosoma(0, 1) + (0, 0, 1) == cromosoma(0, 1, 0, 0, 1)
    assert cromosoma(0, 1) + a == cromosoma(0, 1, 0)

@pytest.mark.unitarias
def test_cromosoma_resta_gen():
    assert cromosoma(0, 0, 1) - (0, 0) == cromosoma(1)
    assert cromosoma(0, 0, 1) - a - b == cromosoma(0)



"""@pytest.mark.unitarias
def test_cruce_cromosoma():
    assert cromosoma(a, d) * cromosoma(b, c) == cromosoma(b, d)"""
