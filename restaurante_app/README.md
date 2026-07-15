# Sistema de Gestión para Restaurante
Proyecto en Python que implementa un sistema para registrar y listar productos, bebidas y clientes, aplicando Programación Orientada a Objetos y principios SOLID.

# Datos del estudiante
Carlos Alberto Plúas Briones

# Estructura del proyecto
restaurante_app/
├── modelos/
│ ├── __init__.py
│ ├── producto.py 
│ ├── bebida.py 
│ └── cliente.py 
├── servicios/
│ ├── __init__.py 
│ └── restaurante.py
├── main.py 
└── README.md 

# Responsabilidad de cada clase
`Producto`: Define los atributos y comportamiento común de todos los productos.
`Bebida` : Especializa Producto agregando información propia de bebidas.
`Cliente`: Almacena y muestra los datos de los clientes registrados.
`Restaurante`: Administra las colecciones, valida duplicados y centraliza las operaciones.

# Principios SOLID aplicados
*Responsabilidad Única*: Cada clase tiene una única función definida.
*Abierto/Cerrado*: Se puede ampliar el sistema (ej: agregar `PlatoEspecial`) sin modificar el código de `Producto` ni `Restaurante`.
*Sustitución de Liskov*: Los objetos `Bebida` se usan en cualquier lugar que acepte `Producto` sin generar errores.

# Instrucciones de ejecución
Abre una terminal en la carpeta `restaurante_app`
Ejecuta el comando: `python main.py`
Usa el menú para registrar y consultar información.

# Reflexión
Diseñar proyectos con estas reglas hace que el código sea más fácil de entender, corregir y ampliar con el tiempo, evitando errores al modificar partes que ya funcionan.