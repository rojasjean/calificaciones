import streamlit as st
import pandas as pd

# ------------------------------------------------------------
# CONFIGURACIÓN
# ------------------------------------------------------------
st.set_page_config(page_title="Consulta de Calificaciones", page_icon="📊", layout="centered")

st.title("📚 Consulta de Calificaciones")
st.write("Digita tu **ID de estudiante** para consultar tus calificaciones.")

# ------------------------------------------------------------
# ENLACE DE DESCARGA DIRECTA DE ONEDRIVE
# ------------------------------------------------------------
# 👉 Reemplaza este enlace con el tuyo convertido en descarga directa
EXCEL_URL = "https://4jservicios369-my.sharepoint.com/personal/jean_rojas_danes_live/_layouts/15/download.aspx?UniqueId=2fadb715%2D1eb4%2D4fcb%2Da3bb%2D2d8de1e7e790"

# Cargar Excel
@st.cache_data
def cargar_datos():
    try:
        df = pd.read_excel(EXCEL_URL, header=None)
        return df
    except Exception as e:
        st.error(f"⚠️ No se pudo cargar el archivo: {e}")
        return None

df = cargar_datos()

# ------------------------------------------------------------
# BÚSQUEDA POR ID
# ------------------------------------------------------------
if df is not None:
    student_id = st.text_input("🔑 Ingresa tu ID de estudiante:")

    if student_id:
        # Buscar ID en la primera columna (columna A -> índice 0)
        fila = df[df[0].astype(str) == student_id]

        if fila.empty:
            st.warning("❌ No se encontró ningún estudiante con ese ID.")
        else:
            nombre = fila.iloc[0, 1]  # Columna B es el nombre
            st.subheader(f"👤 Estudiante: {nombre}")

            # Procesar asignaturas (cada 5 columnas = una materia)
            calificaciones = {}
            materias = ["Matemáticas", "Lengua Española", "Ciencias Sociales",
                        "Ciencias Naturales", "Inglés", "Educación Física",
                        "Arte", "Formación Humana", "Tecnología"]

            start_col = 2  # A=0, B=1 → desde C empiezan las notas
            for i, materia in enumerate(materias):
                cols = list(range(start_col + i*5, start_col + (i+1)*5))
                notas = fila.iloc[0, cols].tolist()
                calificaciones[materia] = notas

            # Mostrar tabla
            resultados = pd.DataFrame.from_dict(calificaciones, orient="index",
                                                columns=[f"Nota {i+1}" for i in range(5)])
            st.dataframe(resultados, use_container_width=True)
