# ============================================================
# CLASE: Cliente
# ------------------------------------------------------------
# Esta clase representa a un cliente que realiza o consume
# pedidos dentro del sistema del restaurante.
# ============================================================


class Cliente:
    """Representa a una persona que solicita productos en el restaurante."""

    def __init__(self, cedula: str, nombre: str, telefono: str):
        """
        Constructor de la clase Cliente.

        Parámetros:
            cedula (str): Número de cédula del cliente.
            nombre (str): Nombre completo del cliente.
            telefono (str): Número de teléfono de contacto.
        """
        self.cedula = cedula
        self.nombre = nombre
        self.telefono = telefono
        self.pedidos: list[str] = []

    def registrar_pedido(self, descripcion_producto: str) -> None:
        """Agrega un producto solicitado a la lista de pedidos del cliente."""
        self.pedidos.append(descripcion_producto)

    def mostrar_informacion(self) -> str:
        """Devuelve una cadena con la información principal y pedidos del cliente."""
        return f"{self.nombre} (C.I. {self.cedula}) | Tel: {self.telefono} | Pedidos realizados: {len(self.pedidos)}"

    def __str__(self) -> str:
        """Método especial utilizado por Python al imprimir el objeto con print()."""
        return f"{self.nombre} - C.I. {self.cedula}"