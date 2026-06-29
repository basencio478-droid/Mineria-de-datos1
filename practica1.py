import streamlit as st
import pandas as pd
import sweetviz as sv
import plotly.express as px
import streamlit.components.v1 as components
import tempfile
from datetime import datetime

# ==========================================
# CONFIGURACIÓN
# ==========================================

st.set_page_config(
    page_title="Análisis de Personas con Discapacidad",
    page_icon="📊",
    layout="wide"
)

# ==========================================
# TÍTULO PRINCIPAL
# ==========================================

st.title("📊 Análisis Exploratorio de Datos")
st.markdown("### Personas con Discapacidad - Ecuador 2023")

# ==========================================
# CARGA DE ARCHIVO
# ==========================================

archivo = st.file_uploader(
    "Seleccione un archivo CSV",
    type=["csv"]
)

# ==========================================
# SI SE CARGA EL ARCHIVO
# ==========================================

if archivo is not None:

    df = pd.read_csv(
        archivo,
        sep=";",
        encoding="utf-8"
    )

    st.success("✅ Archivo cargado correctamente")

    fecha = datetime.now().strftime("%d/%m/%Y")

    # ==========================================
    # PESTAÑAS
    # ==========================================

    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
        "🏠 Portada",
        "📋 Datos",
        "📈 Información Descriptiva",
        "📊 Visualizaciones",
        "🔍 Sweetviz",
        "📝 Conclusiones"
    ])

    # ==========================================
    # PORTADA
    # ==========================================

    with tab1:

        try:
            st.image("logo.png", width=250)
        except:
            st.warning("No se encontró logo.png")

        st.markdown(
            """
            <h1 style='text-align:center; color:#1F4E79;'>
            ANÁLISIS EXPLORATORIO DE DATOS
            </h1>
            """,
            unsafe_allow_html=True
        )

        st.markdown(
            """
            <h3 style='text-align:center;'>
            Personas con Discapacidad 2023 - Ecuador
            </h3>
            """,
            unsafe_allow_html=True
        )

        st.markdown("---")

        st.write("### 👩‍🎓 Estudiante")
        st.write("Bianca Scarlette Asencio Jimbo")

        st.write("### 👨‍🏫 Docente")
        st.write("Mgtr. Verónica Paulina Chimbo Coronel")

        st.write("### 📚 Materia")
        st.write("Minería de Datos")

        st.write("### 📧 Correo Electrónico")
        st.write("bianca.asencio.est@tecazuay.edu.ec")

        st.write("### 📅 Fecha")
        st.write(fecha)

    # ==========================================
    # DATOS
    # ==========================================

    with tab2:

        st.header("📋 Conjunto de Datos")

        st.dataframe(
            df,
            use_container_width=True,
            height=600
        )

    # ==========================================
    # INFORMACIÓN DESCRIPTIVA
    # ==========================================

    with tab3:

        st.header("📈 Información Descriptiva")

        col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Número de Registros",
            f"{df.shape[0]:,}"
        )

    with col2:
        st.metric(
            "Número de Variables",
            df.shape[1]
        )

    # ==========================================
    # TIPOS DE DATOS
    # ==========================================

    st.subheader("Tipos de Datos")

    tipos = pd.DataFrame({
        "Variable": df.columns,
        "Tipo": df.dtypes.astype(str)
    })

    st.dataframe(
        tipos,
        use_container_width=True
    )

    # ==========================================
    # RESUMEN DE TIPOS
    # ==========================================

    st.subheader("Resumen de Tipos de Datos")

    conteo_tipos = df.dtypes.astype(str).value_counts()

    resumen_tipos = pd.DataFrame({
        "Tipo de Dato": conteo_tipos.index,
        "Cantidad": conteo_tipos.values
    })

    st.dataframe(
        resumen_tipos,
        use_container_width=True
    )

    # ==========================================
    # INFORMACIÓN GENERAL
    # ==========================================

    st.subheader("Información General de Variables")

    info_df = pd.DataFrame({
        "Variable": df.columns,
        "Tipo": df.dtypes.astype(str),
        "Valores Únicos": [
            df[col].nunique()
            for col in df.columns
        ],
        "% Nulos": [
            round(
                df[col].isnull().mean() * 100,
                2
            )
            for col in df.columns
        ]
    })

    st.dataframe(
        info_df,
        use_container_width=True
    )

    # ==========================================
    # VALORES NULOS
    # ==========================================

    st.subheader("Valores Nulos")

    nulos = pd.DataFrame({
        "Variable": df.columns,
        "Valores Nulos": df.isnull().sum(),
        "Porcentaje (%)":
            round(
                df.isnull().sum() / len(df) * 100,
                2
            )
    })

    st.dataframe(
        nulos,
        use_container_width=True
    )

            # ==========================================
    # DUPLICADOS
    # ==========================================

    st.subheader(
        "🔁 Registros Duplicados"
    )

    duplicados = df.duplicated()

    total_duplicados = duplicados.sum()

    st.metric(
        "Cantidad de Duplicados",
        total_duplicados
    )

    if total_duplicados > 0:

        st.dataframe(
            df[duplicados],
            use_container_width=True
        )

    # ==========================================
    # RENAME
    # ==========================================

    st.subheader(
        "✏️ Ejemplo de Renombrado (rename)"
    )

    if len(df.columns) > 0:

        columna_original = df.columns[0]

        df_rename = df.rename(
            columns={
                columna_original:
                f"{columna_original}_renombrada"
            }
        )

        st.write(
            "Columnas después de aplicar rename():"
        )

        st.write(
            df_rename.columns.tolist()
        )

    # ==========================================
    # DATOS ATÍPICOS
    # ==========================================

    st.subheader(
        "📦 Detección de Datos Atípicos"
    )

    columnas_numericas = (
        df.select_dtypes(
            include="number"
        ).columns
    )

    if len(columnas_numericas) > 0:

        resultados_outliers = []

        for col in columnas_numericas:

            Q1 = df[col].quantile(0.25)
            Q3 = df[col].quantile(0.75)

            IQR = Q3 - Q1

            limite_inferior = (
                Q1 - 1.5 * IQR
            )

            limite_superior = (
                Q3 + 1.5 * IQR
            )

            cantidad = (
                (
                    (df[col] < limite_inferior)
                    |
                    (df[col] > limite_superior)
                )
            ).sum()

            resultados_outliers.append(
                [col, cantidad]
            )

        outliers_df = pd.DataFrame(
            resultados_outliers,
            columns=[
                "Variable",
                "Cantidad de Atípicos"
            ]
        )

        st.dataframe(
            outliers_df,
            use_container_width=True
        )

    else:

        st.info(
            "No existen variables numéricas."
        )

    # ==========================================
    # ESTADÍSTICAS DESCRIPTIVAS
    # ==========================================

    st.subheader(
        "Estadísticas Descriptivas"
    )

    st.dataframe(
        df.describe(include="all"),
        use_container_width=True
    )

        # ==========================================
        # RENAME
        # ==========================================

    st.subheader(
            "✏️ Ejemplo de Renombrado (rename)"
        )

    if len(df.columns) > 0:

            columna_original = df.columns[0]

            df_rename = df.rename(
                columns={
                    columna_original:
                    f"{columna_original}_renombrada"
                }
            )

            st.write(
                "Columnas después de aplicar rename():"
            )

            st.write(
                df_rename.columns.tolist()
            )

            # ==========================================
    # DATOS ATÍPICOS
    # ==========================================

    st.subheader(
        "📦 Detección de Datos Atípicos"
    )

    columnas_numericas = (
        df.select_dtypes(
            include="number"
        ).columns
    )

    if len(columnas_numericas) > 0:

        resultados_outliers = []

        for col in columnas_numericas:

            Q1 = df[col].quantile(0.25)
            Q3 = df[col].quantile(0.75)

            IQR = Q3 - Q1

            limite_inferior = (
                Q1 - 1.5 * IQR
            )

            limite_superior = (
                Q3 + 1.5 * IQR
            )

            cantidad = (
                (
                    (df[col] < limite_inferior)
                    |
                    (df[col] > limite_superior)
                )
            ).sum()

            resultados_outliers.append(
                [col, cantidad]
            )

        outliers_df = pd.DataFrame(
            resultados_outliers,
            columns=[
                "Variable",
                "Cantidad de Atípicos"
            ]
        )

        st.dataframe(
            outliers_df,
            use_container_width=True
        )

    else:

        st.info(
            "No existen variables numéricas."
        )

    # ==========================================
    # ESTADÍSTICAS DESCRIPTIVAS
    # ==========================================

    st.subheader(
        "Estadísticas Descriptivas"
    )

    st.dataframe(
        df.describe(include="all"),
        use_container_width=True
    )
    # ==========================================
    # VISUALIZACIONES
    # ==========================================

    with tab4:

     st.header("📊 Visualizaciones")

    variable = st.selectbox(
        "Seleccione una variable para analizar",
        df.columns
    )

    # VARIABLES CATEGÓRICAS
    if not pd.api.types.is_numeric_dtype(df[variable]):

        conteo = (
            df[variable]
            .value_counts()
            .head(15)
            .reset_index()
        )

        conteo.columns = [variable, "Cantidad"]

        st.subheader("📊 Gráfico de Barras")

        fig = px.bar(
            conteo,
            x=variable,
            y="Cantidad",
            title=f"Distribución de {variable}"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.subheader("🥧 Gráfico Circular")

        fig2 = px.pie(
            conteo,
            names=variable,
            values="Cantidad",
            title=f"Proporción de {variable}"
        )

        st.plotly_chart(
            fig2,
            use_container_width=True
        )

    # VARIABLES NUMÉRICAS
    else:

        st.subheader("📈 Histograma")

        fig = px.histogram(
            df,
            x=variable,
            nbins=30,
            title=f"Distribución de {variable}"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.subheader("📦 Diagrama de Caja")

        fig2 = px.box(
            df,
            y=variable,
            title=f"Boxplot de {variable}"
        )

        st.plotly_chart(
            fig2,
            use_container_width=True
        )

    # ==========================================
    # SWEETVIZ
    # ==========================================

    with tab5:

        st.header("🔍 Reporte de Perfilado con Sweetviz")

        if st.button("Generar Reporte Sweetviz"):

            with st.spinner(
                "Generando reporte, espere unos segundos..."
            ):

                reporte = sv.analyze(df)

                with tempfile.NamedTemporaryFile(
                    delete=False,
                    suffix=".html"
                ) as tmp:

                    reporte.show_html(
                        filepath=tmp.name,
                        open_browser=False
                    )

                    with open(
                        tmp.name,
                        "r",
                        encoding="utf-8"
                    ) as f:

                        html = f.read()

                    components.html(
                        html,
                        height=1200,
                        scrolling=True
                    )

    # ==========================================
    # CONCLUSIONES
    # ==========================================

    with tab6:

        st.header("📝 Principales Características")

        st.write(
            f"✅ Total de registros: **{df.shape[0]:,}**"
        )

        st.write(
            f"✅ Total de variables: **{df.shape[1]}**"
        )

        st.write(
            f"✅ Valores nulos totales: "
            f"**{df.isnull().sum().sum()}**"
        )

        st.write("### Variables disponibles")

        st.write(list(df.columns))

        st.markdown("---")

        st.success(
            f"""
            El conjunto de datos contiene
            {df.shape[0]:,} registros y
            {df.shape[1]} variables.

            El análisis exploratorio permitió
            identificar la estructura de los datos,
            tipos de variables, valores faltantes
            y estadísticas descriptivas.

            Se generaron visualizaciones dinámicas
            para comprender mejor la distribución
            de los datos y detectar patrones.

            Además, mediante Sweetviz se obtuvo
            un reporte de perfilado automático que
            facilita la identificación de tendencias,
            correlaciones y características relevantes
            para futuras etapas de minería de datos.
            """
        )