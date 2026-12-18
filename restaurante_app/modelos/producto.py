# ============================================================
# CLASE: Producto
# ------------------------------------------------------------
# Esta clase representa un plato, bebida o producto disponible
# dentro del sistema de gestión de un restaurante.
# ============================================================


class Producto:
    """Representa un plato, bebida o producto del menú del restaurante."""

    def __init__(self, codigo: str, nombre: str, categoria: str, precio: float, disponible: bool = True):
        """
        Constructor de la clase Producto.

        Parámetros:
            codigo (str): Código identificador del producto.
            nombre (str): Nombre del plato o bebida.
            categoria (str): Categoría (Plato fuerte, Bebida, Postre, etc.).
            precio (float): Precio unitario en dólares.
            disponible (bool): Indica si el producto está disponible para la venta.
        """
        self.codigo = codigo
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio
        self.disponible = disponible

    def cambiar_disponibilidad(self, disponible: bool) -> None:
        """Actualiza el estado de disponibilidad del producto."""
        self.disponible = disponible

    def mostrar_informacion(self) -> str:
        """Devuelve una cadena detallada con los datos del producto."""
        estado = "Disponible" if self.disponible else "Agotado"
        return f"[{self.codigo}] {self.nombre} | Categoría: {self.categoria} | Precio: ${self.precio:.2f} | Estado: {estado}"

    def __str__(self) -> str:
        """Método especial utilizado por Python al imprimir el objeto con print()."""
        estado = "Disponible" if self.disponible else "Agotado"
        return f"{self.nombre} (${self.precio:.2f}) - {estado}"