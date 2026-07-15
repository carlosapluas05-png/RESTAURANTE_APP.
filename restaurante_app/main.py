from modelos.producto import Producto
from modelos.bebida import Bebida
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

def mostrar_menu() -> None:
    print("\n" + "="*50)
    print("SISTEMA DE GESTIÓN RESTAURANTE")
    print("="*50)
    print("1. Registrar producto")
    print("2. Registrar bebida")
    print("3. Registrar cliente")
    print("-"*50)
    print("4. Listar productos")
    print("5. Listar clientes")
    print("-"*50)
    print("6. Salir")
    print("="*50)

def main():
    restaurante = Restaurante()

    while True:
        mostrar_menu()
        try:
            opcion = int(input("Seleccione una opción: "))
        except ValueError:
            print("Por favor ingrese un número válido")
            continue

        if opcion == 1:
            print("\n--- REGISTRAR PRODUCTO ---")
            codigo = input("Código: ").strip()
            nombre = input("Nombre: ").strip()
            categoria = input("Categoría: ").strip()
            try:
                precio = float(input("Precio: $").strip())
            except ValueError:
                print("El precio debe ser un número")
                continue
            producto = Producto(codigo, nombre, categoria, precio)
            restaurante.registrar_producto(producto)

        elif opcion == 2:
            print("\n--- REGISTRAR BEBIDA ---")
            codigo = input("Código: ").strip()
            nombre = input("Nombre: ").strip()
            categoria = input("Categoría: ").strip()
            try:
                precio = float(input("Precio: $").strip())
            except ValueError:
                print("El precio debe ser un número")
                continue
            tamano = input("Tamaño / Presentación: ").strip()
            bebida = Bebida(codigo, nombre, categoria, precio, tamano)
            restaurante.registrar_producto(bebida)

        elif opcion == 3:
            print("\n--- REGISTRAR CLIENTE ---")
            identificacion = input("Identificación: ").strip()
            nombre = input("Nombre completo: ").strip()
            correo = input("Correo electrónico: ").strip()
            cliente = Cliente(identificacion, nombre, correo)
            restaurante.registrar_cliente(cliente)

        elif opcion == 4:
            restaurante.listar_productos()

        elif opcion == 5:
            restaurante.listar_clientes()

        elif opcion == 6:
            print("\n Saliendo del sistema... ¡Hasta luego!")
            break

        else:
            print("Opción no válida, intente nuevamente")

if __name__ == "__main__":
    main()