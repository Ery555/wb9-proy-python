# app.py
import streamlit as st
import pandas as pd
import mysql.connector
from database import obtener_conexion

# 1. CONFIGURACIÓN VISUAL DE LA PÁGINA
st.set_page_config(page_title="Consola SQL - Python", layout="wide")

st.title("Consola de Consultas SQL")
# Etiqueta de entorno y usuario (usando Markdown)
st.markdown("👤 **Usuario:** `root` | 🐍 **Entorno:** Python (Streamlit + Pandas)")

# 2. FORMULARIO DE CONSULTA
consulta_sql = st.text_area(
    "Ingresa tu sentencia SQL:", 
    height=150, 
    placeholder="Ejemplo: SELECT * FROM productos;"
)

# 3. EJECUCIÓN AL PRESIONAR EL BOTÓN
if st.button("Ejecutar Consulta Python", type="primary"):
    
    if consulta_sql.strip(): # Validar que no esté vacío
        # Llamamos a nuestra función de conexión (en caché)
        conn = obtener_conexion()
        
        if conn and conn.is_connected():
            try:
                # El cursor es el objeto que viaja a la BD, ejecuta la consulta y trae la respuesta
                cursor = conn.cursor()
                cursor.execute(consulta_sql)

                # 4. LÓGICA DE DETECCIÓN: SELECT vs DML/DDL
                # cursor.description contiene los metadatos de las columnas. 
                # Si está vacío (None), significa que la consulta no devuelve tablas (ej. INSERT).
                if cursor.description:
                    # Es una consulta de lectura (SELECT)
                    resultados = cursor.fetchall()
                    columnas = cursor.column_names
                    
                    # Transformamos los datos crudos en un DataFrame de Pandas
                    df = pd.DataFrame(resultados, columns=columnas)
                    
                    st.subheader(f"Resultados ({len(df)} filas encontradas)")
                    # st.dataframe dibuja una tabla HTML interactiva (con scroll y ordenamiento)
                    st.dataframe(df, use_container_width=True)
                
                else:
                    # Es un comando de escritura (INSERT, UPDATE, DELETE)
                    # CRÍTICO en Python: Guardar los cambios físicamente en el disco
                    conn.commit()
                    st.success(f"Consulta ejecutada correctamente. Filas afectadas: {cursor.rowcount}")

                # Siempre cerrar el cursor tras usarlo para liberar memoria
                cursor.close()

            except mysql.connector.Error as err:
                # Si MySQL rechaza la sintaxis, Streamlit pinta un cuadro rojo con el error
                st.error(f"Error en MySQL: {err.msg}")
        else:
            st.error("❌ No se pudo establecer conexión con la base de datos.")
    else:
        st.warning("⚠️ Por favor, ingresa una sentencia SQL antes de ejecutar.")