
import streamlit as st

from core.dados import (
    SUMAS,
    distribucion_suma,
    esperanza_apuesta,
    esperanza_suma,
    lanzar_dos,
    pago,
    prob_suma,
)
from core.probabilidad import validar_entero_positivo

st.title("🎲 Dados")

st.write(
    "Al lanzar dos dados hay **36 combinaciones** igual de probables: ese es el **espacio muestral**. "
    "Las sumas no son igual de probables: el 7 sale de 6 formas y el 2 de una sola. "
    "En promedio, la suma es **7** (la **esperanza**)."
)

if "dados_ganadas" not in st.session_state:
    st.session_state["dados_ganadas"] = 0
if "dados_perdidas" not in st.session_state:
    st.session_state["dados_perdidas"] = 0

st.header("Apuesta")

suma_elegida = st.selectbox("¿Qué suma va a salir?", SUMAS, index=SUMAS.index(7))
monto_ingresado = st.number_input("Monto de apuesta (entero positivo)", value=10, step=1)
monto = validar_entero_positivo(monto_ingresado)

if monto is not None:
    st.caption(
        f"Pago justo: si aciertas ganas {pago(suma_elegida, monto):.2f}; si fallas pierdes {monto}. "
        f"Esperanza de la apuesta: {esperanza_apuesta(suma_elegida, monto):.2f}"
    )

if st.button("Lanzar dados"):
    if monto is None:
        st.error("El monto debe ser un número entero mayor que cero.")
    else:
        dado1, dado2 = lanzar_dos()
        suma = dado1 + dado2
        if suma == suma_elegida:
            st.session_state["dados_ganadas"] += 1
            st.success(f"Salió {dado1} + {dado2} = {suma}. ¡Ganaste {pago(suma_elegida, monto):.2f}!")
        else:
            st.session_state["dados_perdidas"] += 1
            st.error(f"Salió {dado1} + {dado2} = {suma}. Perdiste {monto}.")

st.header("Probabilidad teórica")

distribucion = distribucion_suma()
st.write("Distribución de probabilidad de la suma de dos dados:")
st.bar_chart({str(s): p for s, p in distribucion.items()})
st.write(
    f"P(suma = {suma_elegida}) = {round(prob_suma(suma_elegida) * 36)}/36 = "
    f"**{prob_suma(suma_elegida):.2%}**. Esperanza de la suma: **{esperanza_suma():.0f}**."
)

with st.expander("Ver las 36 combinaciones"):
    tabla = {
        f"Dado 1 = {d1}": [d1 + d2 for d2 in range(1, 7)] for d1 in range(1, 7)
    }
    st.table(tabla)

st.header("Tus resultados")

ganadas = st.session_state["dados_ganadas"]
perdidas = st.session_state["dados_perdidas"]
col_ganadas, col_perdidas = st.columns(2)
col_ganadas.metric("Ganadas", ganadas)
col_perdidas.metric("Perdidas", perdidas)
if ganadas + perdidas > 0:
    st.write(f"Frecuencia relativa de aciertos: **{ganadas / (ganadas + perdidas):.2%}**")
