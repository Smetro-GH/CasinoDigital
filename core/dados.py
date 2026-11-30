
import random

from core.probabilidad import esperanza, prob_clasica

SUMAS = list(range(2, 13))


def lanzar_dos():
    return random.randint(1, 6), random.randint(1, 6)


def distribucion_suma():
    conteo = {suma: 0 for suma in SUMAS}
    for dado1 in range(1, 7):
        for dado2 in range(1, 7):
            conteo[dado1 + dado2] += 1
    return {suma: prob_clasica(veces, 36) for suma, veces in conteo.items()}


def prob_suma(s):
    """Probabilidad de que la suma de dos dados sea s."""
    return distribucion_suma().get(s, 0)


def esperanza_suma():
    """Valor esperado de la suma de dos dados (da 7)."""
    return esperanza(list(distribucion_suma().items()))


def pago(s, monto):
    """Ganancia si se acierta la suma s: pago justo de monto * (1/p - 1)."""
    return monto * (1 / prob_suma(s) - 1)


def esperanza_apuesta(s, monto):
    """Valor esperado de apostar a la suma s (con pago justo da 0)."""
    p = prob_suma(s)
    return esperanza([(pago(s, monto), p), (-monto, 1 - p)])
