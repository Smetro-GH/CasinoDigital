
import streamlit as st

from core.probabilidad import validar_entero_positivo
from core.ruleta import (
    APUESTAS,
    CASILLAS,
    color,
    esperanza_apuesta,
    gana,
    girar,
    pago,
    prob_apuesta,
)

st.title("🎡 Ruleta")

st.write(
    "Ruleta europea de 37 casillas (0 a 36). Los pagos están calculados como si hubiera "
    "36 casillas, pero el **0** hace perder casi todas las apuestas. Por eso el **valor esperado** "
    "de cualquier apuesta es **-2.70 %** del monto: la **ventaja de la casa**."
)

if "ruleta_ganadas" not in st.session_state:
    st.session_state["ruleta_ganadas"] = 0
if "ruleta_perdidas" not in st.session_state:
    st.session_state["ruleta_perdidas"] = 0

ICONOS = {"Rojo": "🔴", "Negro": "⚫", "Verde": "🟢"}

st.header("Apuesta")

tipo = st.selectbox("Tipo de apuesta", list(APUESTAS.keys()))

if tipo == "Número":
    eleccion = st.number_input("Número (0 a 36)", min_value=0, max_value=36, value=17, step=1)
    eleccion = int(eleccion)
elif tipo == "Color":
    eleccion = st.radio("Color", ["Rojo", "Negro"], horizontal=True)
elif tipo == "Par/Impar":
    eleccion = st.radio("Paridad", ["Par", "Impar"], horizontal=True)
else:
    etiquetas = {1: "1ª docena (1-12)", 2: "2ª docena (13-24)", 3: "3ª docena (25-36)"}
    eleccion = st.radio("Docena", [1, 2, 3], format_func=etiquetas.get, horizontal=True)

monto_ingresado = st.number_input("Monto de apuesta (entero positivo)", value=10, step=1)
monto = validar_entero_positivo(monto_ingresado)

if monto is not None:
    st.caption(
        f"Si ganas te pagan {pago(tipo, monto)}; si pierdes, pierdes {monto}. "
        f"Esperanza de la apuesta: {esperanza_apuesta(tipo, monto):.2f}"
    )

if st.button("Girar ruleta"):
    if monto is None:
        st.error("El monto debe ser un número entero mayor que cero.")
    else:
        numero = girar()
        casilla = f"{ICONOS[color(numero)]} {numero} ({color(numero)})"
        if gana(tipo, eleccion, numero):
            st.session_state["ruleta_ganadas"] += 1
            st.success(f"Salió {casilla}. ¡Ganaste {pago(tipo, monto)}!")
        else:
            st.session_state["ruleta_perdidas"] += 1
            st.error(f"Salió {casilla}. Perdiste {monto}.")

st.header("Probabilidad teórica")

st.write("Esperanza calculada para una apuesta de 100:")
tabla = {
    "Apuesta": list(APUESTAS.keys()),
    "Casillas que ganan": [f"{APUESTAS[t][0]} de {CASILLAS}" for t in APUESTAS],
    "Probabilidad": [f"{prob_apuesta(t):.2%}" for t in APUESTAS],
    "Pago": [f"{APUESTAS[t][1]}:1" for t in APUESTAS],
    "Esperanza": [f"{esperanza_apuesta(t, 100):.2f}" for t in APUESTAS],
}
st.table(tabla)
st.write(
    "Todas las apuestas tienen la misma esperanza: **-2.70 por cada 100** apostados. "
    "No hay apuesta que le gane a la casa a la larga."
)

st.header("Tus resultados")

ganadas = st.session_state["ruleta_ganadas"]
perdidas = st.session_state["ruleta_perdidas"]
col_ganadas, col_perdidas = st.columns(2)
col_ganadas.metric("Ganadas", ganadas)
col_perdidas.metric("Perdidas", perdidas)
if ganadas + perdidas > 0:
    st.write(
        f"Frecuencia relativa de aciertos: **{ganadas / (ganadas + perdidas):.2%}** "
        f"(teórica para {tipo}: {prob_apuesta(tipo):.2%})"
    )
