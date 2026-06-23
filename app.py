import streamlit as st
import pandas as pd

# Cargar el archivo Excel indicando que los encabezados están en la tercera fila
df = pd.read_excel("JPA2026_22Junio.xlsx", header=2)

# Limpiar espacios invisibles en los nombres de columnas
df.columns = df.columns.str.strip()

# Crear columna auxiliar con nombre completo
df["NOMBRE_COMPLETO"] = (
    df["NOMBRE"].fillna("") + " " +
    df["P. APELLIDO"].fillna("") + " " +
    df["S. APELLIDO"].fillna("")
)

st.title("Consulta de Inscripción de Estudiantes")

nombre = st.text_input("Nombre completo del estudiante")
liceo = st.text_input("Nombre del liceo")

if st.button("Buscar"):
    resultado = df[
        df["NOMBRE_COMPLETO"].str.contains(nombre, case=False, na=False) &
        df["ESTABLECIMIENTO"].str.contains(liceo, case=False, na=False)
    ]
    
    if not resultado.empty:
        st.success("✅ Estudiante encontrado:")
        st.dataframe(resultado[["NOMBRE_COMPLETO","ESTABLECIMIENTO"]])
    else:
        st.error("❌ No se encontró ningún registro con esos datos.")
