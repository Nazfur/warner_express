import pytest
import numpy as np
import sys

sys.path.append("app/src/warner_express")

from algoritmo_genetico.estructura_de_datos_geneticos import *

@pytest.mark.unitarias
def test_gen_basicos():
    assert gen("dato") == 0
    assert not (gen("dato", influencia = 0) > gen("dato2", influencia = 1))

