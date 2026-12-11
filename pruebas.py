# Casos de prueba solicitados para validar el montículo y el árbol AVL

import math
import random
import time

from gestor import GestorTareas


def prueba_insercion():
    # Inserta tareas con distintas prioridades y comprueba que salgan de mayor a menor prioridad
    print("1. Prueba de inserción y orden de extracción...")
    gestor = GestorTareas()

    gestor.agregar_tarea(103, "Revisar correos electrónicos", "Baja", "2026-12-20")
    gestor.agregar_tarea(102, "Comprar útiles escolares", "Media", "2026-12-18")
    gestor.agregar_tarea(101, "Estudiar para el examen", "Alta", "2026-12-15")
    gestor.agregar_tarea(104, "Entregar proyecto", "Alta", "2026-12-14")
    gestor.agregar_tarea(105, "Ordenar escritorio", "Baja", "2026-12-22")

    assert gestor.heap.es_valido(), "El montículo perdió su propiedad tras insertar."
    assert gestor.obtener_mas_prioritaria().id == 101

    orden_prioridades = []
    while not gestor.heap.esta_vacio():
        tarea = gestor.completar_mas_prioritaria()
        orden_prioridades.append(tarea.prioridad)

    assert orden_prioridades == ["Alta", "Alta", "Media", "Baja", "Baja"]
    print("   OK -> Orden extraído:", orden_prioridades)


def prueba_eliminacion():
    # Verifica que al extraer del montículo o eliminar por ID ambas estructuras sigan válidas
    print("2. Prueba de eliminación y sincronización...")
    gestor = GestorTareas()

    datos = [
        (10, "Tarea A", "Media", "2026-12-15"),
        (20, "Tarea B", "Alta", "2026-12-16"),
        (30, "Tarea C", "Baja", "2026-12-17"),
        (40, "Tarea D", "Alta", "2026-12-18"),
        (50, "Tarea E", "Media", "2026-12-19"),
        (60, "Tarea F", "Baja", "2026-12-20"),
    ]
    for fila in datos:
        gestor.agregar_tarea(*fila)

    # Elimina la tarea más prioritaria y revisa que también desaparezca del AVL
    extraida = gestor.completar_mas_prioritaria()
    assert extraida.id == 20
    assert gestor.buscar_tarea(20) is None
    assert gestor.heap.es_valido()
    assert gestor.avl.esta_balanceado()

    # Elimina una tarea puntual por su ID y verifica que el montículo siga consistente
    eliminada = gestor.eliminar_tarea(50)
    assert eliminada is not None and eliminada.id == 50
    assert gestor.buscar_tarea(50) is None
    assert len(gestor.heap) == 4
    assert len(gestor.listar_por_id()) == 4
    assert gestor.heap.es_valido()
    assert gestor.avl.esta_balanceado()

    # Actualiza la prioridad de una tarea baja a alta y confirma que sube a la cima
    gestor.actualizar_tarea(30, "Tarea C urgente", "Alta", "2026-12-17")
    assert gestor.heap.es_valido()
    assert gestor.obtener_mas_prioritaria().id == 30
    print("   OK -> El montículo y el árbol AVL se mantienen válidos tras eliminar y actualizar.")


def prueba_indexacion():
    # Inserta 2000 tareas y mide el tiempo de búsqueda aleatoria por ID en el árbol AVL
    print("3. Prueba de indexación y tiempo de búsqueda en AVL...")
    gestor = GestorTareas()
    cantidad = 2000
    prioridades = ["Baja", "Media", "Alta"]

    for i in range(1, cantidad + 1):
        gestor.agregar_tarea(
            i, f"Tarea #{i}", prioridades[i % 3], "2026-12-30"
        )

    ids_aleatorios = random.sample(range(1, cantidad + 1), 200)
    inicio = time.perf_counter()
    for id_buscado in ids_aleatorios:
        encontrada = gestor.buscar_tarea(id_buscado)
        assert encontrada is not None and encontrada.id == id_buscado
    duracion_ms = (time.perf_counter() - inicio) * 1000

    assert gestor.buscar_tarea(999999) is None
    print(
        f"   OK -> 200 búsquedas aleatorias sobre {cantidad} elementos en {duracion_ms:.3f} ms "
        f"(altura AVL: {gestor.avl.altura()})."
    )


def prueba_equilibrio():
    # Inserta una secuencia totalmente ordenada (peor caso para un BST normal) y verifica reequilibrio
    print("4. Prueba de equilibrio del árbol AVL...")
    gestor = GestorTareas()

    # Secuencia ascendente 1..50 y luego descendente 100..51 para forzar rotaciones
    for i in range(1, 51):
        gestor.agregar_tarea(i, f"Ascendente {i}", "Media", "2026-12-25")
    for i in range(100, 50, -1):
        gestor.agregar_tarea(i, f"Descendente {i}", "Alta", "2026-12-25")

    altura = gestor.avl.altura()
    limite_avl = int(1.44 * math.log2(100 + 2)) + 1

    assert gestor.avl.esta_balanceado(), "El árbol AVL no quedó balanceado tras inserciones."
    assert altura <= limite_avl, f"La altura {altura} supera el límite esperado {limite_avl}."

    # Elimina varios nodos para comprobar que también se mantiene balanceado al borrar
    for i in range(1, 40, 2):
        gestor.eliminar_tarea(i)

    assert gestor.avl.esta_balanceado(), "El árbol AVL se desbalanceó tras eliminaciones."
    print(
        f"   OK -> Árbol balanceado con altura {altura} para 100 elementos "
        f"(límite teórico <= {limite_avl}) y balanceado tras eliminaciones."
    )


if __name__ == "__main__":
    prueba_insercion()
    prueba_eliminacion()
    prueba_indexacion()
    prueba_equilibrio()
    print("\nTodas las pruebas pasaron correctamente.")
