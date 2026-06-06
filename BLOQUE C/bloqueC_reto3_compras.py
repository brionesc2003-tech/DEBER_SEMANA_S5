#Crear un programa con funciones para:
#agregar productos a una lista,
#mostrar la lista,
#eliminar un producto,
#salir del sistema.
#Debe haber una función principal con menú.

def agregar_producto(lista_productos):
    nuevo_producto = input('Ingrese el nombre del producto que desea agregar: ').strip()
    if nuevo_producto != '':
        lista_productos.append(nuevo_producto)
        print(f'¡Súper! ¨ {nuevo_producto}¨ ha sido agregado con éxito.')
    else:
        print("Error: El nombre del producto no puede estar vacío.")


def mostrar_productos(lista_productos):
    print('--- LISTA DE PRODUCTOS ---')
    if not lista_productos:
        print("La lista está vacía actualmente.")
    else:
        for indice, producto in enumerate(lista_productos, start=1):
            print(f"{indice}. {producto}")


def eliminar_producto(lista_productos):
    if not lista_productos:
        print("La lista está vacía. No hay nada que eliminar.")
        return

    producto_a_eliminar = input('Ingrese el nombre del producto que desea eliminar: ').strip()
    
    if producto_a_eliminar in lista_productos:
        lista_productos.remove(producto_a_eliminar)
        print(f'¡Hecho! ¨{producto_a_eliminar}¨ ha sido eliminado.')
    else:
        print(f'El producto ¨{producto_a_eliminar}¨ no se encontró en la lista.')



def menu_principal():
    inventario = [] 
    
    while True:
        print('=========================')
        print('    MENÚ DE INVENTARIO   ')
        print('=========================')
        print('1. Agregar un producto')
        print('2. Mostrar la lista de productos disponibles')
        print('3. Eliminar un producto de la lista')
        print('4. Salir')

        opcion = input("Seleccione una opción: ").strip()
        
        if opcion == '1':
            agregar_producto(inventario)
        elif opcion == '2':
            mostrar_productos(inventario)
        elif opcion == '3':
            eliminar_producto(inventario)
        elif opcion == '4':
            print('¡Gracias por usar el sistema! Saliendo...')
            break 
        else:
            print(' Opción inválida. Por favor, elija un número del 1 al 4.')


menu_principal()