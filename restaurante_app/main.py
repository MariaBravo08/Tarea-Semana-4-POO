# ============================================================
# ARCHIVO PRINCIPAL: main.py
# ------------------------------------------------------------
# Punto de arranque del sistema. Instancia los modelos, los
# registra en el servicio Restaurante y demuestra su operación.
# ============================================================

from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def main() -> None:
    # 1. Crear el servicio principal del restaurante
    mi_restaurante = Restaurante("Restaurante El Buen Sabor")

    # 2. Crear objetos de la clase Producto
    producto1 = Producto("P001", "Viche de pescado", "Plato fuerte", 5.50)
    producto2 = Producto("P002", "Corviche de albacora", "Entrada", 1.50)
    producto3 = Producto("P003", "Jugo natural de tamarindo", "Bebida", 1.25)
    producto4 = Producto("P004", "Ceviche mixto", "Plato fuerte", 6.00, disponible=False)

    # 3. Agregar productos al restaurante
    mi_restaurante.agregar_producto(producto1)
    mi_restaurante.agregar_producto(producto2)
    mi_restaurante.agregar_producto(producto3)
    mi_restaurante.agregar_producto(producto4)

    # 4. Crear objetos de la clase Cliente
    cliente1 = Cliente("1309876543", "Maria Cevallos", "0991234567")
    cliente2 = Cliente("1312345678", "Angel Bravo", "0987654321")

    # 5. Registrar clientes en el restaurante
    mi_restaurante.registrar_cliente(cliente1)
    mi_restaurante.registrar_cliente(cliente2)

    # 6. Demostrar el uso de __str__() directamente con print()
    print("--- Vista rápida con __str__() ---")
    print("Producto:", producto1)
    print("Cliente:", cliente1)
    print()

    # 7. Simular asignación de pedidos
    print("--- Registro de pedidos ---")
    print(mi_restaurante.asignar_pedido("1309876543", "P001"))
    print(mi_restaurante.asignar_pedido("1309876543", "P003"))
    print(mi_restaurante.asignar_pedido("1312345678", "P002"))
    print(mi_restaurante.asignar_pedido("1312345678", "P004"))  # Producto agotado
    print()

    # 8. Mostrar el resumen completo en consola
    mi_restaurante.mostrar_resumen()


if __name__ == "__main__":
    main()