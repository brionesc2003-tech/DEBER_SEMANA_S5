#Crear una función
#contiene_python(frase)
#que reciba una frase y retorne
#True
#si contiene la palabra
#"python"
#y
#False
#si no.
#Luego pedir una frase al usuario y mostrar el resultado.

def contiene_python(frase):
    frase_en_minusculas = frase.lower()
    if "python" in frase_en_minusculas:
        return True
    else:
        return False

frase_usuario = input("Introduce una frase: ")
resultado = contiene_python(frase_usuario)

print(resultado)