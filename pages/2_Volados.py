
import streamlit as st

from core.probabilidad import validar_entero_positivo
from core.volados import (
    AGUILA,
    SOL,
    frecuencia_tras_racha,
    generar_serie,
    lanzar,
    prob_racha,
    racha_maxima,
)

st.title("🪙 Volados")

st.write(
    "Cada volado es **independiente** de los anteriores: la moneda no tiene memoria. "
    "Creer que después de varias águilas \"ya toca sol\" es la **falacia del jugador**. "
    "Aunque lleves una racha, la probabilidad del siguiente volado sigue siendo **50 %**."
)

if "volados_ganadas" not in st.session_state:
    st.session_state["volados_ganadas"] = 0
if "volados_perdidas" not in st.session_state:
    st.session_state["volados_perdidas"] = 0

st.header("Apuesta")

eleccion = st.radio("¿Qué va a salir?", [AGUILA, SOL], horizontal=True)
monto_ingresado = st.number_input("Monto de apuesta (entero positivo)", value=10, step=1)
monto = validar_entero_positivo(monto_ingresado)
st.caption("Pago 1:1: si aciertas ganas lo mismo que apostaste.")

if st.button("Lanzar moneda"):
    if monto is None:
        st.error("El monto debe ser un número entero mayor que cero.")
    else:
        resultado = lanzar()
        if resultado == eleccion:
            st.session_state["volados_ganadas"] += 1
            st.success(f"Salió {resultado}. ¡Ganaste {monto}!")
        else:
            st.session_state["volados_perdidas"] += 1
            st.error(f"Salió {resultado}. Perdiste {monto}.")
        st.info("El siguiente volado vuelve a tener 50 % de águila y 50 % de sol, salga lo que salga ahora.")

st.header("Probabilidad teórica")

col_aguila, col_sol, col_esperanza = st.columns(3)
col_aguila.metric("P(Águila)", "50 %")
col_sol.metric("P(Sol)", "50 %")
col_esperanza.metric("Esperanza por peso", "0")

st.header("Experimento: rachas y falacia del jugador")

st.write(
    "En una serie de volados al azar aparecen rachas más largas de lo que la gente espera. "
    "Eso no significa que la moneda \"se deba\" equilibrar."
)

n = st.slider("Volados en la serie", min_value=10, max_value=100, value=20)
k = st.slider("Largo de racha a estudiar (k)", min_value=2, max_value=10, value=5)

if st.button("Lanzar serie"):
    serie = generar_serie(n)
    st.write(" ".join("🦅" if r == AGUILA else "☀️" for r in serie))
    st.write(f"Racha más larga en esta serie: **{racha_maxima(serie)}**")

    probabilidad = prob_racha(k, n, simulaciones=5000)
    st.write(
        f"Probabilidad (simulada) de ver una racha de al menos {k} en {n} volados: "
        f"**{probabilidad:.1%}**"
    )

    serie_larga = generar_serie(100000)
    repeticion = frecuencia_tras_racha(serie_larga, k)
    if repeticion is not None:
        st.write(
            f"En 100,000 volados, después de {k} resultados iguales seguidos, "
            f"el siguiente fue igual el **{repeticion:.1%}** de las veces: casi 50 %, "
            "como dice la independencia."
        )

st.header("Tus resultados")

ganadas = st.session_state["volados_ganadas"]
perdidas = st.session_state["volados_perdidas"]
col_ganadas, col_perdidas = st.columns(2)
col_ganadas.metric("Ganadas", ganadas)
col_perdidas.metric("Perdidas", perdidas)
if ganadas + perdidas > 0:
    st.write(f"Frecuencia relativa de aciertos: **{ganadas / (ganadas + perdidas):.2%}** (teórica: 50 %)")
