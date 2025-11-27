from models.estudiante import Estudiante
from models.profesor import Profesor
from controllers.estudiante_controller import *
from controllers.profesor_controller import *

def leer_int(msg, default=None):
    while True:
        txt = input(msg).strip()
        if txt == "" and default is not None:
            return default
        if txt.isdigit() or (txt.startswith("-") and txt[1:].isdigit()):
            return int(txt)
        print("Ingrese un número válido.")

def leer_str(msg, default=None):
    txt = input(msg)
    return txt if txt else default

# --- Estudiantes ---
def view_crear_estudiante():
    e = Estudiante(None, leer_str("Nombre: "), leer_int("Edad: "), leer_str("Carrera: "), leer_int("Peso: "), leer_int("Talla: "))
    id=crear_estudiante(e)
    print("Estudiante creado con id:",id)

def view_listar_estudiantes():
    for e in obtener_estudiantes():
        print(f"{e.id} - {e.nombre} ({e.edad}) - {e.carrera} - ({e.peso}) - ({e.talla})")

def view_buscar_estudiante():
    e = buscar_estudiante_por_nombre(leer_str("Nombre: "))
    print(e.presentarse() if e else "No encontrado")

def view_actualizar_estudiante():
    e = buscar_estudiante_por_nombre(leer_str("Nombre actual: "))
    if not e: return print("No encontrado")
    e.nombre = leer_str(f"Nuevo nombre ({e.nombre}): ", e.nombre)
    e.edad = leer_int(f"Nueva edad ({e.edad}): ", e.edad)
    e.carrera = leer_str(f"Nueva carrera ({e.carrera}): ", e.carrera)
    e.peso = leer_int(f"Nuevo peso ({e.peso}) :",e.peso)
    e.peso = leer_int(f"Nuevo talla ({e.talla}) :",e.talla)
    actualizar_estudiante(e); print("Actualizado")

def view_eliminar_estudiante():
    e = buscar_estudiante_por_nombre(leer_str("Nombre a eliminar: "))
    if e: eliminar_estudiante(e); print("Eliminado")

def menu_estudiantes():
    while True:
        print("\n--- Estudiantes ---")
        print("1 Crear\n2 Listar\n3 Buscar\n4 Actualizar\n5 Eliminar\n9 Volver")
        op = input("Opción: ")
        if op == "1": view_crear_estudiante()
        elif op == "2": view_listar_estudiantes()
        elif op == "3": view_buscar_estudiante()
        elif op == "4": view_actualizar_estudiante()
        elif op == "5": view_eliminar_estudiante()
        elif op == "9": break

# --- Profesores ---
def view_crear_profesor():
    p = Profesor(None, leer_str("Nombre: "), leer_int("Edad: "), leer_str("Materia: "))
    crear_profesor(p); print("Profesor creado")

def view_listar_profesores():
    for p in obtener_profesores():
        print(f"{p.id} - {p.nombre} ({p.edad}) - {p.materia}")

def view_buscar_profesor():
    p = buscar_profesor_por_nombre(leer_str("Nombre: "))
    print(p.presentarse() if p else "No encontrado")

def view_actualizar_profesor():
    p = buscar_profesor_por_nombre(leer_str("Nombre actual: "))
    if not p: return print("No encontrado")
    p.nombre = leer_str(f"Nuevo nombre ({p.nombre}): ", p.nombre)
    p.edad = leer_int(f"Nueva edad ({p.edad}): ", p.edad)
    p.materia = leer_str(f"Nueva materia ({p.materia}): ", p.materia)
    actualizar_profesor(p); print("Actualizado")

def view_eliminar_profesor():
    p = buscar_profesor_por_nombre(leer_str("Nombre a eliminar: "))
    if p: eliminar_profesor(p); print("Eliminado")

def menu_profesores():
    while True:
        print("\n--- Profesores ---")
        print("1 Crear\n2 Listar\n3 Buscar\n4 Actualizar\n5 Eliminar\n9 Volver")
        op = input("Opción: ")
        if op == "1": view_crear_profesor()
        elif op == "2": view_listar_profesores()
        elif op == "3": view_buscar_profesor()
        elif op == "4": view_actualizar_profesor()
        elif op == "5": view_eliminar_profesor()
        elif op == "9": break

# --- Menú principal ---
def mostrar_menu():
    while True:
        print("\n=== Sistema Académico ===")
        print("1 Estudiantes\n2 Profesores\n9 Salir")#También podría hacerlo en print distintos
        op = input("Opción: ")
        if op == "1": 
            menu_estudiantes()
        elif op == "2": 
            menu_profesores()
        elif op == "9": 
            print("Gracias por preferirnos")
            break
