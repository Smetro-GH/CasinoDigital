
import random

from core.probabilidad import esperanza, prob_clasica

CASILLAS = 37
ROJOS = {1, 3, 5, 7, 9, 12, 14, 16, 18, 19, 21, 23, 25, 27, 30, 32, 34, 36}

APUESTAS = {
    "Número": (1, 35),
    "Color": (18, 1),
    "Par/Impar": (18, 1),
    "Docena": (12, 2),
}


def girar():
    """Gira la ruleta y devuelve un número de 0 a 36."""
    return random.randint(0, CASILLAS - 1)


def color(numero):
    if numero == 0:
        return "Verde"
    if numero in ROJOS:
        return "Rojo"
    return "Negro"


def paridad(numero):
    if numero == 0:
        return None
    if numero % 2 == 0:
        return "Par"
    return "Impar"


def docena(numero):
    if numero == 0:
        return None
    return (numero - 1) // 12 + 1


def gana(tipo, eleccion, numero):
    if tipo == "Número":
        return numero == eleccion
    if tipo == "Color":
        return color(numero) == eleccion
    if tipo == "Par/Impar":
        return paridad(numero) == eleccion
    if tipo == "Docena":
        return docena(numero) == eleccion
    return False


def prob_apuesta(tipo):
    casillas_ganadoras, _ = APUESTAS[tipo]
    return prob_clasica(casillas_ganadoras, CASILLAS)


def pago(tipo, monto):
    _, pago_por_peso = APUESTAS[tipo]
    return monto * pago_por_peso


def esperanza_apuesta(tipo, monto):
    p = prob_apuesta(tipo)
    return esperanza([(pago(tipo, monto), p), (-monto, 1 - p)])
