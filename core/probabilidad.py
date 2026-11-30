

def prob_clasica(favorables, total):
    """Probabilidad clásica: casos favorables entre casos totales."""
    return favorables / total


def esperanza(distribucion):
    """Valor esperado de una distribución dada como lista de (valor, probabilidad)."""
    return sum(valor * probabilidad for valor, probabilidad in distribucion)


def simular(juego, n):
    """Ejecuta juego() n veces y devuelve la lista de resultados."""
    return [juego() for _ in range(n)]


def frecuencia_relativa(resultados):
    """Diccionario resultado -> proporción de veces que apareció."""
    total = len(resultados)
    if total == 0:
        return {}
    conteo = {}
    for resultado in resultados:
        conteo[resultado] = conteo.get(resultado, 0) + 1
    return {resultado: veces / total for resultado, veces in conteo.items()}


def frecuencia_acumulada(resultados, evento):
    """Lista con la proporción de veces que ha salido evento tras cada intento."""
    acumuladas = []
    veces = 0
    for i, resultado in enumerate(resultados, start=1):
        if resultado == evento:
            veces += 1
        acumuladas.append(veces / i)
    return acumuladas


def validar_entero_positivo(valor):
    try:
        numero = int(valor)
    except (TypeError, ValueError):
        return None
    if numero <= 0:
        return None
    return numero
