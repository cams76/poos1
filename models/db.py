import mysql.connector
from mysql.connector import Error

def conectar():
    try:
        conn = mysql.connector.connect(
            host='localhost',
            database='poos2025',
            user='poosuser',
            password='12345678',
            port='3306'
            
            #host='localhost',
            #database='poos2025',
            #user='root',
            #password='',
            #port='8889'
        )
        return conn
    except Error as e:
        print(f"Error al conectar a MariaDB: {e}")
        return None

def crear_tablas():
    conn = conectar()
    if conn is None:
        return

    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS estudiantes (
            id INT AUTO_INCREMENT PRIMARY KEY,
            nombre VARCHAR(255) NOT NULL,
            edad INT NOT NULL,
            carrera VARCHAR(255) NOT NULL,
            peso INT NOT NULL,
            talla INT NOT NULL
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS profesores (
            id INT AUTO_INCREMENT PRIMARY KEY,
            nombre VARCHAR(255) NOT NULL,
            edad INT NOT NULL,
            materia VARCHAR(255) NOT NULL
        )
    ''')

    conn.commit()
    cursor.close()
    conn.close()
