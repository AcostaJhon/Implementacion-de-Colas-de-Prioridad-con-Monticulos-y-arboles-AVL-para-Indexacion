# Gestor de Tareas con Montículo Binario y Árbol AVL

Jhon Esteban Acosta 2518388
Jonathan David Borrero Viveros  2520360

Aplicación de gestión de tareas en Python que combina dos estructuras de datos implementadas desde cero:

- **Montículo binario máximo (`MonticuloMax`)**: mantiene las tareas ordenadas según su prioridad (`Alta`, `Media`, `Baja`) para acceder y extraer rápidamente la tarea más urgente.
- **Árbol AVL (`ArbolAVL`)**: indexa las tareas por su identificador único (`ID`) con reequilibrio automático para garantizar búsquedas en $O(\log n)$.

## Requisitos

- Python 3.8 o superior (no requiere instalar librerías externas; la interfaz gráfica usa `tkinter`, que viene incluido con Python).

## Estructura del proyecto

- `monticulo.py`: implementación del montículo binario máximo (cola de prioridad).
- `arbol_avl.py`: implementación del árbol AVL con inserción, búsqueda, eliminación y rotaciones automáticas.
- `gestor.py`: clase `Tarea` y clase `GestorTareas` que sincroniza ambas estructuras.
- `main.py`: interfaz gráfica de usuario hecha con Tkinter.
- `pruebas.py`: pruebas automáticas de inserción, eliminación, indexación y equilibrio.

## Cómo poner a funcionar el programa

1. Abrir una terminal en la carpeta del proyecto.
2. Ejecutar la interfaz gráfica:

```bash
python main.py
```

3. Para ejecutar los casos de prueba en consola:

```bash
python pruebas.py
```

## Funcionalidades disponibles en la interfaz

- **Agregar tarea**: registra una tarea con ID único, descripción, prioridad (`Alta`, `Media`, `Baja`) y fecha de vencimiento en el montículo y el árbol AVL.
- **Actualizar por ID**: modifica una tarea existente y la reubica automáticamente en el montículo si cambia su prioridad.
- **Buscar por ID (Árbol AVL)**: consulta y resalta una tarea por su identificador único.
- **Atender más prioritaria**: extrae la tarea con mayor prioridad del montículo y la elimina del árbol AVL.
- **Completar seleccionada**: elimina la tarea seleccionada de ambas estructuras.
- **Cargar ejemplo del proyecto**: agrega las tareas de ejemplo (`101`, `102`, `103`) para probar rápidamente el funcionamiento.
