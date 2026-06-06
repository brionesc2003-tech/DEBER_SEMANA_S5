#Crear una función
#crear_estudiante(nombre, edad, ciudad)
#que retorne un diccionario con esosdatos.
#Luego mostrar el diccionario y mostrar también solo el nombre del estudiante.

def crear_estudiante(nombre, edad, ciudad):

    estudiante = {
        "nombre": nombre,
        "edad": edad,
        "ciudad": ciudad
    }
    return estudiante

alumno = crear_estudiante("Carlos", 20, "Madrid")

print("--- Diccionario Completo ---")
print(alumno) 

print("\n----------------------------")

print(f"El nombre del estudiante es: {alumno['nombre']}")