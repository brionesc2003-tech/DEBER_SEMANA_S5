#Crear una función
#llenar_frutas()
#que:
#cree una lista vacía,
#pida frutas al usuario,
#agregue frutas con
#append()

#termine cuando el usuario escriba
#"salir"

#retorne la lista final.


def llenar_frutas():
    lista_frutas = []
    
    while True:
        fruta = input("Introduce una fruta (o escribe 'salir' para terminar): ")

        if fruta.lower() == "salir":
            break  # Rompe el bucle y sale del 'while'
            
        lista_frutas.append(fruta)
    
    return lista_frutas

mis_frutas = llenar_frutas()

print("\nTu lista de frutas final es:")
print(mis_frutas)