import pytest
import sys

sys.path.append("app/src/warner_express")

from nucleo.estructura_de_datos import *

@pytest.mark.unitarias
def test_crear_vector():
    assert vector(1, 1.0) == "vector(x=1.0, y=1.0)"
    assert vector(1.0, 2) == vector(1, 2.0)

@pytest.mark.unitarias
def test_sumar_vector():
    assert vector(1, 1) + vector(2, 2) == vector(3, 3)
    assert vector(2.5, 2.5) + vector(1.5, 1.5) == vector(4, 4)

@pytest.mark.unitarias
def test_restar_vector():
    assert vector(1, 1) - vector(2, 2) == vector(-1, -1)
    assert vector(2.5, 2.5) - vector(1.5, 1.5) == vector(1, 1)

@pytest.mark.unitarias
def test_multiplicar_vector():
    assert vector(2, 2) * 2 == vector(4, 4)
    assert vector(1, 5) * -1 == vector(-1, -5)

@pytest.mark.unitarias
def test_modulo_vector():
    assert abs(vector(10, 0)) == 10.0
    assert abs(vector(0, -10)) == 10.0


pin = punto(vector(1, -10), "atraccion", 15)
pin2 = punto(vector(5, 1), "restaurante", 50)
pin3 = punto(vector(10, 10), "atraccion", 30)

@pytest.mark.unitarias
def test_crear_punto():
    pin = punto(vector(1, 1), "atraccion", 15)
    assert pin == "punto(coordenadas=vector(x=1.0, y=1.0), estructura=atraccion, duracion=15 minutos)"
    assert pin.coordenadas == vector(1, 1)
    assert pin.estructura == "atraccion"
    assert pin.duracion == 15


@pytest.mark.unitarias
def test_crear_ruta():
    assert ruta(pin, pin2) == f"ruta({pin.coordenadas}, {pin2.coordenadas})"


@pytest.mark.unitarias
def test_sumar_ruta_punto():
    assert ruta(pin) + pin2 + pin3 == ruta(pin, pin2, pin3)

@pytest.mark.unitarias
def test_restar_ruta_punto():
    assert ruta(pin, pin2, pin3) - pin2 - pin == ruta(pin3)

@pytest.mark.unitarias
def test_longitud_ruta():
    assert len(ruta(pin, pin2, pin3)) == 3

@pytest.mark.unitarias
def test_sumar_ruta_ruta():
    assert ruta(pin, pin2) + ruta(pin3) == ruta(pin, pin2, pin3)
    assert ruta(pin, pin2) + ruta(pin3, pin2, pin, pin) == ruta(pin, pin2, pin3, pin2, pin, pin)

@pytest.mark.unitarias
def test_restar_ruta_ruta():
    assert ruta(pin, pin2, pin3, pin2, pin, pin) - ruta(pin, pin3, pin) == ruta(pin2, pin2, pin)

@pytest.mark.unitarias
def test_eliminar_rango():
    assert ruta(pin, pin2, pin3, pin2, pin, pin) - (1, 3) == ruta(pin, pin, pin)

@pytest.mark.unitarias
def test_camino_corto_grafo():

    a = punto_grafo(vector(0, 0))
    b = punto_grafo(vector(2, 2))
    c = punto_grafo(vector(2, -2))
    d = punto_grafo(vector(4, 3))
    e = punto_grafo(vector(4, 0))
    f = punto_grafo(vector(6, 2))
    g = punto_grafo(vector(8, 0))

    # Lista de puntos del mapa
    mapa = [a, b, c, d, e, f, g]

    # Crear conexiones bidireccionales
    conexiones = [
        (a, b),
        (a, c),
        (b, d),
        (b, e),
        (c, e),
        (d, f),
        (d, e),
        (e, f),
        (f, g)
    ]

    for origen, destino in conexiones:
        origen + destino

    ruta = punto_grafo.camino_corto(a, g, mapa)

    assert ruta == [a, b, d, f, g]
