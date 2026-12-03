
import streamlit as st
import pandas as pd
import plotly.express as px
import requests

# --------------------------------------------------
# CONFIGURACIÓN
# --------------------------------------------------

st.set_page_config(
    page_title="Presuntos suicidios en Colombia",
    page_icon="📊",
    layout="wide"
)

# PALETA MORADA

NEGRO = "#121116"
CARBON = "#211D26"
GRIS = "#302A38"
MORADO = "#49315F"
VIOLETA = "#7955A3"
LILA = "#A98ACB"
BLANCO = "#F3F0F7"
TEXTO_SECUNDARIO = "#BDB5C8"

# --------------------------------------------------
# ESTILOS
# --------------------------------------------------

st.markdown("""
<style>

    .stApp {
        background-color: #121116;
        color: #F3F0F7;
    }

    h1, h2, h3 {
        color: #A98ACB !important;
    }

    p, label {
        color: #F3F0F7;
    }

    [data-testid="stSidebar"] {
        background-color: #211D26;
        border-right: 2px solid #49315F;
    }

    [data-testid="stMetric"] {
        background: linear-gradient(
            135deg,
            #211D26,
            #302A38
        );
        padding: 20px;
        border-radius: 12px;
        border-left: 5px solid #7955A3;
        box-shadow: 0 4px 12px #00000050;
    }

    [data-testid="stMetricLabel"] {
        color: #A98ACB !important;
        font-weight: bold;
    }

    [data-testid="stMetricValue"] {
        color: #FFFFFF !important;
    }

    div.stButton > button {
        background-color: #49315F;
        color: white;
        border: 1px solid #7955A3;
        border-radius: 10px;
        font-weight: bold;
        padding: 12px;
        transition: 0.3s;
    }

    div.stButton > button:hover {
        background-color: #7955A3;
        color: white;
        border: 1px solid #A98ACB;
    }

    [data-testid="stDataFrame"] {
        border: 1px solid #49315F;
        border-radius: 10px;
    }

    [data-testid="stSelectbox"] {
        background-color: #211D26;
    }

    hr {
        border-color: #49315F;
    }

    .descripcion {
        color: #BDB5C8;
        font-size: 16px;
    }

    .tarjeta-informativa {
        background: linear-gradient(
            135deg,
            #211D26,
            #302A38
        );
        border: 1px solid #49315F;
        border-left: 6px solid #7955A3;
        border-radius: 12px;
        padding: 22px 26px;
        margin-top: 10px;
        margin-bottom: 28px;
        box-shadow: 0 4px 12px #00000040;
    }

    .tarjeta-informativa h4 {
        color: #A98ACB;
        font-size: 19px;
        margin-top: 0;
        margin-bottom: 12px;
    }

    .tarjeta-informativa p {
        color: #F3F0F7;
        font-size: 15px;
        line-height: 1.7;
        margin-bottom: 0;
    }

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# CARGAR DATOS
# --------------------------------------------------

ruta = (
    "https://raw.githubusercontent.com/"
    "salomecorrea95261-ai/Proyecto-sobre-suicidios-/"
    "refs/heads/main/base_datos_limpia.csv"
)

df = pd.read_csv(ruta)


# --------------------------------------------------
# FUNCIONES PARA CARGAR LOS MAPAS
# --------------------------------------------------

@st.cache_data
def cargar_geojson(url):

    respuesta = requests.get(
        url,
        timeout=30
    )

    respuesta.raise_for_status()

    return respuesta.json()


# --------------------------------------------------
# ENCABEZADO
# --------------------------------------------------

st.title(
    "📊 Análisis estadístico de los presuntos suicidios en Colombia (2015–2024)"
)

st.markdown(
    '<p class="subtitulo-principal">'
    'Exploración de patrones temporales, demográficos y territoriales '
    'a partir de los registros del Instituto Nacional de Medicina Legal '
    'y Ciencias Forenses.'
    '</p>',
    unsafe_allow_html=True
)

st.markdown("""
<div class="introduccion-item">
    <span class="introduccion-icono">📌</span>
    Este proyecto presenta un análisis estadístico de los presuntos
    suicidios registrados en Colombia entre 2015 y 2024, a partir de
    la información proporcionada por el Instituto Nacional de
    Medicina Legal y Ciencias Forenses.
</div>

<div class="introduccion-item">
    <span class="introduccion-icono">🔎</span>
    Mediante procesos de limpieza, organización y visualización de
    datos, se busca identificar patrones temporales, demográficos y
    geográficos, así como explorar las características registradas
    de los hechos.
</div>

<div class="introduccion-item">
    <span class="introduccion-icono">🎯</span>
    El propósito es facilitar la comprensión de la información y
    aportar elementos para la reflexión sobre esta problemática de
    salud pública, teniendo en cuenta el carácter presuntivo de los
    registros y las limitaciones de la fuente.
</div>
""", unsafe_allow_html=True)

st.divider()


# --------------------------------------------------
# FILTROS LATERALES
# --------------------------------------------------

st.sidebar.title("🔎 Filtros de búsqueda")

st.sidebar.markdown(
    "Selecciona los criterios para consultar los registros."
)

df_filtrado = df.copy()

filtros = {
    "departamento_del_hecho_dane": "📍 Departamento",
    "municipio_del_hecho_dane": "🏙️ Municipio",
    "sexo_de_la_victima": "👤 Sexo",
    "grupo_mayor_menor_de_edad": "📂 Grupo de edad",
    "estado_civil": "📋 Estado civil",
    "zona_del_hecho": "🌎 Zona del hecho",
    "pertenencia_grupal": "👥 Pertenencia grupal"
}

# Detectar la columna del año

columna_ano = None

for columna in df.columns:

    if columna in ["ano", "anio", "ano_del_hecho", "year"]:
        columna_ano = columna
        break

if columna_ano is not None:

    filtros = {
        columna_ano: "📅 Año",
        **filtros
    }

# Crear filtros disponibles

for columna, nombre in filtros.items():

    if columna in df.columns:

        categorias = ["Todos"] + sorted(
            df[columna].dropna().astype(str).unique().tolist()
        )

        seleccion = st.sidebar.selectbox(
            nombre,
            categorias
        )

        if seleccion != "Todos":

            df_filtrado = df_filtrado[
                df_filtrado[columna].astype(str) == seleccion
            ]

st.sidebar.divider()

st.sidebar.caption(
    "Los criterios seleccionados se aplican al realizar la consulta."
)


# --------------------------------------------------
# RESUMEN GENERAL
# --------------------------------------------------

st.subheader("📌 Resumen general")

col1, col2, col3 = st.columns(3)

with col1:

    st.metric(
        "📋 Total de registros",
        f"{len(df_filtrado):,}"
    )

with col2:

    st.metric(
        "📍 Departamentos",
        df_filtrado["departamento_del_hecho_dane"].nunique()
    )

with col3:

    st.metric(
        "📂 Variables analizadas",
        len(df_filtrado.columns)
    )

st.divider()


# --------------------------------------------------
# ESTILO GENERAL DE LAS GRÁFICAS
# --------------------------------------------------

def estilo_grafica(fig):

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#121116",
        plot_bgcolor="#211D26",
        font=dict(
            color="#F3F0F7",
            size=13
        ),
        title_font=dict(
            color="#A98ACB",
            size=17
        ),
        legend=dict(
            font=dict(
                color="#F3F0F7",
                size=13
            ),
            title_font=dict(
                color="#A98ACB"
            )
        )
    )

    return fig


# --------------------------------------------------
# FUNCIÓN PARA LOS GRÁFICOS DE ANÁLISIS DEL HECHO
# --------------------------------------------------

def crear_grafica_barras(dataframe, columna, nombre):

    if dataframe.empty:

        st.info(
            "No hay registros para mostrar con los filtros seleccionados."
        )

    else:

        datos = (
            dataframe[columna]
            .fillna("Sin información")
            .astype(str)
            .str.strip()
        )

        datos = datos.replace("", "Sin información")

        frecuencias = (
            datos.value_counts()
            .reset_index()
        )

        frecuencias.columns = [
            nombre,
            "Registros"
        ]

        frecuencias["Porcentaje"] = (
            frecuencias["Registros"] / len(dataframe) * 100
        ).round(2)

        fig = px.bar(
            frecuencias,
            x="Registros",
            y=nombre,
            orientation="h",
            text="Registros",
            color_discrete_sequence=["#7955A3"],
            hover_data={
                "Registros": True,
                "Porcentaje": ":.2f"
            },
            labels={
                "Registros": "Cantidad de registros",
                nombre: nombre,
                "Porcentaje": "Porcentaje (%)"
            }
        )

        fig.update_traces(
            textposition="outside"
        )

        fig.update_layout(
            yaxis={
                "categoryorder": "total ascending"
            }
        )

        fig = estilo_grafica(fig)

        st.plotly_chart(
            fig,
            use_container_width=True
        )


# --------------------------------------------------
# ANÁLISIS ESTADÍSTICO
# --------------------------------------------------

st.subheader("📊 Análisis estadístico")

tab1, tab2, tab3, tab4 = st.tabs([
    "📈 Análisis temporal",
    "👥 Características demográficas",
    "📍 Distribución geográfica",
    "📊 Análisis del hecho"
])

# COLORES DE LAS GRÁFICAS

colores = [
    "#7955A3",
    "#A98ACB",
    "#49315F",
    "#68418A",
    "#D5C5E8"
]


# --------------------------------------------------
# PESTAÑA 1: ANÁLISIS TEMPORAL
# --------------------------------------------------

with tab1:

    st.markdown("""
    <div class="tarjeta-informativa">
        <h4>📈 Comportamiento de los registros a través del tiempo</h4>
        <p>
        Esta sección permite observar el comportamiento de los presuntos
        suicidios registrados en Colombia entre 2015 y 2024, identificando
        las variaciones en el número de registros a lo largo del tiempo.
        Su análisis facilita reconocer los años en los que se presentaron
        mayores o menores cifras y explorar cómo ha evolucionado esta
        problemática durante el periodo estudiado.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("#### 📅 Registros por año")

    datos_ano = (
        df_filtrado.groupby("ano_del_hecho")
        .size()
        .reset_index(name="Registros")
        .sort_values("ano_del_hecho")
    )

    grafica_ano = px.line(
        datos_ano,
        x="ano_del_hecho",
        y="Registros",
        markers=True,
        color_discrete_sequence=["#A98ACB"],
        labels={
            "ano_del_hecho": "Año",
            "Registros": "Cantidad de registros"
        }
    )

    grafica_ano.update_traces(
        line=dict(width=3),
        marker=dict(size=9)
    )

    grafica_ano = estilo_grafica(grafica_ano)

    st.plotly_chart(
        grafica_ano,
        use_container_width=True
    )


# --------------------------------------------------
# PESTAÑA 2: CARACTERÍSTICAS DEMOGRÁFICAS
# --------------------------------------------------

with tab2:

    st.markdown("""
    <div class="tarjeta-informativa">
        <h4>📈 Comportamiento de los registros a través del tiempo</h4>
        <p>
        Esta sección permite observar el comportamiento de los presuntos
        suicidios registrados en Colombia entre 2015 y 2024, identificando
        las variaciones en el número de registros a lo largo del tiempo.
        Su análisis facilita reconocer los años en los que se presentaron
        mayores o menores cifras y explorar cómo ha evolucionado esta
        problemática durante el periodo estudiado.
        </p>
    </div>
    """, unsafe_allow_html=True)


    col1, col2 = st.columns(2)

    # GRÁFICA DE SEXO

    with col1:

        st.markdown("#### 👤 Registros por sexo")

        datos_sexo = (
            df_filtrado["sexo_de_la_victima"]
            .fillna("Sin información")
            .value_counts()
            .reset_index()
        )

        datos_sexo.columns = ["Sexo", "Registros"]

        grafica_sexo = px.pie(
            datos_sexo,
            names="Sexo",
            values="Registros",
            hole=0.45,
            color_discrete_sequence=colores
        )

        grafica_sexo.update_traces(
            textfont=dict(
                color="#FFFFFF",
                size=13
            )
        )

        grafica_sexo = estilo_grafica(grafica_sexo)

        st.plotly_chart(
            grafica_sexo,
            use_container_width=True
        )

    # GRÁFICA DE GRUPO DE EDAD

    with col2:

        st.markdown("#### 👥 Registros por grupo de edad")

        datos_edad = (
            df_filtrado["grupo_mayor_menor_de_edad"]
            .fillna("Sin información")
            .value_counts()
            .reset_index()
        )

        datos_edad.columns = ["Grupo de edad", "Registros"]

        grafica_edad = px.bar(
            datos_edad,
            x="Grupo de edad",
            y="Registros",
            color="Grupo de edad",
            color_discrete_sequence=colores,
            text="Registros"
        )

        grafica_edad.update_traces(
            textposition="outside"
        )

        grafica_edad = estilo_grafica(grafica_edad)

        st.plotly_chart(
            grafica_edad,
            use_container_width=True
        )


# --------------------------------------------------
# PESTAÑA 3: DISTRIBUCIÓN GEOGRÁFICA
# --------------------------------------------------

with tab3:

    st.markdown("""
    <div class="tarjeta-informativa">
        <h4>📍 Distribución territorial de los registros</h4>
        <p>
        Esta sección presenta la distribución territorial de los registros
        en Colombia, permitiendo comparar las cifras entre departamentos
        y explorar su comportamiento a nivel municipal. Mediante gráficos
        y representaciones cartográficas, es posible reconocer cómo se
        distribuyen geográficamente los registros e identificar las
        diferencias territoriales presentes en la información.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # GRÁFICA DE DEPARTAMENTOS

    st.markdown("#### 📍 Diez departamentos con más registros")

    datos_departamento = (
        df_filtrado["departamento_del_hecho_dane"]
        .fillna("Sin información")
        .value_counts()
        .head(10)
        .reset_index()
    )

    datos_departamento.columns = [
        "Departamento",
        "Registros"
    ]

    grafica_departamento = px.bar(
        datos_departamento,
        x="Registros",
        y="Departamento",
        orientation="h",
        color="Registros",
        color_continuous_scale=[
            "#302A38",
            "#49315F",
            "#A98ACB"
        ],
        text="Registros"
    )

    grafica_departamento.update_layout(
        yaxis={"categoryorder": "total ascending"}
    )

    grafica_departamento = estilo_grafica(
        grafica_departamento
    )

    st.plotly_chart(
        grafica_departamento,
        use_container_width=True
    )

    st.divider()

    # GRÁFICA DE ZONA

    st.markdown("#### 🌎 Registros por zona")

    datos_zona = (
        df_filtrado["zona_del_hecho"]
        .fillna("Sin información")
        .value_counts()
        .reset_index()
    )

    datos_zona.columns = ["Zona", "Registros"]

    grafica_zona = px.pie(
        datos_zona,
        names="Zona",
        values="Registros",
        hole=0.35,
        color_discrete_sequence=colores
    )

    grafica_zona.update_traces(
        textposition="inside",
        textinfo="percent+label",
        textfont=dict(
            color="#FFFFFF",
            size=13
        ),
        insidetextorientation="auto"
    )

    grafica_zona.update_layout(
        height=600,
        showlegend=True,
        legend=dict(
            orientation="v",
            yanchor="middle",
            y=0.5,
            xanchor="left",
            x=1.02,
            font=dict(
                color="#FFFFFF",
                size=13
            )
        ),
        margin=dict(
            l=40,
            r=180,
            t=30,
            b=30
        )
    )

    grafica_zona = estilo_grafica(grafica_zona)

    st.plotly_chart(
        grafica_zona,
        use_container_width=True
    )

    st.divider()

    # --------------------------------------------------
    # MAPA DE COLOMBIA POR DEPARTAMENTOS
    # --------------------------------------------------

    st.markdown("#### 🗺️ Mapa de Colombia por departamentos")

    st.markdown(
        "La intensidad del color representa la cantidad "
        "de registros en cada departamento."
    )

    url_departamentos = (
        "https://raw.githubusercontent.com/ytolosa/"
        "mapas-colombia/main/output/geojson/"
        "col_departamentos_inset_nacional.geojson"
    )

    try:

        # Cargar mapa de departamentos

        geojson_departamentos = cargar_geojson(
            url_departamentos
        )

        # Preparar códigos de la base de datos

        datos_codigos_departamento = df_filtrado.copy()

        datos_codigos_departamento["codigo_mapa"] = (
            pd.to_numeric(
                datos_codigos_departamento[
                    "codigo_dane_departamento"
                ],
                errors="coerce"
            )
            .astype("Int64")
            .astype(str)
            .str.zfill(2)
        )

        conteo_departamentos = (
            datos_codigos_departamento["codigo_mapa"]
            .value_counts()
            .to_dict()
        )

        # Preparar información del mapa

        lista_departamentos = []

        for elemento in geojson_departamentos["features"]:

            propiedades = elemento["properties"]

            codigo = str(
                propiedades["divipola_dep"]
            ).zfill(2)

            lista_departamentos.append({
                "Código": codigo,
                "Departamento": propiedades["dpto_nombre"],
                "Registros": conteo_departamentos.get(
                    codigo,
                    0
                )
            })

        mapa_departamentos = pd.DataFrame(
            lista_departamentos
        )

        # Crear mapa nacional

        mapa_nacional = px.choropleth(
            mapa_departamentos,
            geojson=geojson_departamentos,
            locations="Código",
            featureidkey="properties.divipola_dep",
            color="Registros",
            hover_name="Departamento",
            hover_data={
                "Código": True,
                "Registros": True
            },
            color_continuous_scale=[
                "#211D26",
                "#49315F",
                "#7955A3",
                "#A98ACB"
            ],
            labels={
                "Registros": "Cantidad de registros"
            }
        )

        mapa_nacional.update_geos(
            fitbounds="locations",
            visible=False,
            bgcolor="#121116"
        )

        mapa_nacional.update_layout(
            height=650,
            paper_bgcolor="#121116",
            plot_bgcolor="#121116",
            font=dict(color="#F3F0F7"),
            margin=dict(
                l=0,
                r=0,
                t=20,
                b=20
            )
        )

        st.plotly_chart(
            mapa_nacional,
            use_container_width=True
        )

        st.divider()

        # --------------------------------------------------
        # MAPA DE MUNICIPIOS
        # --------------------------------------------------

        st.markdown("#### 🏙️ Explorar municipios")

        st.write(
            "Selecciona un departamento para observar "
            "la distribución de sus municipios."
        )

        departamentos_disponibles = sorted(
            mapa_departamentos["Departamento"].tolist()
        )

        departamento_mapa = st.selectbox(
            "Seleccionar departamento",
            ["Selecciona un departamento"]
            + departamentos_disponibles
        )

        if departamento_mapa != "Selecciona un departamento":

            # Cargar mapa de municipios

            url_municipios = (
                "https://raw.githubusercontent.com/ytolosa/"
                "mapas-colombia/main/output/geojson/"
                "col_municipios_inset_nacional.geojson"
            )

            geojson_municipios = cargar_geojson(
                url_municipios
            )

            # Obtener código del departamento elegido

            codigo_departamento = mapa_departamentos.loc[
                mapa_departamentos["Departamento"]
                == departamento_mapa,
                "Código"
            ].iloc[0]

            # Seleccionar municipios del departamento

            elementos_municipios = []

            for elemento in geojson_municipios["features"]:

                propiedades = elemento["properties"]

                codigo_del_mapa = str(
                    propiedades["divipola_dep"]
                ).zfill(2)

                if codigo_del_mapa == codigo_departamento:

                    elementos_municipios.append(elemento)

            geojson_municipio_departamento = {
                "type": "FeatureCollection",
                "features": elementos_municipios
            }

            # Preparar códigos municipales de la base

            datos_codigos_municipio = df_filtrado.copy()

            datos_codigos_municipio["codigo_mapa"] = (
                pd.to_numeric(
                    datos_codigos_municipio[
                        "codigo_dane_municipio"
                    ],
                    errors="coerce"
                )
                .astype("Int64")
                .astype(str)
                .str.zfill(5)
            )

            conteo_municipios = (
                datos_codigos_municipio["codigo_mapa"]
                .value_counts()
                .to_dict()
            )

            # Preparar información de municipios

            lista_municipios = []

            for elemento in elementos_municipios:

                propiedades = elemento["properties"]

                codigo = str(
                    propiedades["divipola_mun"]
                ).zfill(5)

                lista_municipios.append({
                    "Código": codigo,
                    "Municipio": propiedades["mpio_nombre"],
                    "Registros": conteo_municipios.get(
                        codigo,
                        0
                    )
                })

            mapa_municipios = pd.DataFrame(
                lista_municipios
            )

            # Verificar que existan municipios

            if len(mapa_municipios) > 0:

                # Crear mapa municipal

                grafica_municipios = px.choropleth(
                    mapa_municipios,
                    geojson=geojson_municipio_departamento,
                    locations="Código",
                    featureidkey="properties.divipola_mun",
                    color="Registros",
                    hover_name="Municipio",
                    hover_data={
                        "Código": True,
                        "Registros": True
                    },
                    color_continuous_scale=[
                        "#211D26",
                        "#49315F",
                        "#7955A3",
                        "#A98ACB"
                    ],
                    labels={
                        "Registros": "Cantidad de registros"
                    }
                )

                grafica_municipios.update_geos(
                    fitbounds="locations",
                    visible=False,
                    bgcolor="#121116"
                )

                grafica_municipios.update_layout(
                    height=650,
                    paper_bgcolor="#121116",
                    plot_bgcolor="#121116",
                    font=dict(color="#F3F0F7"),
                    margin=dict(
                        l=0,
                        r=0,
                        t=20,
                        b=20
                    )
                )

                st.plotly_chart(
                    grafica_municipios,
                    use_container_width=True
                )

                st.metric(
                    "📋 Total de registros en el departamento",
                    f"{mapa_municipios['Registros'].sum():,}"
                )

            else:

                st.warning(
                    "No se encontraron municipios para "
                    "el departamento seleccionado."
                )

        else:

            st.info(
                "Selecciona un departamento para visualizar "
                "sus municipios."
            )

        st.caption(
            "Cartografía basada en el Marco Geoestadístico "
            "Nacional 2025 del DANE. "
            "Simplificación: ytolosa/mapas-colombia, CC BY 4.0."
        )

    except Exception as error:

        st.error(
            "No fue posible cargar el mapa. "
            "Revisa tu conexión a internet e inténtalo nuevamente."
        )

        st.caption(str(error))


# --------------------------------------------------
# PESTAÑA 4: ANÁLISIS DEL HECHO
# --------------------------------------------------

with tab4:

    st.markdown("""
    <div class="tarjeta-informativa">
        <h4>🔎 Características registradas de los hechos</h4>
        <p>
        En esta sección se exploran las características consignadas en
        los registros relacionadas con los mecanismos causales de la
        lesión fatal, los escenarios donde ocurrieron los hechos y las
        razones registradas. El análisis conjunto de estas variables
        permite conocer cómo se encuentra organizada esta información
        y reconocer cuáles son las categorías con mayor presencia en
        la base de datos.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("#### 📊 Análisis del hecho")

    st.markdown(
        '<p class="descripcion">'
        'Exploración de los registros según el mecanismo causal, '
        'el escenario y la razón consignada en la base de datos.'
        '</p>',
        unsafe_allow_html=True
    )

    st.divider()

    # GRÁFICA DE MECANISMO CAUSAL

    st.markdown(
        "#### Registros según mecanismo causal de la lesión fatal"
    )

    crear_grafica_barras(
        df_filtrado,
        "mecanismo_causal_de_la_lesion_fatal",
        "Mecanismo causal"
    )

    st.divider()

    # GRÁFICA DE ESCENARIO

    st.markdown(
        "#### Registros según escenario del hecho"
    )

    crear_grafica_barras(
        df_filtrado,
        "escenario_del_hecho",
        "Escenario"
    )

    st.divider()

    # GRÁFICA DE RAZÓN

    st.markdown(
        "#### Registros según razón del suicidio"
    )

    crear_grafica_barras(
        df_filtrado,
        "razon_del_suicidio",
        "Razón registrada"
    )


# --------------------------------------------------
# CONSULTAR BASE DE DATOS
# --------------------------------------------------

if "consulta_realizada" not in st.session_state:

    st.session_state["consulta_realizada"] = False

col1, col2, col3 = st.columns([1, 2, 1])

with col2:

    if st.session_state["consulta_realizada"]:

        if st.button(
            "✖ Ocultar resultados",
            use_container_width=True
        ):

            st.session_state["consulta_realizada"] = False
            st.rerun()

    else:

        if st.button(
            "🔍 Consultar base de datos",
            use_container_width=True
        ):

            st.session_state["df_consultado"] = df_filtrado.copy()
            st.session_state["consulta_realizada"] = True
            st.rerun()


# --------------------------------------------------
# MOSTRAR RESULTADOS
# --------------------------------------------------

if st.session_state["consulta_realizada"]:

    df_resultados = st.session_state["df_consultado"]

    st.divider()

    st.subheader("📋 Resultados de la consulta")

    st.write(
        f"Registros encontrados: **{len(df_resultados):,}**"
    )

    if len(df_resultados) > 0:

        st.dataframe(
            df_resultados,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.warning(
            "No se encontraron registros con los filtros seleccionados."
        )
