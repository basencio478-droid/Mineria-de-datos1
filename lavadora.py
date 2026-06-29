#importamos mysql.conector
import mysql.connector
import pandas as pd
import streamlit as st
import plotly.express as px

#conectar mysql
conexion= mysql.connector.connect(
    host="localhost",
    user="root",
    password="Bianquita09",
    database="bd_lavadora"
)

df_productos= pd.read_sql("SELECT * FROM producto", conexion)

# ============================================
# EXPLORACIÓN DE DATOS 
# Comandos 
# ============================================

st.header("Datos de productos")
st.dataframe(df_productos)


st.title("COMANDOS DE EXPLORACIÓN")

st.subheader("df.head() : primeras 5 filas")
st.dataframe(df_productos.head())

st.subheader("df.tail() : últimas 5 filas")
st.dataframe(df_productos.tail())

 
st.subheader("df.describe() : estadísticas descriptivas (numéricas)")
st.dataframe(df_productos.describe())
 
st.subheader("df.isnull().sum() : valores nulos por columna")
st.write(df_productos.isnull().sum())
 
st.subheader("df.shape : número de filas y columnas")
st.write(df_productos.shape)
 
st.subheader("df.columns : nombres de las columnas")
st.write(df_productos.columns)
 
st.subheader("df.dtypes : tipos de datos de cada columna")
st.write(df_productos.dtypes)
 
st.write("Valores duplicados productos:", df_productos.duplicated().sum())


# Copia de trabajo para conservar el dataframe original
df_clean = df_productos.copy()
 
# --------------------------------------------
# 3) TRATAR VALORES FALTANTES
# --------------------------------------------
st.header("3. Tratar valores faltantes")
 
# Reemplazar por un valor fijo en columnas de texto que pueden venir vacías
df_clean["codigo_barra"] = df_clean["codigo_barra"].fillna(0)
df_clean["descripcion"] = df_clean["descripcion"].fillna(0)
df_clean["codigo_principal"] = df_clean["codigo_principal"].fillna(0)
df_clean["ubicacion_texto"] = df_clean["ubicacion_texto"].fillna(0)
 
# Reemplazar por la media en columnas numéricas (igual que df["Edad"].fillna(df["Edad"].mean()))
df_clean["stock"].fillna(df_clean["stock"].mean(), inplace=True)
df_clean["stock_previo"].fillna(df_clean["stock_previo"].mean(), inplace=True)
df_clean["utilidad"].fillna(df_clean["utilidad"].mean(), inplace=True)
 
st.write("Valores nulos después del tratamiento:", df_clean.isnull().sum())
 
# --------------------------------------------
# 4) ELIMINAR DUPLICADOS
# --------------------------------------------
st.header("4. Eliminar duplicados")
 
st.write("Duplicados detectados (df.duplicated()):", df_clean.duplicated().sum())
 
df_clean = df_clean.drop_duplicates()
 
st.write("Filas después de drop_duplicates():", df_clean.shape[0])
 
# --------------------------------------------
# 7) DETECTAR VALORES ATÍPICOS (costo y pvp)
# --------------------------------------------
st.header("7. Detectar valores atípicos")
 
st.write("Estadísticas descriptivas:", df_clean.describe())
 
# costo y pvp llegan como Decimal desde MySQL; se convierten a float
# para poder calcular cuantiles sin errores.
df_clean["costo"] = pd.to_numeric(df_clean["costo"], errors="coerce")
df_clean["pvp"] = pd.to_numeric(df_clean["pvp"], errors="coerce")
 
for columna in ["costo", "pvp"]:
    Q1 = df_clean[columna].quantile(0.25)
    Q3 = df_clean[columna].quantile(0.75)
    IQR = Q3 - Q1
 
    limite_inferior = Q1 - 1.5 * IQR
    limite_superior = Q3 + 1.5 * IQR
 
    


 
# --------------------------------------------
# 9) VERIFICAR RESULTADO FINAL
# --------------------------------------------
st.title("VERIFICAR RESULTADO FINAL")
 
st.subheader("Dimensiones del dataset")
st.write(df_clean.shape)
 
st.subheader("Resumen estadístico")
st.dataframe(df_clean.describe())
 
st.subheader("Datos limpios")
st.dataframe(df_clean)
 
# Guardar datos limpios
df_clean.to_csv("datos_limpios.csv", index=False)
st.success("Datos limpios guardados en 'datos_limpios.csv'")


 
# Botón de descarga para el usuario (siempre con los datos actualizados de esta ejecución)
csv_bytes = df_clean.to_csv(index=False, sep=";").encode("utf-8")
st.download_button(
    label="Descargar CSV actualizado",
    data=csv_bytes,
    file_name="datos_limpios.csv",
    mime="text/csv",
)