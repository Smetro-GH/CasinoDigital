
import pandas as pd
import streamlit as st

from core import dados, ruleta, urna, volados
from core.probabilidad import frecuencia_acumulada, frecuencia_relativa, simular

st.title("🧪 Laboratorio")

st.write(
    "Simula muchas rondas de un juego y compara la **frecuencia observada** con la "
    "**probabilidad teórica**. Entre más rondas, más se parecen: es la **ley de los grandes números**."
)

URNA_EJEMPLO = urna.crear_urna_manual([10, 20, 30, 25, 15])


def jugar_ruleta():
    return ruleta.color(ruleta.girar())


def jugar_dados():
    dado1, dado2 = dados.lanzar_dos()
    return dado1 + dado2


JUEGOS = {
    "Adivina la bola": (
        lambda: urna.extraer_bola(URNA_EJEMPLO),
        {tipo: urna.probabilidad_tipo(URNA_EJEMPLO, tipo) for tipo in urna.TIPOS},
        "C",
    ),
    "Volados": (
        volados.lanzar,
        {volados.AGUILA: 0.5, volados.SOL: 0.5},
        volados.AGUILA,
    ),
    "Dados": (
        jugar_dados,
        dados.distribucion_suma(),
        7,
    ),
    "Ruleta": (
        jugar_ruleta,
        {"Rojo": 18 / 37, "Negro": 18 / 37, "Verde": 1 / 37},
        "Rojo",
    ),
}

juego_elegido = st.selectbox("Juego", list(JUEGOS.keys()))
n = st.select_slider("Número de rondas (N)", options=[100, 1000, 100000], value=1000)

if juego_elegido == "Adivina la bola":
    st.caption("Urna de ejemplo: A=10, B=20, C=30, D=25, E=15 (100 bolas).")
if juego_elegido == "Ruleta":
    st.caption("En la ruleta se cuenta el color de cada giro.")

if st.button("Simular"):
    juego, teoricas, evento = JUEGOS[juego_elegido]
    resultados = simular(juego, n)
    observadas = frecuencia_relativa(resultados)

    st.header("Frecuencia observada contra probabilidad teórica")
    resultados_posibles = list(teoricas.keys())
    tabla = pd.DataFrame(
        {
            "Observada": [observadas.get(r, 0) for r in resultados_posibles],
            "Teórica": [teoricas[r] for r in resultados_posibles],
        },
        index=[str(r) for r in resultados_posibles],
    )
    st.bar_chart(tabla, stack=False)

    tabla_texto = tabla.copy()
    tabla_texto["Diferencia"] = (tabla["Observada"] - tabla["Teórica"]).abs()
    st.dataframe(tabla_texto.style.format("{:.2%}"))

    st.header(f"Convergencia: frecuencia de \"{evento}\" ronda tras ronda")
    acumuladas = frecuencia_acumulada(resultados, evento)
    paso = max(1, len(acumuladas) // 500)  # Hasta ~500 puntos para que la gráfica no sea lenta.
    rondas = list(range(1, len(acumuladas) + 1))[::paso]
    convergencia = pd.DataFrame(
        {
            "Frecuencia observada": acumuladas[::paso],
            "Probabilidad teórica": [teoricas[evento]] * len(rondas),
        },
        index=rondas,
    )
    st.line_chart(convergencia)
    st.write(
        f"Después de {n:,} rondas la frecuencia de \"{evento}\" es "
        f"**{acumuladas[-1]:.2%}**; la probabilidad teórica es **{teoricas[evento]:.2%}**."
    )
