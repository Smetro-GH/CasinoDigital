import random

from core.volados import (
    AGUILA,
    SOL,
    frecuencia_tras_racha,
    generar_serie,
    lanzar,
    prob_racha,
    racha_maxima,
)


def test_lanzar_extremos():
    assert lanzar(1) == AGUILA
    assert lanzar(0) == SOL


def test_generar_serie_longitud_y_valores():
    random.seed(3)
    serie = generar_serie(100)
    assert len(serie) == 100
    assert set(serie) <= {AGUILA, SOL}


def test_moneda_justa_se_acerca_a_la_mitad():
    random.seed(10)
    serie = generar_serie(20000)
    assert abs(serie.count(AGUILA) / 20000 - 0.5) < 0.02


def test_racha_maxima_serie_conocida():
    serie = [AGUILA, SOL, SOL, SOL, AGUILA, AGUILA]
    assert racha_maxima(serie) == 3


def test_racha_maxima_casos_simples():
    assert racha_maxima([]) == 0
    assert racha_maxima([SOL]) == 1
    assert racha_maxima([SOL] * 7) == 7


def test_prob_racha_extremos():
    assert prob_racha(1, 5, simulaciones=100) == 1
    assert prob_racha(6, 5, simulaciones=100) == 0


def test_prob_racha_valor_conocido():
    # Probabilidad exacta de una racha de al menos 2 en 3 lanzamientos: 6/8.
    random.seed(4)
    assert abs(prob_racha(2, 3, simulaciones=20000) - 0.75) < 0.02


def test_frecuencia_tras_racha_serie_conocida():
    serie = [SOL, SOL, SOL, AGUILA, SOL, SOL, AGUILA]
    # Tras 2 Soles seguidos: posiciones 2 (Sol), 3 (Águila), 6 (Águila) -> 1 de 3.
    assert abs(frecuencia_tras_racha(serie, 2) - 1 / 3) < 1e-9


def test_frecuencia_tras_racha_sin_rachas():
    assert frecuencia_tras_racha([SOL, AGUILA, SOL], 2) is None


def test_falacia_del_jugador():
    random.seed(8)
    serie = generar_serie(200000)
    assert abs(frecuencia_tras_racha(serie, 4) - 0.5) < 0.02
