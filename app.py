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
if conexion.is_connected():
   st.success("Conexión exitosa a la base de datos")
   df=pd.read_sql("SELECT * FROM CLIENTE", conexion)
   st.dataframe(df)
   df_localidad=df.groupby("localidad").size().reset_index(name="cantidad")
   st.dataframe(df_localidad)
   fig=px.bar(df_localidad, x="localidad", y="cantidad", title="Cantidad de Clientes")
   st.plotly_chart(fig)
   
   df_productos=pd.read_sql("SELECT * FROM producto", conexion)
   st.header("Datos de productos")
   st.dataframe(df_productos)
   fig_producto=px.bar(df_productos, x="nombre", y="costo", title="Productos vs Costo")
   st.plotly_chart(fig_producto)
   st.title("Comandos Básicos")
   st.dataframe(df.head())
   st.dataframe(df.tail())
   print(df.info())
   st.write("Informacion del DataFrame:", df.info())
   st.write("Numero de filas y columnas:", df.shape)
   st.write("Nombre de columnas:", df.columns)
   st.dataframe(df.describe())
   st.write("Valores nullos:", df.isnull().sum())
   st.write("Tipos de datos de las columnas:", df.dtypes)
   st.write("Valores duplicados:", df.duplicated().sum())
   st.write("Valores duplicado productos:", df_productos.duplicated().sum())
   
else:
     st.error("Error en la conexión")   
#crear cursor
cursor=conexion.cursor()
#Consultar los datos de la tabla clientes mostrar en un dataframe, mostrar en nuestro srteamlit
cursor.execute("SELECT * FROM cliente")
resultados=cursor.fetchall()
df=pd.DataFrame(resultados,columns=[i[0]for i in cursor.description])
st.title("Datos de Clientes")
st.dataframe(df)

#leer directamente desde mysql a un dataframe
df_mysql=pd.read_sql("SELECT * FROM cliente", conexion)
st.title("Datos de Clientes desde MySQL a DataFrame")
st.dataframe(df_mysql)

df_productos=pd.read_sql("SELECT * FROM producto", conexion)
st.title("Datos de Producto desde MySQL a DataFrame")
st.dataframe(df_productos)

df_proveedores=pd.read_sql("SELECT * FROM proveedor", conexion)
st.title("Datos de Proveedor desde MySQL a DataFrame")
st.dataframe(df_proveedores)


