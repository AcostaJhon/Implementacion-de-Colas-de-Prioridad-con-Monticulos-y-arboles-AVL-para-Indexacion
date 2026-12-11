# Clase Tarea y GestorTareas que sincroniza el Montículo Máximo y el Árbol AVL

from arbol_avl import ArbolAVL
from monticulo import MonticuloMax

PRIORIDADES = {
    "baja": (1, "Baja"),
    "media": (2, "Media"),
    "alta": (3, "Alta"),
}


class Tarea:
    def __init__(self, id_tarea, descripcion, prioridad, fecha_vencimiento):
        # Valida y normaliza la prioridad para que siempre tenga un valor numérico comparable
        clave = prioridad.strip().lower()
        if clave not in PRIORIDADES:
            raise ValueError("La prioridad debe ser Baja, Media o Alta.")

        self.id = int(id_tarea)
        self.descripcion = descripcion.strip()
        self.nivel_prioridad, self.prioridad = PRIORIDADES[clave]
        self.fecha_vencimiento = fecha_vencimiento.strip()

    def __repr__(self):
        return (
            f"Tarea(id={self.id}, descripcion='{self.descripcion}', "
            f"prioridad='{self.prioridad}', fecha='{self.fecha_vencimiento}')"
        )


class GestorTareas:
    def __init__(self):
        # El montículo administra el orden de prioridad y el AVL indexa por ID
        self.heap = MonticuloMax()
        self.avl = ArbolAVL()

    def agregar_tarea(self, id_tarea, descripcion, prioridad, fecha_vencimiento):
        # Revisa primero en el árbol AVL que el ID no esté repetido
        id_entero = int(id_tarea)
        if self.avl.buscar(id_entero) is not None:
            raise ValueError(f"Ya existe una tarea con el ID {id_entero}.")

        if not descripcion.strip():
            raise ValueError("La descripción no puede estar vacía.")

        # Crea la tarea y la guarda en ambas estructuras al mismo tiempo
        tarea = Tarea(id_entero, descripcion, prioridad, fecha_vencimiento)
        self.heap.insertar(tarea)
        self.avl.insertar(tarea)
        return tarea

    def buscar_tarea(self, id_tarea):
        # Consulta directamente en el árbol AVL para responder en O(log n)
        return self.avl.buscar(int(id_tarea))

    def obtener_mas_prioritaria(self):
        # Mira cuál es la tarea más urgente en la cima del montículo sin borrarla
        return self.heap.ver_max()

    def completar_mas_prioritaria(self):
        # Extrae la tarea más urgente del montículo y la quita también del árbol AVL
        tarea = self.heap.extraer_max()
        if tarea:
            self.avl.eliminar(tarea.id)
        return tarea

    def eliminar_tarea(self, id_tarea):
        # Elimina una tarea por su ID tanto del árbol AVL como del montículo
        id_entero = int(id_tarea)
        tarea = self.avl.buscar(id_entero)
        if not tarea:
            return None

        self.avl.eliminar(id_entero)
        self.heap.eliminar_por_id(id_entero)
        return tarea

    def actualizar_tarea(self, id_tarea, descripcion, prioridad, fecha_vencimiento):
        # Busca la tarea en el AVL, actualiza sus datos y la reacomoda en el montículo
        id_entero = int(id_tarea)
        tarea = self.avl.buscar(id_entero)
        if not tarea:
            return None

        clave = prioridad.strip().lower()
        if clave not in PRIORIDADES:
            raise ValueError("La prioridad debe ser Baja, Media o Alta.")
        if not descripcion.strip():
            raise ValueError("La descripción no puede estar vacía.")

        tarea.descripcion = descripcion.strip()
        tarea.nivel_prioridad, tarea.prioridad = PRIORIDADES[clave]
        tarea.fecha_vencimiento = fecha_vencimiento.strip()

        # Como el objeto Tarea es compartido, solo hace falta reajustar su lugar en el heap
        self.heap.reubicar_por_id(id_entero)
        return tarea

    def listar_por_id(self):
        # Devuelve las tareas en orden ascendente de ID usando el recorrido inorden del AVL
        return self.avl.inorden()

    def listar_por_prioridad(self):
        # Ordena las tareas actuales del montículo desde la más urgente hasta la menos urgente
        return sorted(
            self.heap.datos,
            key=lambda t: (-t.nivel_prioridad, t.id),
        )
