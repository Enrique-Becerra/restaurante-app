from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

# Crear restaurante
restaurante = Restaurante()

# Crear productos
producto1 = Producto("Empanada", 1.25, True)
producto2 = Producto("Jugo Verde", 2.00, True)

# Crear clientes
cliente1 = Cliente("Betsy", 15, True)
cliente2 = Cliente("Tatiana", 38, False)

# Agregar al sistema
restaurante.agregar_producto(producto1)
restaurante.agregar_producto(producto2)

restaurante.agregar_cliente(cliente1)
restaurante.agregar_cliente(cliente2)

# Mostrar información
restaurante.mostrar_productos()
restaurante.mostrar_clientes()