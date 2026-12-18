# ============================================================
# CLASE: Restaurante (Servicio principal)
# ------------------------------------------------------------
# Gestiona el catálogo de productos, el registro de clientes
# y la asignación de pedidos en el restaurante.
# ============================================================

from modelos.producto import Producto
from modelos.cliente import Cliente


class Restaurante:
    """Administra las operaciones principales del restaurante."""

    def __init__(self, nombre: str):
        """
        Constructor de la clase Restaurante.

        Parámetros:
            nombre (str): Nombre comercial del restaurante.
        """
        self.nombre = nombre
        self.productos: dict[str, Producto] = {}
        self.clientes: dict[str, Cliente] = {}

    def agregar_producto(self, producto: Producto) -> None:
        """Registra un objeto Producto en el catálogo del restaurante."""
        self.productos[producto.codigo] = producto

    def registrar_cliente(self, cliente: Cliente) -> None:
        """Registra un objeto Cliente en el sistema."""
        self.clientes[cliente.cedula] = cliente

    def asignar_pedido(self, cedula_cliente: str, codigo_producto: str) -> str:
        """Valida cliente y producto y registra un nuevo pedido."""
        cliente = self.clientes.get(cedula_cliente)
        producto = self.productos.get(codigo_producto)

        if cliente is None:
            return f"Error: No se encontró un cliente con cédula {cedula_cliente}."
        if producto is None:
            return f"Error: No se encontró un producto con código {codigo_producto}."
        if not producto.disponible:
            return f"Aviso: El producto '{producto.nombre}' se encuentra agotado."

        cliente.registrar_pedido(producto.nombre)
        return f"Pedido confirmado: {cliente.nombre} pidió {producto.nombre} (${producto.precio:.2f})."

    def mostrar_resumen(self) -> None:
        """Muestra en consola de forma organizada los productos y clientes registrados."""
        print("==========================================")
        print(f"  SISTEMA DE GESTIÓN - {self.nombre.upper()}")
        print("==========================================")

        print("\n--- MENÚ DE PRODUCTOS REGISTRADOS ---")
        if not self.productos:
            print("No existen productos registrados.")
        else:
            for producto in self.productos.values():
                print(f" * {producto.mostrar_informacion()}")

        print("\n--- CLIENTES REGISTRADOS ---")
        if not self.clientes:
            print("No existen clientes registrados.")
        else:
            for cliente in self.clientes.values():
                print(f" * {cliente.mostrar_informacion()}")
                if cliente.pedidos:
                    print(f"   Historial de consumo: {', '.join(cliente.pedidos)}")