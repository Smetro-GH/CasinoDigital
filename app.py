"""Portada del Casino de Probabilidad."""

import streamlit as st

st.set_page_config(page_title="Casino de Probabilidad", page_icon="🎲")

st.title("🎲 Casino de Probabilidad")

st.write(
    "Un casino digital educativo para entender la probabilidad jugando. "
    "No se usa dinero real: el monto de apuesta solo sirve para calcular "
    "cuánto ganarías o perderías en cada ronda."
)

st.write("Elige un juego en el menú de la izquierda.")

st.header("Qué enseña cada juego")

st.subheader("🔮 Adivina la bola")
st.write(
    "Una urna con bolas de cinco tipos. Aprende la **probabilidad clásica** "
    "(casos favorables entre casos totales) y compárala con la **frecuencia relativa**."
)

st.subheader("🪙 Volados")
st.write(
    "Lanzamientos de moneda. Aprende la **independencia de eventos** y por qué "
    "la **falacia del jugador** es un error: tras una racha, la siguiente "
    "moneda sigue teniendo 50 % de probabilidad."
)

st.subheader("🎲 Dados")
st.write(
    "La suma de dos dados. Aprende qué es el **espacio muestral**, una "
    "**distribución de probabilidad** y la **esperanza**."
)

st.subheader("🎡 Ruleta")
st.write(
    "Ruleta europea de 37 casillas. Aprende el **valor esperado** y la "
    "**ventaja de la casa**: a la larga, toda apuesta pierde 2.70 %."
)

st.subheader("🧪 Laboratorio")
st.write(
    "Simula miles de rondas y observa la **ley de los grandes números**: "
    "la frecuencia observada se acerca a la probabilidad teórica."
)
