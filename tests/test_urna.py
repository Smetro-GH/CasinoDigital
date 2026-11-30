import random

from core.probabilidad import frecuencia_relativa, simular
from core.urna import (
    TIPOS,
    crear_urna_aleatoria,
    crear_urna_manual,
    esperanza_apuesta,
    extraer_bola,
    pago,
    probabilidad_tipo,
    total_bolas,
)


def test_crear_urna_manual():
    urna = crear_urna_manual([1, 2, 3, 4, 5])
    assert urna == {"A": 1, "B": 2, "C": 3, "D": 4, "E": 5}
    assert total_bolas(urna) == 15


def test_crear_urna_aleatoria_en_rango():
    random.seed(1)
    urna = crear_urna_aleatoria(minimo=3, maximo=8)
    assert list(urna.keys()) == TIPOS
    assert all(3 <= cantidad <= 8 for cantidad in urna.values())


def test_crear_urna_aleatoria_reproducible():
    random.seed(42)
    primera = crear_urna_aleatoria()
    random.seed(42)
    segunda = crear_urna_aleatoria()
    assert primera == segunda


def test_cinco_bolas_iguales_dan_un_quinto():
    urna = crear_urna_manual([1, 1, 1, 1, 1])
    for tipo in TIPOS:
        assert abs(probabilidad_tipo(urna, tipo) - 0.2) < 1e-9


def test_probabilidades_suman_uno():
    urna = crear_urna_manual([3, 7, 1, 9, 5])
    assert abs(sum(probabilidad_tipo(urna, tipo) for tipo in TIPOS) - 1) < 1e-9


def test_un_solo_tipo_siempre_sale():
    urna = crear_urna_manual([0, 0, 4, 0, 0])
    random.seed(0)
    assert all(extraer_bola(urna) == "C" for _ in range(200))


def test_frecuencia_se_acerca_a_la_teorica():
    urna = crear_urna_manual([1, 3, 0, 0, 0])
    random.seed(5)
    resultados = simular(lambda: extraer_bola(urna), 20000)
    frecuencias = frecuencia_relativa(resultados)
    assert abs(frecuencias["A"] - 0.25) < 0.02
    assert abs(frecuencias["B"] - 0.75) < 0.02


def test_pago_cinco_bolas_iguales():
    urna = crear_urna_manual([1, 1, 1, 1, 1])
    assert abs(pago(urna, "A", 10) - 40) < 1e-9


def test_pago_tipo_mayoritario():
    urna = crear_urna_manual([1, 3, 0, 0, 0])
    assert abs(pago(urna, "B", 30) - 10) < 1e-9


def test_esperanza_es_cero_con_pago_justo():
    urna = crear_urna_manual([3, 7, 1, 9, 5])
    for tipo in TIPOS:
        assert abs(esperanza_apuesta(urna, tipo, 100)) < 1e-9
