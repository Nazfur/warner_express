import pytest
import sys

sys.path.append("app/src/warner_express")

from algoritmo_genetico.cromosoma import *


a = gen("carne", influencia=0.7, ID=0)
b = gen("marisco", influencia=0.9, ID=1)
c = gen("planta", influencia=0.5, ID=2)
d = gen("petroleo", influencia=0.5, ID=3)

tabla = np.array([a, b, c, d])
cromosoma.tabla_de_referencia = tabla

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


@pytest.mark.unitarias
@pytest.mark.parametrize(
    "macho, hembra, esperado",
    [
        # Cromosomas iguales
        ((1, 1, 0), (1, 1, 0), (1, 1, 0)),

        # El macho gana todos los genes
        ((1, 1, 1), (2, 2, 2), (1, 1, 1)),

        # La hembra gana todos los genes
        ((2, 2, 2), (1, 1, 1), (1, 1, 1)),

        # Genes alternos
        ((1, 2, 1, 2), (2, 1, 2, 1), (1, 1, 1, 1)),

        # Longitud impar
        ((1, 2, 1), (2, 1, 2), (1, 1, 1)),

        # Longitud par
        ((1, 2, 1, 2), (2, 1, 2, 1), (1, 1, 1, 1)),

        # Macho más largo
        ((1, 1, 0, 0), (2, 3), (1, 1, 0, 0)),

        # Hembra más larga
        ((2, 3), (1, 1, 0, 0), (1, 1, 0, 0)),

        # Cromosomas de longitud 1
        ((1,), (2,), (1,)),

        # Cromosoma vacío
        ((1, 2), (), (1, 2)),

        # Ambos vacíos
        ((), (), ()),

        # Empate: gana el macho
        ((2, 3), (3, 2), (2, 3)),
    ],
)
def test_cruce_cromosoma(macho, hembra, esperado):
    resultado = cromosoma(*macho) * cromosoma(*hembra)

    assert resultado == cromosoma(*esperado)

@pytest.mark.unitarias
def test_ID_devuelve_bitarray():
    c = cromosoma(1, 2, 3, longitud=3)

    assert isinstance(c.ID, bitarray)

@pytest.mark.unitarias
def test_ID_tiene_longitud_correcta():
    c = cromosoma(1, 2, 3, longitud=3)

    esperado = len(c) + 1 + c.longitud * c.longitud_de_tabla

    assert len(c.ID) == esperado

@pytest.mark.unitarias
def test_ID_reconstruye_cromosoma():

    original = cromosoma(1, 2, longitud=4)

    reconstruido = cromosoma.desde_ID(original.ID)

    assert reconstruido == original
    assert reconstruido.longitud == original.longitud
    assert reconstruido.ID == original.ID

























