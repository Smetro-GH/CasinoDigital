
from datetime import datetime
from io import BytesIO

import pandas as pd
import streamlit as st
from openpyxl import Workbook
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.styles import Font, PatternFill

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


def crear_excel(juego_nombre, n, evento, tabla, convergencia, fecha):
    """Arma un libro de Excel con el resumen, las frecuencias y la convergencia."""
    libro = Workbook()
    negrita = Font(bold=True, color="FFFFFF")
    relleno = PatternFill("solid", fgColor="4472C4")

    def encabezados(hoja, titulos):
        hoja.append(titulos)
        for celda in hoja[hoja.max_row]:
            celda.font = negrita
            celda.fill = relleno

    # Hoja 1: datos generales de la simulación.
    resumen = libro.active
    resumen.title = "Resumen"
    encabezados(resumen, ["Dato", "Valor"])
    frecuencia_final = convergencia["Frecuencia observada"].iloc[-1]
    teorica_evento = tabla.loc[str(evento), "Teórica"]
    filas = [
        ("Juego", juego_nombre),
        ("Rondas (N)", n),
        ("Evento seguido", str(evento)),
        ("Frecuencia final del evento", frecuencia_final),
        ("Probabilidad teórica del evento", teorica_evento),
        ("Fecha", fecha.strftime("%Y-%m-%d %H:%M:%S")),
    ]
    for fila in filas:
        resumen.append(fila)
    resumen["B5"].number_format = "0.00%"
    resumen["B6"].number_format = "0.00%"
    resumen.column_dimensions["A"].width = 32
    resumen.column_dimensions["B"].width = 22

    # Hoja 2: frecuencia observada contra teórica, con gráfica de barras.
    frecuencias = libro.create_sheet("Frecuencias")
    encabezados(frecuencias, ["Resultado", "Observada", "Teórica", "Diferencia"])
    for resultado, fila in tabla.iterrows():
        frecuencias.append(
            [resultado, fila["Observada"], fila["Teórica"], abs(fila["Observada"] - fila["Teórica"])]
        )
    for fila in frecuencias.iter_rows(min_row=2, min_col=2, max_col=4):
        for celda in fila:
            celda.number_format = "0.00%"
    for columna in "ABCD":
        frecuencias.column_dimensions[columna].width = 14

    barras = BarChart()
    barras.title = "Frecuencia observada contra probabilidad teórica"
    barras.y_axis.title = "Proporción"
    barras.y_axis.number_format = "0%"
    ultima = frecuencias.max_row
    barras.add_data(Reference(frecuencias, min_col=2, max_col=3, min_row=1, max_row=ultima), titles_from_data=True)
    barras.set_categories(Reference(frecuencias, min_col=1, min_row=2, max_row=ultima))
    barras.width, barras.height = 18, 9
    frecuencias.add_chart(barras, "F2")

    # Hoja 3: convergencia ronda tras ronda, con gráfica de líneas.
    hoja_conv = libro.create_sheet("Convergencia")
    encabezados(hoja_conv, ["Ronda", "Frecuencia observada", "Probabilidad teórica"])
    for ronda, fila in convergencia.iterrows():
        hoja_conv.append([ronda, fila["Frecuencia observada"], fila["Probabilidad teórica"]])
    for fila in hoja_conv.iter_rows(min_row=2, min_col=2, max_col=3):
        for celda in fila:
            celda.number_format = "0.00%"
    hoja_conv.column_dimensions["A"].width = 10
    hoja_conv.column_dimensions["B"].width = 22
    hoja_conv.column_dimensions["C"].width = 22

    lineas = LineChart()
    lineas.title = f'Convergencia de la frecuencia de "{evento}"'
    lineas.x_axis.title = "Ronda"
    lineas.y_axis.title = "Proporción"
    lineas.y_axis.number_format = "0%"
    ultima = hoja_conv.max_row
    lineas.add_data(Reference(hoja_conv, min_col=2, max_col=3, min_row=1, max_row=ultima), titles_from_data=True)
    lineas.set_categories(Reference(hoja_conv, min_col=1, min_row=2, max_row=ultima))
    lineas.width, lineas.height = 20, 10
    hoja_conv.add_chart(lineas, "E2")

    archivo = BytesIO()
    libro.save(archivo)
    return archivo.getvalue()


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

    resultados_posibles = list(teoricas.keys())
    tabla = pd.DataFrame(
        {
            "Observada": [observadas.get(r, 0) for r in resultados_posibles],
            "Teórica": [teoricas[r] for r in resultados_posibles],
        },
        index=[str(r) for r in resultados_posibles],
    )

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
    if rondas[-1] != len(acumuladas):  # Asegura que la última ronda siempre aparezca.
        convergencia.loc[len(acumuladas)] = [acumuladas[-1], teoricas[evento]]

    # Se guarda en la sesión para que los resultados no se borren al descargar el Excel.
    st.session_state["laboratorio"] = {
        "juego": juego_elegido,
        "n": n,
        "evento": evento,
        "tabla": tabla,
        "convergencia": convergencia,
        "fecha": datetime.now(),
    }

lab = st.session_state.get("laboratorio")
if lab:
    tabla = lab["tabla"]
    convergencia = lab["convergencia"]
    evento = lab["evento"]
    teorica_evento = tabla.loc[str(evento), "Teórica"]
    frecuencia_final = convergencia["Frecuencia observada"].iloc[-1]

    st.caption(f"Resultados de: {lab['juego']}, {lab['n']:,} rondas.")

    st.header("Frecuencia observada contra probabilidad teórica")
    st.bar_chart(tabla, stack=False)

    tabla_texto = tabla.copy()
    tabla_texto["Diferencia"] = (tabla["Observada"] - tabla["Teórica"]).abs()
    st.dataframe(tabla_texto.style.format("{:.2%}"))

    st.header(f"Convergencia: frecuencia de \"{evento}\" ronda tras ronda")
    st.line_chart(convergencia)
    st.write(
        f"Después de {lab['n']:,} rondas la frecuencia de \"{evento}\" es "
        f"**{frecuencia_final:.2%}**; la probabilidad teórica es **{teorica_evento:.2%}**."
    )

    excel = crear_excel(lab["juego"], lab["n"], evento, tabla, convergencia, lab["fecha"])
    nombre = f"laboratorio_{lab['juego'].replace(' ', '_').lower()}_{lab['n']}.xlsx"
    st.download_button(
        "📥 Exportar resultados a Excel",
        data=excel,
        file_name=nombre,
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    )
