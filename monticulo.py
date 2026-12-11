# Implementación sencilla de un montículo binario máximo (Max-Heap)
# Se usa una lista de Python para mantener la tarea más urgente siempre en la posición 0


class MonticuloMax:
    def __init__(self):
        # La lista guarda los objetos Tarea manteniendo el orden del montículo
        self.datos = []

    def _es_mayor(self, tarea_a, tarea_b):
        # Compara dos tareas por nivel de prioridad; si empatan, da preferencia al ID menor
        return (tarea_a.nivel_prioridad, -tarea_a.id) > (
            tarea_b.nivel_prioridad,
            -tarea_b.id,
        )

    def _subir(self, indice):
        # Mueve el elemento hacia arriba mientras tenga más prioridad que su padre
        while indice > 0:
            padre = (indice - 1) // 2
            if self._es_mayor(self.datos[indice], self.datos[padre]):
                self.datos[indice], self.datos[padre] = (
                    self.datos[padre],
                    self.datos[indice],
                )
                indice = padre
            else:
                break

    def _bajar(self, indice):
        # Mueve el elemento hacia abajo intercambiándolo con el hijo de mayor prioridad
        total = len(self.datos)
        while True:
            izq = 2 * indice + 1
            der = 2 * indice + 2
            mayor = indice

            if izq < total and self._es_mayor(self.datos[izq], self.datos[mayor]):
                mayor = izq
            if der < total and self._es_mayor(self.datos[der], self.datos[mayor]):
                mayor = der

            if mayor != indice:
                self.datos[indice], self.datos[mayor] = (
                    self.datos[mayor],
                    self.datos[indice],
                )
                indice = mayor
            else:
                break

    def insertar(self, tarea):
        # Agrega la tarea al final de la lista y la acomoda en su lugar
        self.datos.append(tarea)
        self._subir(len(self.datos) - 1)

    def ver_max(self):
        # Devuelve la tarea más prioritaria sin sacarla del montículo
        if not self.datos:
            return None
        return self.datos[0]

    def extraer_max(self):
        # Saca y devuelve la tarea raíz, y reacomoda el último elemento en su lugar
        if not self.datos:
            return None

        maxima = self.datos[0]
        ultima = self.datos.pop()

        if self.datos:
            self.datos[0] = ultima
            self._bajar(0)

        return maxima

    def eliminar_por_id(self, id_tarea):
        # Elimina una tarea específica buscando su posición en la lista
        for i, tarea in enumerate(self.datos):
            if tarea.id == id_tarea:
                ultima = self.datos.pop()
                if i < len(self.datos):
                    self.datos[i] = ultima
                    # Se intenta subir y bajar por si el reemplazo debe ir arriba o abajo
                    self._subir(i)
                    self._bajar(i)
                return tarea
        return None

    def reubicar_por_id(self, id_tarea):
        # Reacomoda una tarea cuando el usuario modifica su prioridad
        for i, tarea in enumerate(self.datos):
            if tarea.id == id_tarea:
                self._subir(i)
                self._bajar(i)
                return True
        return False

    def esta_vacio(self):
        # Indica si ya no quedan tareas en el montículo
        return len(self.datos) == 0

    def __len__(self):
        return len(self.datos)

    def es_valido(self):
        # Comprueba que ningún hijo tenga mayor prioridad que su padre
        total = len(self.datos)
        for i in range(total):
            izq = 2 * i + 1
            der = 2 * i + 2
            if izq < total and self._es_mayor(self.datos[izq], self.datos[i]):
                return False
            if der < total and self._es_mayor(self.datos[der], self.datos[i]):
                return False
        return True
