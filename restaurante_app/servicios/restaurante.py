from modelos.producto import Producto
from modelos.bebida import Bebida
from modelos.cliente import Cliente

class Restaurante:
    def __init__(self):
        self._productos: list[Producto] = []
        self._clientes: list[Cliente] = []

    def registrar_producto(self, producto: Producto) -> bool:
        for p in self._productos:
            if p.codigo == producto.codigo:
                print(f" Error: Ya existe un producto con el código {producto.codigo}")
                return False
        self._productos.append(producto)
        print(f"Producto registrado exitosamente!")
        return True

    def registrar_cliente(self, cliente: Cliente) -> bool:
        for c in self._clientes:
            if c.identificacion == cliente.identificacion:
                print(f" Error: Ya existe un cliente con la identificación {cliente.identificacion}")
                return False
        self._clientes.append(cliente)
        print(f"Cliente registrado exitosamente!")
        return True

    def listar_productos(self) -> None:
        if not self._productos:
            print("\n No hay productos registrados")
            return
        print("\n" + "="*50)
        print("lISTA DE PRODUCTOS")
        print("="*50)
        for indice, producto in enumerate(self._productos, 1):
            print(f"\n--- Producto {indice} ---")
            print(producto.mostrar_informacion())

    def listar_clientes(self) -> None:
        if not self._clientes:
            print("\n No hay clientes registrados")
            return
        print("\n" + "="*50)
        print("LISTA DE CLIENTES")
        print("="*50)
        for indice, cliente in enumerate(self._clientes, 1):
            print(f"\n--- Cliente {indice} ---")
            print(cliente.mostrar_informacion())