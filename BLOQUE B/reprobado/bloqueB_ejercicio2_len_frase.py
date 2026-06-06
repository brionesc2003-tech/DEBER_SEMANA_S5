#Crear una función
#contar_caracteres(frase)
#que reciba una frase y retorne la cantidad de caracteresusando
#len()

#Luego pedir una frase por teclado y mostrar el resultado.

def contar_letras(contar):
    return len(contar)
    
    
resultado1 = input('Ingrese una frase: ')

resultado2 = contar_letras(resultado1)
print(f'su palabra contiene {resultado2} letras')


