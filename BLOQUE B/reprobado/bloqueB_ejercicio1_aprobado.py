#Crear una función
#evaluar_promedio(promedio)
#que reciba un promedio y retorne:
#"Aprobado"
#si es mayor o igual a 7,
#"Reprobado"
#si es menor.
#Luego pedir 3 notas por teclado, calcular el promedio con otra función y mostrar el resultado final.



def evaluar_promedio(promedio):
    if promedio >= 7:
        return 'Usted ha aprobado'
    else: 
        return 'Usted ha reprobado'


n1 = int(input('Ingrese el primer numero: '))
n2 = int(input('Ingrese el segundo numero: '))
n3 = int(input('Ingrese el tercer numero: '))

respuesta = (n1 + n2 + n3) / 3

resp = evaluar_promedio(respuesta)
print(resp, respuesta)