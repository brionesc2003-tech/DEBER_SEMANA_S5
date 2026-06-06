#Crear un sistema simple de contactos usando funciones.
#El programa debe permitir:
#1.agregar un contacto,
#2.mostrar todos los contactos,
#3.buscar un contacto por nombre,
#4.salir del sistema.
#Cada contacto debe tener:
#nombre
#teléfono
#correo
#Se recomienda usar una lista de diccionarios.
#Debe existir una función principal con menú.

def agregar_contacto(lista_contactos):
    nombre = input('ingrese el nombre del contacto: ').strip()
    telefono = input('ingrese el número de teléfono del contacto: ').strip()
    correo = input('ingrese el correo electrónico del contacto: ').strip()
    
    contacto = {
        "nombre": nombre,
        "teléfono": telefono,
        "correo": correo
    }
    
    lista_contactos.append(contacto)
    print(f'¡Súper! El contacto {nombre} ha sido agregado con éxito.')
    
def mostrar_contactos(lista_contactos):
    print('--- LISTA DE CONTACTOS ---')
    if not lista_contactos:
        print('No hay contactos registrados.')
    else:
        for indice, contacto in enumerate(lista_contactos, start=1):
                print(f"{indice}. Nombre: {contacto['nombre']}, Teléfono: {contacto['teléfono']}, Correo: {contacto['correo']}")
                
def buscar_contacto(lista_contactos):
    nombre_buscar = input('Ingrese el nombre del contacto que desea buscar: ').strip()
    encontrado = False
    
    for contacto in lista_contactos:
        if contacto['nombre'].lower() == nombre_buscar.lower():
            print(f"Contacto encontrado: Nombre: {contacto['nombre']}, Teléfono: {contacto['teléfono']}, Correo: {contacto['correo']}")
            encontrado = True
            break
            
    if not encontrado:
        print(f'El contacto con el nombre "{nombre_buscar}" no se encontró.')
        
def menu_principal():
    agenda_contactos = []
    
    while True:
        print('=========================')
        print('   MENÚ DE CONTACTOS     ')
        print('=========================')
        print('1. Agregar un contacto')
        print('2. Mostrar todos los contactos')
        print('3. Buscar un contacto por nombre')
        print('4. Salir del sistema')

        opcion = input("Seleccione una opción: ").strip()
        
        if opcion == '1':
            agregar_contacto(agenda_contactos)
        elif opcion == '2':
            mostrar_contactos(agenda_contactos)
        elif opcion == '3':
            buscar_contacto(agenda_contactos)
        elif opcion == '4':
            print('¡Gracias por usar el sistema de contactos! Saliendo...')
            break
        else:
            print(' Opción inválida. Por favor, elija un número del 1 al 4.')
            
menu_principal()
                