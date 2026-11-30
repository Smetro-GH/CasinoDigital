import random

from core.dados import (
    SUMAS,
    distribucion_suma,
    esperanza_apuesta,
    esperanza_suma,
    lanzar_dos,
    pago,
    prob_suma,
)


def test_lanzar_dos_en_rango():
    random.seed(2)
    for _ in range(500):
        dado1, dado2 = lanzar_dos()
        assert 1 <= dado1 <= 6 and 1 <= dado2 <= 6


def test_distribucion_suma_suma_uno():
    distribucion = distribucion_suma()
    assert list(distribucion.keys()) == SUMAS
    assert abs(sum(distribucion.values()) - 1) < 1e-9


def test_prob_suma_valores_conocidos():
    assert abs(prob_suma(7) - 6 / 36) < 1e-9
    assert abs(prob_suma(2) - 1 / 36) < 1e-9
    assert abs(prob_suma(12) - 1 / 36) < 1e-9
    assert prob_suma(1) == 0
    assert prob_suma(13) == 0


def test_distribucion_simetrica():
    for s in range(2, 7):
        assert abs(prob_suma(s) - prob_suma(14 - s)) < 1e-9


def test_esperanza_suma_es_siete():
    assert abs(esperanza_suma() - 7) < 1e-9


def test_pago_justo():
    assert abs(pago(7, 10) - 50) < 1e-9
    assert abs(pago(2, 10) - 350) < 1e-9


def test_esperanza_apuesta_es_cero():
    for s in SUMAS:
        assert abs(esperanza_apuesta(s, 100)) < 1e-9
