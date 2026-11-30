
import streamlit as st

from core.probabilidad import validar_entero_positivo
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

st.title("🔮 Adivina la bola")

st.write(
    "La urna tiene bolas de cinco tipos (A, B, C, D, E). La probabilidad de "
    "sacar un tipo es **bolas de ese tipo / total de bolas** (probabilidad clásica). "
    "El pago es justo: entre menos probable el tipo, más pagas si aciertas."
)

if "urna" not in st.session_state:
    st.session_state["urna"] = None
if "urna_ganadas" not in st.session_state:
    st.session_state["urna_ganadas"] = 0
if "urna_perdidas" not in st.session_state:
    st.session_state["urna_perdidas"] = 0

st.header("1. Prepara la urna")

modo = st.radio("¿Cómo se llena la urna?", ["Aleatoria", "Manual"], horizontal=True)

if modo == "Manual":
    columnas = st.columns(len(TIPOS))
    cantidades = []
    for columna, tipo in zip(columnas, TIPOS):
        cantidad = columna.number_input(f"Bolas {tipo}", min_value=0, value=1, step=1)
        cantidades.append(int(cantidad))
    if st.button("Crear urna"):
        if sum(cantidades) == 0:
            st.error("La urna necesita al menos una bola.")
        else:
            st.session_state["urna"] = crear_urna_manual(cantidades)
else:
    if st.button("Generar urna aleatoria"):
        st.session_state["urna"] = crear_urna_aleatoria()

urna = st.session_state["urna"]

if urna is None:
    st.info("Crea una urna para empezar a jugar.")
    st.stop()

st.header("2. Probabilidad teórica")

st.write(f"Total de bolas en la urna: **{total_bolas(urna)}**")
tabla = {
    "Tipo": TIPOS,
    "Bolas": [urna[tipo] for tipo in TIPOS],
    "Probabilidad": [f"{probabilidad_tipo(urna, tipo):.2%}" for tipo in TIPOS],
}
st.table(tabla)
st.bar_chart({tipo: probabilidad_tipo(urna, tipo) for tipo in TIPOS})

st.header("3. Apuesta")

tipos_disponibles = [tipo for tipo in TIPOS if urna[tipo] > 0]
tipo_elegido = st.selectbox("¿Qué tipo de bola saldrá?", tipos_disponibles)
monto_ingresado = st.number_input("Monto de apuesta (entero positivo)", value=10, step=1)

monto = validar_entero_positivo(monto_ingresado)
if monto is not None:
    st.caption(
        f"Si aciertas ganas {pago(urna, tipo_elegido, monto):.2f}; si fallas pierdes {monto}. "
        f"Esperanza de la apuesta: {esperanza_apuesta(urna, tipo_elegido, monto):.2f}"
    )

if st.button("Extraer bola"):
    if monto is None:
        st.error("El monto debe ser un número entero mayor que cero.")
    else:
        bola = extraer_bola(urna)
        if bola == tipo_elegido:
            st.session_state["urna_ganadas"] += 1
            st.success(f"Salió la bola {bola}. ¡Ganaste {pago(urna, tipo_elegido, monto):.2f}!")
        else:
            st.session_state["urna_perdidas"] += 1
            st.error(f"Salió la bola {bola}. Perdiste {monto}.")

# --- 4. Contador ---
st.header("4. Tus resultados")

ganadas = st.session_state["urna_ganadas"]
perdidas = st.session_state["urna_perdidas"]
col_ganadas, col_perdidas = st.columns(2)
col_ganadas.metric("Ganadas", ganadas)
col_perdidas.metric("Perdidas", perdidas)
if ganadas + perdidas > 0:
    st.write(
        f"Frecuencia relativa de aciertos: **{ganadas / (ganadas + perdidas):.2%}** "
        f"(probabilidad teórica de {tipo_elegido}: {probabilidad_tipo(urna, tipo_elegido):.2%})"
    )
