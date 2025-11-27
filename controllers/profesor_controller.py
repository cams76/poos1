from models.db import conectar
from models.profesor import Profesor

def crear_profesor(prof: Profesor):
    conn = conectar()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO profesores (nombre, edad, materia) VALUES (%s, %s, %s)",
        (prof.nombre, prof.edad, prof.materia)
    )
    conn.commit()
    prof.id = cur.lastrowid
    cur.close(); conn.close()
    return prof.id

def obtener_profesores():
    conn = conectar()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT * FROM profesores")
    rows = cur.fetchall()
    cur.close(); conn.close()
    return [Profesor(r["id"], r["nombre"], r["edad"], r["materia"]) for r in rows]

def buscar_profesor_por_nombre(nombre):
    conn = conectar()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT * FROM profesores WHERE nombre=%s", (nombre,))
    r = cur.fetchone()
    cur.close(); conn.close()
    return Profesor(r["id"], r["nombre"], r["edad"], r["materia"]) if r else None

def actualizar_profesor(prof: Profesor):
    conn = conectar()
    cur = conn.cursor()
    cur.execute(
        "UPDATE profesores SET nombre=%s, edad=%s, materia=%s WHERE id=%s",
        (prof.nombre, prof.edad, prof.materia, prof.id)
    )
    conn.commit()
    cur.close(); conn.close()
    return True

def eliminar_profesor(prof: Profesor):
    conn = conectar()
    cur = conn.cursor()
    cur.execute("DELETE FROM profesores WHERE id=%s", (prof.id,))
    conn.commit()
    cur.close(); conn.close()
    return True
