import streamlit as st
import pandas as pd

# TÍTULO DEL PROYECTO

st.title("Analisis estadistico de suicidios en Colombia (2015-2024)")

# CARGAR EL DATASET

ruta = 'https://raw.githubusercontent.com/salomecorrea95261-ai/Fundamentos-de-programacion/refs/heads/main/Presuntos_Suicidios._Colombia%2C_2015_a_2024._Cifras_definitivas_20261125.csv'

df = pd.read_csv(ruta)


# 1. REVISIÓN INICIAL DEL DATASET

st.header('1. Revision inicial del dataset')

# Mostrar los nombres originales de las columnas

st.subheader('Columnas originales')
st.write(df.columns)

# Mostrar los valores nulos por columna

st.subheader('Valores nulos por columna')

nulos = df.isnull().sum().reset_index()
nulos.columns = ['Columna', 'Valores nulos']

st.write(nulos)

# Mostrar las dimensiones originales

st.subheader('Dimensiones originales')

filas, columnas = df.shape

c1, c2 = st.columns(2)
c1.metric("Filas", filas)
c2.metric("Columnas", columnas)


# 2. ORGANIZAR LOS NOMBRES DE LAS COLUMNAS

st.header('2. Organizacion de los nombres de las columnas')

# Convertir los nombres a minusculas y reemplazar espacios por guiones bajos

df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')

# Eliminar las tildes de los nombres de las columnas

df.columns = df.columns.str.normalize('NFKD')
df.columns = df.columns.str.replace(r'[\u0300-\u036f]', '', regex=True)

st.subheader('Columnas despues de la organizacion')
st.write(df.columns)


# 3. ELIMINAR COLUMNAS QUE NO SE VAN A UTILIZAR

st.header('3. Eliminacion de columnas')

df.drop(columns=[
    'grupo_de_edad_quinquenal',
    'grupo_de_edad_judicial',
    'manera_de_muerte',
    'circunstancia_del_hecho_detallada'
], inplace=True)

st.subheader('Columnas despues de eliminar')
st.write(df.columns)

# Mostrar las dimensiones despues de eliminar las columnas

st.subheader('Dimensiones despues de eliminar columnas')

filas, columnas = df.shape

c1, c2 = st.columns(2)
c1.metric("Filas", filas)
c2.metric("Columnas", columnas)


# 4. REVISIÓN DE LAS CATEGORÍAS ANTES DE LA LIMPIEZA

st.header('4. Revision de categorias antes de la limpieza')

# Recorrer todas las columnas de texto y mostrar sus categorias

for columna in df.select_dtypes(include='object').columns:

    st.subheader(columna)

    st.write(df[columna].value_counts(dropna=False))


# 5. LIMPIEZA GENERAL DE TODAS LAS COLUMNAS DE TEXTO

st.header('5. Limpieza general de los datos')

# Aplicar la limpieza a todas las columnas que contienen texto

for columna in df.select_dtypes(include='object').columns:

    # Convertir los textos a minusculas y eliminar espacios externos

    df[columna] = df[columna].str.strip().str.lower()

    # Eliminar las tildes

    df[columna] = df[columna].str.normalize('NFKD')
    df[columna] = df[columna].str.replace(r'[\u0300-\u036f]', '', regex=True)

    # Eliminar los puntos

    df[columna] = df[columna].str.replace('.', '', regex=False)

    # Reemplazar los espacios por guiones bajos

    df[columna] = df[columna].str.replace(r'\s+', '_', regex=True)


# 6. CORRECCIÓN DE CATEGORÍAS ESPECÍFICAS

st.header('6. Correccion de categorias')

# Unificar las categorias de mayores y menores de edad

df['grupo_mayor_menor_de_edad'] = df['grupo_mayor_menor_de_edad'].replace({
    'b)_mayores_de_edad_(>18_anos)': 'b)_mayor_de_edad_(>18_anos)',
    'a)_menores_de_edad_(<18_anos)': 'a)_menor_de_edad_(<18_anos)'
})


# ESTADO CIVIL
# Unificar las categorías que tienen diferencias de espacios en los paréntesis

df['estado_civil'] = df['estado_civil'].str.replace(
    r'_*\(_*a\)', '(a)', regex=True
)


# PERTENENCIA GRUPAL
# Unificar diferencias entre singular y plural

df['pertenencia_grupal'] = df['pertenencia_grupal'].replace({

    'maestro_-_educador': 'maestro/educador',
    'maestro_/_educador': 'maestro/educador',

    'comunidad_lgbt': 'comunidad_lgbti',
    'sector_social_lgbt_(osigd)': 'comunidad_lgbti',
    'personas_con_orientacion_sexual_diversa_(lgtbi)': 'comunidad_lgbti',
    'sector_social_lgbt': 'comunidad_lgbti',

    'recicladores': 'reciclador',

    'personas_que_ejercen_actividades_politicas':
    'persona_que_ejerce_actividades_politicas',

    'ejercicio_de_actividades_relacionadas_con_la_salud_en_zonas_de_conflicto':
    'persona_que_ejerce_actividades_relacionadas_con_la_salud_en_zonas_de_conflicto',

    'personas_que_ejercen_actividades_relacionadas_con_la_salud_en_zonas_de_conflicto':
    'persona_que_ejerce_actividades_relacionadas_con_la_salud_en_zonas_de_conflicto',

    'persona_adicta_a_una_droga_natural_o_sintetica':
    'consumidores_de_sustancias_psicoactivas',

    'persona_privada_de_la_libertad': 'presos_o_detenidos',
    'reclusos': 'presos_o_detenidos',

    'persona_en_situacion_de_prostitucion':
    'ejercicio_del_trabajo_sexual',

    'personas_en_situacion_de_prostitucion':
    'ejercicio_del_trabajo_sexual',

    'trabajadora_sexual': 'ejercicio_del_trabajo_sexual',

    'funcionarios_judiciales': 'ejercicio_de_actividades_judiciales',

    'indigentes': 'habitante_de_la_calle',

    'persona_habitante_de_la_calle': 'habitante_de_la_calle',

    'habitante_de_calle': 'habitante_de_la_calle',

    'persona_en_situacion_de_calle': 'habitante_de_la_calle',

    'persona_en_situacion_de_la_calle': 'habitante_de_la_calle',

    'habitantes_de_la_calle': 'habitante_de_la_calle',

    'maestro-educador': 'maestro/educador',

    'maestro_/_educador': 'maestro/educador',

    'religiosos': 'religioso',

    'ejercicio_de_actividades_politicas':
    'persona_que_ejerce_actividades_politicas',

    'personas_que_ejercen_actividades_politicas':
    'persona_que_ejerce_actividades_politicas',

    'ejercicio_de_actividades_relacionadas_con_la_salud_en_zonas_de_conflicto':
    'persona_que_ejerce_actividades_relacionadas_con_la_salud_en_zonas_de_conflicto',

    'personas_que_ejercen_actividades_relacionadas_con_la_salud_en_zonas_de_conflicto':
    'persona_que_ejerce_actividades_relacionadas_con_la_salud_en_zonas_de_conflicto',

    'personas_que_ejercen_actividades_de_periodismo':
    'persona_que_ejerce_actividades_de_periodismo',

    'recicladores': 'reciclador',

    'personas_con_capacidades_diferentes':
    'persona_con_capacidades_diferentes',

    'persona_adicta_a_una_droga_natural_o_sintetica': 'consumidores_de_sustancias_psicoactivas_(drogas,_alcohol,_etc)',

    'persona_en_condicion_de_desplazamiento': 'personas_en_situacion_de_desplazamiento',
    'desplazados_(as)': 'personas_en_situacion_de_desplazamiento'
})


# RANGO DE HORA DEL HECHO
# Eliminar los paréntesis para unificar los rangos horarios

df['rango_de_hora_del_hecho_x_3_horas'] = df['rango_de_hora_del_hecho_x_3_horas'].str.replace(
    r'^\(?(\d{2}:\d{2}_a_\d{2}:\d{2})\)?$', r'\1', regex=True
)


# MUNICIPIO Y DEPARTAMENTO DEL HECHO
# Unificar Bogotá y Bogotá DC

df['municipio_del_hecho_dane'] = df['municipio_del_hecho_dane'].str.replace(
    r'^bogota,?_?dc$', 'bogota', regex=True
)

df['departamento_del_hecho_dane'] = df['departamento_del_hecho_dane'].str.replace(
    r'^bogota,?_?dc$', 'bogota', regex=True
)


# ESCENARIO DEL HECHO
# Eliminar diferencias de espacios después de las comas

df['escenario_del_hecho'] = df['escenario_del_hecho'].str.replace(
    r',_+', ',', regex=True
)
df['escenario_del_hecho'] = df['escenario_del_hecho'].replace({

    'establecimiento_comercial_(plaza_de_mercado,galeria)':
    'establecimiento_comercial_(tienda,centro_comercial,almacen,plaza_de_mercado)',

    'establecimiento_comercial_(tienda,centro_comercial,almacen)':
    'establecimiento_comercial_(tienda,centro_comercial,almacen,plaza_de_mercado)'

})

# ZONA DEL HECHO
# Unificar el espacio antes del paréntesis en centro poblado

df['zona_del_hecho'] = df['zona_del_hecho'].str.replace(
    'centro_poblado(', 'centro_poblado_(', regex=False
)


# MECANISMO CAUSAL DE LA LESIÓN FATAL
# Unificar diferencias de escritura

df['mecanismo_causal_de_la_lesion_fatal'] = df[
    'mecanismo_causal_de_la_lesion_fatal'
].replace({

    'cortopunzante': 'corto_punzante',

    'cortocontundente': 'corto_contundente',

    'agente_o_mecanismo_explosivo': 'agente_o_mecanismos_explosivo',

    'agentes_y_mecanismo_explosivo': 'agente_o_mecanismos_explosivo',

    'mecanismo_o_agente_explosivo': 'agente_o_mecanismos_explosivo'
})


# RAZÓN DEL SUICIDIO
# Unificar diferencias de escritura

df['razon_del_suicidio'] = df['razon_del_suicidio'].replace({

    'accesos_a_armas_de_fuego': 'acceso_a_armas_de_fuego',

    'conflicto_con_pareja_o_ex_pareja':
    'conflicto_con_pareja_o_ex-pareja',

    'abuso_de_sustancia_y_alcohol':
    'abuso_de_sustancias_y_alcohol',

    'enfermedad_mental': 'enfermedad_fisica_o_mental',
    'enfermedad_fisica': 'enfermedad_fisica_o_mental',

    'escolares_/_educativas': 'escolares_-_educativas'
})


# PUEBLO INDÍGENA
# Corregir la diferencia de escritura entre Senu y Zenu

df['pueblo_indigena'] = df['pueblo_indigena'].replace({
    'senu': 'zenu',
    'pasto': 'pastos',
    'wanano': 'guanano',
    'kamtsa': 'kamentsa',
    'cogui': 'kogui',
    'guambiano': 'misak',
    'nasa_paez': 'nasa',
    'coconuco': 'kokonuko',
    'uwa-tunebo': 'uwa',
    'sukiani': 'sikuani',
    'guayabero': 'jiw',
    'coyaima': 'pijao',
    'natagaima': 'pijao'
})

# 7. REVISIÓN DE LAS CATEGORÍAS DESPUÉS DE LAS CORRECCIONES

st.header('7. Revision de categorias despues de las correcciones')

for columna in df.select_dtypes(include='object').columns:

    st.subheader(columna)

    st.write(df[columna].value_counts(dropna=False))


# Revisar específicamente pertenencia grupal

st.subheader('Revision de pertenencia grupal')

st.write(df['pertenencia_grupal'].value_counts(dropna=False))




# 7. REVISIÓN DE LAS CATEGORÍAS DESPUÉS DE LA LIMPIEZA

st.header('7. Revision de categorias despues de la limpieza')

# Mostrar las categorias finales de todas las columnas de texto

for columna in df.select_dtypes(include='object').columns:

    st.subheader(columna)

    st.write(df[columna].value_counts(dropna=False))


# 8. COMPROBACIÓN FINAL DEL DATASET

st.header('8. Comprobacion final del dataset')

# Mostrar las dimensiones finales

st.subheader('Dimensiones finales')

filas, columnas = df.shape

c1, c2 = st.columns(2)
c1.metric("Filas", filas)
c2.metric("Columnas", columnas)

# Mostrar los valores nulos finales

st.subheader('Valores nulos finales')
st.write(df.isnull().sum())

# Mostrar la cantidad de registros finales

st.subheader('Cantidad de registros')
st.write(len(df))

df.to_csv("base_datos_limpia.csv", index=False)
