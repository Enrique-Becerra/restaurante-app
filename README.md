 Sistema de Gestión de Restaurante
Desarrollado por: Enrique David Becerra Mosquera

  Sobre el proyecto
Este proyecto nace con el objetivo de diseñar un sistema básico para la gestión de un restaurante, aplicando los pilares de la Programación Orientada a Objetos (POO) en Python. La aplicación está pensada para registrar y administrar productos y clientes de forma eficiente, distribuyendo la lógica a través de una arquitectura limpia y modular.

  Arquitectura y Estructura
Para mantener el código ordenado y facilitar su escalabilidad, el proyecto se dividió en módulos con responsabilidades bien definidas:

modelos/: Aquí encontramos las entidades principales del negocio. producto.py se encarga de modelar los artículos del menú, mientras que cliente.py gestiona la información de los usuarios.

servicios/: Contiene restaurante.py, que actúa como el núcleo operativo del sistema, agrupando los productos y clientes y controlando el flujo del restaurante.

main.py: El punto de entrada principal que inicializa la aplicación y ejecuta las pruebas del sistema.

  Manejo de Datos
El sistema saca provecho de los diferentes tipos de datos nativos de Python para asegurar un control preciso de la información:

Textos (str) para identificar nombres y descripciones.

Números (int y float) para manejar las edades de los clientes y los precios del menú de forma exacta.

Booleanos (bool) como banderas lógicas para verificar la disponibilidad de un producto o si un cliente cuenta con beneficios VIP.

Listas (list) como estructuras dinámicas para almacenar y organizar las colecciones de objetos en memoria.

 Reflexión y Aprendizajes
Uno de los mayores aprendizajes durante el desarrollo fue comprender el impacto de una organización modular. Separar las clases en carpetas de modelos y servicios no solo hace que el código sea más limpio, sino que facilita enormemente su mantenimiento a largo plazo.