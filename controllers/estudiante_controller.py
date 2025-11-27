from models.db import conectar
from models.estudiante import Estudiante

def crear_estudiante(est: Estudiante):
    conn = conectar()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO estudiantes (nombre, edad, carrera, peso, talla) VALUES (%s, %s, %s,%s,%s)",
        (est.nombre, est.edad, est.carrera, est.peso, est.talla)
    )
    conn.commit()
    est.id = cur.lastrowid
    cur.close() 
    conn.close()
    return est.id

def obtener_estudiantes():
    conn = conectar()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT * FROM estudiantes")
    rows = cur.fetchall()
    cur.close(); conn.close()
    return [Estudiante(r["id"], r["nombre"], r["edad"], r["carrera"],r["peso"],r["talla"]) for r in rows]

def buscar_estudiante_por_nombre(nombre):
    conn = conectar()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT * FROM estudiantes WHERE nombre=%s", (nombre,))
    r = cur.fetchone()
    cur.close(); conn.close()
    return Estudiante(r["id"],r["nombre"],r["edad"],r["carrera"],r["peso"],r["talla"]) if r else None

def actualizar_estudiante(est: Estudiante):
    conn = conectar()
    cur = conn.cursor()
    cur.execute(
        "UPDATE estudiantes SET nombre=%s, edad=%s, carrera=%s, peso=%s, talla=%s WHERE id=%s",
        (est.nombre, est.edad, est.carrera, est.id, est.peso, est.talla)
    )
    conn.commit()
    cur.close(); conn.close()
    return True

def eliminar_estudiante(est: Estudiante):
    conn = conectar()
    cur = conn.cursor()
    cur.execute("DELETE FROM estudiantes WHERE id=%s", (est.id,))
    conn.commit()
    cur.close(); conn.close()
    return True
