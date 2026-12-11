# Implementación sencilla de un Árbol AVL para indexar tareas por su ID único
# El árbol se reequilibra solo tras cada inserción o eliminación para mantener búsquedas en O(log n)


class NodoAVL:
    def __init__(self, tarea):
        # Cada nodo guarda una tarea, sus dos hijos y su altura actual
        self.tarea = tarea
        self.izquierdo = None
        self.derecho = None
        self.altura = 1


class ArbolAVL:
    def __init__(self):
        self.raiz = None

    def _altura(self, nodo):
        # Devuelve la altura del nodo o 0 si no existe
        return nodo.altura if nodo else 0

    def _actualizar_altura(self, nodo):
        # Recalcula la altura usando la rama más larga
        nodo.altura = 1 + max(
            self._altura(nodo.izquierdo), self._altura(nodo.derecho)
        )

    def _factor_balance(self, nodo):
        # Resta la altura izquierda menos la derecha para saber si está desbalanceado
        if not nodo:
            return 0
        return self._altura(nodo.izquierdo) - self._altura(nodo.derecho)

    def _rotar_derecha(self, y):
        # Rotación simple a la derecha cuando la rama izquierda pesa demasiado
        x = y.izquierdo
        subarbol = x.derecho

        x.derecho = y
        y.izquierdo = subarbol

        self._actualizar_altura(y)
        self._actualizar_altura(x)
        return x

    def _rotar_izquierda(self, x):
        # Rotación simple a la izquierda cuando la rama derecha pesa demasiado
        y = x.derecho
        subarbol = y.izquierdo

        y.izquierdo = x
        x.derecho = subarbol

        self._actualizar_altura(x)
        self._actualizar_altura(y)
        return y

    def _balancear(self, nodo):
        # Actualiza la altura y aplica la rotación necesaria si el balance sale de [-1, 1]
        self._actualizar_altura(nodo)
        balance = self._factor_balance(nodo)

        # Desbalance cargado a la izquierda
        if balance > 1:
            if self._factor_balance(nodo.izquierdo) < 0:
                nodo.izquierdo = self._rotar_izquierda(nodo.izquierdo)
            return self._rotar_derecha(nodo)

        # Desbalance cargado a la derecha
        if balance < -1:
            if self._factor_balance(nodo.derecho) > 0:
                nodo.derecho = self._rotar_derecha(nodo.derecho)
            return self._rotar_izquierda(nodo)

        return nodo

    def insertar(self, tarea):
        # Inserta la tarea en el árbol y actualiza la raíz por si hubo rotaciones
        self.raiz = self._insertar(self.raiz, tarea)

    def _insertar(self, nodo, tarea):
        if not nodo:
            return NodoAVL(tarea)

        if tarea.id < nodo.tarea.id:
            nodo.izquierdo = self._insertar(nodo.izquierdo, tarea)
        elif tarea.id > nodo.tarea.id:
            nodo.derecho = self._insertar(nodo.derecho, tarea)
        else:
            # Si el ID ya existe, simplemente reemplaza la referencia de la tarea
            nodo.tarea = tarea
            return nodo

        return self._balancear(nodo)

    def buscar(self, id_tarea):
        # Recorre el árbol comparando IDs hasta encontrar la tarea o llegar a un vacío
        actual = self.raiz
        while actual:
            if id_tarea == actual.tarea.id:
                return actual.tarea
            elif id_tarea < actual.tarea.id:
                actual = actual.izquierdo
            else:
                actual = actual.derecho
        return None

    def eliminar(self, id_tarea):
        # Elimina el nodo con el ID indicado y reequilibra el camino de regreso
        self.raiz = self._eliminar(self.raiz, id_tarea)

    def _eliminar(self, nodo, id_tarea):
        if not nodo:
            return None

        if id_tarea < nodo.tarea.id:
            nodo.izquierdo = self._eliminar(nodo.izquierdo, id_tarea)
        elif id_tarea > nodo.tarea.id:
            nodo.derecho = self._eliminar(nodo.derecho, id_tarea)
        else:
            # Caso con 0 o 1 hijo: se reemplaza directamente por el hijo disponible
            if not nodo.izquierdo:
                return nodo.derecho
            if not nodo.derecho:
                return nodo.izquierdo

            # Caso con 2 hijos: se busca el menor del subárbol derecho como sucesor
            sucesor = nodo.derecho
            while sucesor.izquierdo:
                sucesor = sucesor.izquierdo

            nodo.tarea = sucesor.tarea
            nodo.derecho = self._eliminar(nodo.derecho, sucesor.tarea.id)

        return self._balancear(nodo)

    def inorden(self):
        # Devuelve todas las tareas ordenadas de menor a mayor ID
        resultado = []

        def recorrer(nodo):
            if nodo:
                recorrer(nodo.izquierdo)
                resultado.append(nodo.tarea)
                recorrer(nodo.derecho)

        recorrer(self.raiz)
        return resultado

    def altura(self):
        # Devuelve la altura total del árbol
        return self._altura(self.raiz)

    def esta_balanceado(self):
        # Verifica en todo el árbol que cada nodo cumpla la condición AVL y el orden por ID
        def verificar(nodo, minimo, maximo):
            if not nodo:
                return True
            if minimo is not None and nodo.tarea.id <= minimo:
                return False
            if maximo is not None and nodo.tarea.id >= maximo:
                return False
            if abs(self._factor_balance(nodo)) > 1:
                return False
            return verificar(nodo.izquierdo, minimo, nodo.tarea.id) and verificar(
                nodo.derecho, nodo.tarea.id, maximo
            )

        return verificar(self.raiz, None, None)
