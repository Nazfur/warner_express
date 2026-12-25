import pytest
import numpy as np
import sys

sys.path.append("app/src/warner_express")

from algoritmo_genetico.estructura_de_datos_geneticos import *

@pytest.mark.unitarias
def test_gen_basicos():
    assert gen("dato") == 0
    assert not (gen("dato", influencia = 0) > gen("dato2", influencia = 1))

@pytest.mark.unitarias
def test_cromosoma_basicos():
    assert cromosoma(gen("pata"), gen("brazo"), gen("polla")).identificador == 0
    assert cromosoma(gen("pata"), gen("brazo"), gen("polla")).identificador == 1

@pytest.mark.unitarias
def test_cromosoma_suma_gen():
    assert (cromosoma(gen("pata"), gen("polla")) + gen("brazo")).cadena_de_genes == cromosoma(gen("pata"), gen("brazo"), gen("polla")).cadena_de_genes

@pytest.mark.unitarias
def test_cromosoma_resta_gen():
    assert (cromosoma(gen("pata"), gen("pito"), gen("pata")) - gen("pata")).cadena_de_genes == cromosoma(gen("pito"), gen("pata")).cadena_de_genes

a = gen("carne", influencia=0.7)
b = gen("marisco", influencia=0.9)
c = gen("planta", influencia=0.5)
d = gen("petroleo", influencia=0.5)

@pytest.mark.unitarias
def test_cruce_cromosoma():
    assert cromosoma(a, d) * cromosoma(b, c) == cromosoma(b, d)
