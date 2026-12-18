# Sistema Básico de Gestión de Restaurante (POO en Python)

- **Estudiante:** María Yasmina Bravo Cevallos
- **Asignatura:** Programación Orientada a Objetos — Semana 4
- **Tema:** Organización modular de un proyecto Python aplicando POO

---

## Descripción del sistema desarrollado
Este proyecto implementa un sistema básico de gestión para un restaurante utilizando los fundamentos de la Programación Orientada a Objetos (POO) en Python: definición de clases, constructores (`__init__`), atributos de instancia, métodos propios, el método especial `__str__()` e importaciones entre módulos.

El sistema permite registrar productos del menú (con código, nombre, categoría, precio y disponibilidad), registrar clientes y asociar pedidos validando que tanto el cliente como el producto existan y estén disponibles.

---

## Estructura del proyecto

```text
restaurante_app/
├── modelos/
│   ├── producto.py      # Define la clase Producto (platos y bebidas del menú).
│   └── cliente.py       # Define la clase Cliente (datos del consumidor e historial).
├── servicios/
│   └── restaurante.py   # Define la clase Restaurante que gestiona productos, clientes y pedidos.
└── main.py              # Punto de entrada del programa donde se crean objetos y se prueba el sistema.
README.md                # Documentación general del repositorio.