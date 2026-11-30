import random

AGUILA = "Águila"
SOL = "Sol"


def lanzar(p=0.5):
    """Lanza la moneda: Águila con probabilidad p, Sol con probabilidad 1 - p."""
    if random.random() < p:
        return AGUILA
    return SOL


def generar_serie(n, p=0.5):
    """Lista con n lanzamientos."""
    return [lanzar(p) for _ in range(n)]


def racha_maxima(serie):
    """Longitud de la racha más larga de resultados iguales seguidos."""
    if not serie:
        return 0
    maxima = 1
    actual = 1
    for anterior, siguiente in zip(serie, serie[1:]):
        if siguiente == anterior:
            actual += 1
        else:
            actual = 1
        maxima = max(maxima, actual)
    return maxima


def prob_racha(k, n, simulaciones=10000):
    """Probabilidad (por simulación) de ver una racha de al menos k en n lanzamientos."""
    exitos = 0
    for _ in range(simulaciones):
        if racha_maxima(generar_serie(n)) >= k:
            exitos += 1
    return exitos / simulaciones


def frecuencia_tras_racha(serie, k):
    """Después de k resultados iguales seguidos, proporción de veces que se repite.

    Sirve para mostrar la falacia del jugador: el resultado debería
    acercarse a 0.5, no a algo menor. Devuelve None si nunca hubo una racha de k.
    """
    repeticiones = 0
    casos = 0
    for i in range(k, len(serie)):
        ultimos = serie[i - k:i]
        if all(resultado == ultimos[0] for resultado in ultimos):
            casos += 1
            if serie[i] == ultimos[0]:
                repeticiones += 1
    if casos == 0:
        return None
    return repeticiones / casos
