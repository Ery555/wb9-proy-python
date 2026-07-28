# database.py
import mysql.connector
from mysql.connector import Error
import streamlit as st

# Utilizamos el decorador @st.cache_resource de Streamlit.
# Esto actúa de forma similar a un "Pool" en Node.js: guarda la conexión en la 
# memoria caché del servidor para no tener que abrir un nuevo socket TCP 
# cada vez que el usuario presiona el botón en la interfaz.
@st.cache_resource
def obtener_conexion():
    """
    Establece y retorna una conexión a la base de datos MySQL local (XAMPP).
    """
    try:
        conexion = mysql.connector.connect(
            host='localhost',
            user='root',
            password='',
            database='tienda',
            port=3306
        )
        
        if conexion.is_connected():
            print("✅ Conexión exitosa a MySQL establecida.")
            return conexion
            
    except Error as e:
        print(f"❌ Error al conectar a MySQL: {e}")
        return None

# Prueba rápida por consola (solo se ejecuta si corres este archivo directamente)
if __name__ == "__main__":
    conn = obtener_conexion()
    if conn:
        print("Estado de la conexión:", conn.is_connected())