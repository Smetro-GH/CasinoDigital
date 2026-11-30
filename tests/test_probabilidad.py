import random

from core.probabilidad import (
    esperanza,
    frecuencia_relativa,
    prob_clasica,
    simular,
    validar_entero_positivo,
)


def test_prob_clasica_basica():
    assert abs(prob_clasica(1, 4) - 0.25) < 1e-9


def test_esperanza_dado_justo():
    distribucion = [(cara, 1 / 6) for cara in range(1, 7)]
    assert abs(esperanza(distribucion) - 3.5) < 1e-9


def test_esperanza_apuesta_justa_es_cero():
    assert abs(esperanza([(10, 0.5), (-10, 0.5)])) < 1e-9


def test_simular_devuelve_n_resultados():
    assert simular(lambda: "x", 50) == ["x"] * 50


def test_simular_con_azar_reproducible():
    random.seed(123)
    primera = simular(lambda: random.randint(1, 6), 20)
    random.seed(123)
    segunda = simular(lambda: random.randint(1, 6), 20)
    assert primera == segunda


def test_frecuencia_relativa_conocida():
    frecuencias = frecuencia_relativa(["A", "B", "A", "A"])
    assert abs(frecuencias["A"] - 0.75) < 1e-9
    assert abs(frecuencias["B"] - 0.25) < 1e-9


def test_frecuencia_relativa_suma_uno():
    random.seed(7)
    resultados = [random.randint(1, 6) for _ in range(1000)]
    assert abs(sum(frecuencia_relativa(resultados).values()) - 1) < 1e-9


