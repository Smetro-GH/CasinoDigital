
import random

from core.probabilidad import esperanza, prob_clasica

TIPOS = ["A", "B", "C", "D", "E"]


def crear_urna_manual(cantidades):
    """Crea la urna con una lista de cinco cantidades, en orden A, B, C, D, E."""
    return dict(zip(TIPOS, cantidades))


def crear_urna_aleatoria(minimo=1, maximo=100):
    """Crea una urna con una cantidad al azar entre minimo y maximo para cada tipo."""
    return {tipo: random.randint(minimo, maximo) for tipo in TIPOS}


def total_bolas(urna):
    """Número total de bolas en la urna."""
    return sum(urna.values())


def probabilidad_tipo(urna, tipo):
    """Probabilidad de sacar una bola del tipo indicado."""
    return prob_clasica(urna[tipo], total_bolas(urna))


def pago(urna, tipo, monto):
    """Ganancia si se acierta el tipo: pago justo de monto * (1/p - 1)."""
    return monto * (1 / probabilidad_tipo(urna, tipo) - 1)


def esperanza_apuesta(urna, tipo, monto):
    """Valor esperado de apostar al tipo indicado (con pago justo da 0)."""
    p = probabilidad_tipo(urna, tipo)
    return esperanza([(pago(urna, tipo, monto), p), (-monto, 1 - p)])


def extraer_bola(urna):
    """Saca una bola al azar; cada tipo pesa según su cantidad de bolas."""
    tipos = list(urna.keys())
    pesos = list(urna.values())
    return random.choices(tipos, weights=pesos)[0]
