import random

from core.ruleta import (
    APUESTAS,
    ROJOS,
    color,
    docena,
    esperanza_apuesta,
    gana,
    girar,
    pago,
    paridad,
    prob_apuesta,
)


def test_girar_en_rango():
    random.seed(1)
    resultados = {girar() for _ in range(5000)}
    assert resultados == set(range(37))


def test_dieciocho_rojos_y_dieciocho_negros():
    colores = [color(n) for n in range(37)]
    assert colores.count("Rojo") == 18
    assert colores.count("Negro") == 18
    assert colores.count("Verde") == 1
    assert len(ROJOS) == 18


def test_el_cero_no_es_rojo_negro_par_ni_impar():
    assert color(0) == "Verde"
    assert paridad(0) is None
    assert docena(0) is None
    assert not gana("Color", "Rojo", 0)
    assert not gana("Color", "Negro", 0)
    assert not gana("Par/Impar", "Par", 0)
    assert not gana("Par/Impar", "Impar", 0)


def test_docenas():
    assert docena(1) == 1 and docena(12) == 1
    assert docena(13) == 2 and docena(24) == 2
    assert docena(25) == 3 and docena(36) == 3


def test_gana_casos():
    assert gana("Número", 17, 17)
    assert not gana("Número", 17, 18)
    assert gana("Color", "Rojo", 1)
    assert gana("Color", "Negro", 2)
    assert gana("Par/Impar", "Par", 36)
    assert gana("Par/Impar", "Impar", 35)
    assert gana("Docena", 2, 20)


def test_casillas_ganadoras_coinciden_con_las_reglas():
    elecciones = {"Número": 17, "Color": "Rojo", "Par/Impar": "Par", "Docena": 3}
    for tipo, eleccion in elecciones.items():
        ganadoras = sum(gana(tipo, eleccion, n) for n in range(37))
        assert ganadoras == APUESTAS[tipo][0]


def test_prob_apuesta():
    assert abs(prob_apuesta("Número") - 1 / 37) < 1e-9
    assert abs(prob_apuesta("Color") - 18 / 37) < 1e-9
    assert abs(prob_apuesta("Par/Impar") - 18 / 37) < 1e-9
    assert abs(prob_apuesta("Docena") - 12 / 37) < 1e-9


def test_pagos():
    assert pago("Número", 10) == 350
    assert pago("Color", 10) == 10
    assert pago("Par/Impar", 10) == 10
    assert pago("Docena", 10) == 20


def test_esperanza_es_menos_2_70_por_ciento():
    # La prueba más importante: la ventaja de la casa es 1/37 = 2.70 %.
    for tipo in APUESTAS:
        assert abs(esperanza_apuesta(tipo, 100) - (-100 / 37)) < 1e-9
        assert round(esperanza_apuesta(tipo, 100), 2) == -2.70
