# Interfaz gráfica en Tkinter para gestionar tareas usando Montículo Máximo y Árbol AVL

import tkinter as tk
from tkinter import messagebox, ttk

from gestor import GestorTareas


class AplicacionTareas:
    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("Gestor de Tareas - Montículo y Árbol AVL")
        self.ventana.geometry("860x540")
        self.ventana.minsize(780, 480)

        self.gestor = GestorTareas()
        self.modo_vista = tk.StringVar(value="prioridad")

        self._construir_interfaz()
        self._actualizar_vista()

    def _construir_interfaz(self):
        # Encabezado que muestra la tarea más urgente según el montículo y el estado del AVL
        marco_superior = ttk.LabelFrame(
            self.ventana, text="Resumen del sistema", padding=10
        )
        marco_superior.pack(fill="x", padx=12, pady=(10, 6))

        self.lbl_urgente = ttk.Label(
            marco_superior,
            text="Tarea más prioritaria: Ninguna",
            font=("Segoe UI", 10, "bold"),
        )
        self.lbl_urgente.pack(anchor="w")

        self.lbl_estado = ttk.Label(
            marco_superior, text="Total de tareas: 0  |  Altura del árbol AVL: 0"
        )
        self.lbl_estado.pack(anchor="w", pady=(4, 0))

        # Contenedor central dividido entre formulario a la izquierda y lista a la derecha
        cuerpo = ttk.Frame(self.ventana, padding=(12, 4))
        cuerpo.pack(fill="both", expand=True)

        # Panel izquierdo para agregar o editar tareas
        panel_form = ttk.LabelFrame(cuerpo, text="Datos de la tarea", padding=10)
        panel_form.pack(side="left", fill="y", padx=(0, 10))

        ttk.Label(panel_form, text="ID único (número):").pack(anchor="w")
        self.entry_id = ttk.Entry(panel_form, width=26)
        self.entry_id.pack(fill="x", pady=(2, 8))

        ttk.Label(panel_form, text="Descripción:").pack(anchor="w")
        self.entry_desc = ttk.Entry(panel_form, width=26)
        self.entry_desc.pack(fill="x", pady=(2, 8))

        ttk.Label(panel_form, text="Prioridad:").pack(anchor="w")
        self.combo_prioridad = ttk.Combobox(
            panel_form,
            values=["Alta", "Media", "Baja"],
            state="readonly",
            width=23,
        )
        self.combo_prioridad.set("Media")
        self.combo_prioridad.pack(fill="x", pady=(2, 8))

        ttk.Label(panel_form, text="Fecha de vencimiento (AAAA-MM-DD):").pack(
            anchor="w"
        )
        self.entry_fecha = ttk.Entry(panel_form, width=26)
        self.entry_fecha.insert(0, "2026-12-20")
        self.entry_fecha.pack(fill="x", pady=(2, 12))

        ttk.Button(
            panel_form, text="Agregar tarea", command=self._agregar_tarea
        ).pack(fill="x", pady=3)
        ttk.Button(
            panel_form, text="Actualizar por ID", command=self._actualizar_tarea
        ).pack(fill="x", pady=3)
        ttk.Button(
            panel_form, text="Limpiar campos", command=self._limpiar_formulario
        ).pack(fill="x", pady=3)

        ttk.Separator(panel_form, orient="horizontal").pack(fill="x", pady=12)

        ttk.Button(
            panel_form,
            text="Cargar ejemplo del proyecto",
            command=self._cargar_ejemplo,
        ).pack(fill="x", pady=3)

        # Panel derecho para búsqueda en AVL, tabla de tareas y botones de extracción
        panel_lista = ttk.Frame(cuerpo)
        panel_lista.pack(side="right", fill="both", expand=True)

        # Barra de búsqueda rápida usando el árbol AVL
        barra_busqueda = ttk.LabelFrame(
            panel_lista, text="Buscar por ID (Árbol AVL)", padding=8
        )
        barra_busqueda.pack(fill="x", pady=(0, 8))

        self.entry_buscar = ttk.Entry(barra_busqueda, width=18)
        self.entry_buscar.pack(side="left", padx=(0, 6))
        ttk.Button(
            barra_busqueda, text="Buscar", command=self._buscar_por_id
        ).pack(side="left")

        self.lbl_resultado_busqueda = ttk.Label(barra_busqueda, text="")
        self.lbl_resultado_busqueda.pack(side="left", padx=10)

        # Selector para ver la tabla ordenada por prioridad (Heap) o por ID (AVL)
        barra_orden = ttk.Frame(panel_lista)
        barra_orden.pack(fill="x", pady=(0, 4))

        ttk.Label(barra_orden, text="Mostrar orden:").pack(side="left")
        ttk.Radiobutton(
            barra_orden,
            text="Por prioridad (Montículo)",
            variable=self.modo_vista,
            value="prioridad",
            command=self._actualizar_vista,
        ).pack(side="left", padx=8)
        ttk.Radiobutton(
            barra_orden,
            text="Por ID (Árbol AVL)",
            variable=self.modo_vista,
            value="id",
            command=self._actualizar_vista,
        ).pack(side="left")

        # Tabla principal que despliega las tareas registradas
        columnas = ("id", "descripcion", "prioridad", "fecha")
        self.tabla = ttk.Treeview(
            panel_lista, columns=columnas, show="headings", height=12
        )
        self.tabla.heading("id", text="ID")
        self.tabla.heading("descripcion", text="Descripción")
        self.tabla.heading("prioridad", text="Prioridad")
        self.tabla.heading("fecha", text="Vencimiento")

        self.tabla.column("id", width=60, anchor="center")
        self.tabla.column("descripcion", width=250)
        self.tabla.column("prioridad", width=85, anchor="center")
        self.tabla.column("fecha", width=105, anchor="center")

        self.tabla.pack(fill="both", expand=True)
        self.tabla.bind("<<TreeviewSelect>>", self._al_seleccionar_fila)

        # Botones inferiores para completar tareas y actualizar ambas estructuras
        barra_acciones = ttk.Frame(panel_lista)
        barra_acciones.pack(fill="x", pady=(8, 4))

        ttk.Button(
            barra_acciones,
            text="Atender más prioritaria (Extraer del Heap)",
            command=self._completar_mas_prioritaria,
        ).pack(side="left", padx=(0, 8))

        ttk.Button(
            barra_acciones,
            text="Completar seleccionada",
            command=self._eliminar_seleccionada,
        ).pack(side="left")

    def _leer_formulario(self):
        # Valida que el ID sea un entero antes de enviarlo al gestor
        texto_id = self.entry_id.get().strip()
        if not texto_id.isdigit():
            raise ValueError("El ID debe ser un número entero positivo.")
        return (
            int(texto_id),
            self.entry_desc.get(),
            self.combo_prioridad.get(),
            self.entry_fecha.get(),
        )

    def _agregar_tarea(self):
        try:
            id_tarea, desc, prio, fecha = self._leer_formulario()
            self.gestor.agregar_tarea(id_tarea, desc, prio, fecha)
            self._limpiar_formulario()
            self._actualizar_vista()
        except ValueError as error:
            messagebox.showwarning("Dato inválido", str(error))

    def _actualizar_tarea(self):
        try:
            id_tarea, desc, prio, fecha = self._leer_formulario()
            tarea = self.gestor.actualizar_tarea(id_tarea, desc, prio, fecha)
            if not tarea:
                messagebox.showinfo(
                    "No encontrada", f"No existe una tarea con el ID {id_tarea}."
                )
                return
            self._actualizar_vista()
            messagebox.showinfo(
                "Actualizada", f"La tarea {id_tarea} fue actualizada."
            )
        except ValueError as error:
            messagebox.showwarning("Dato inválido", str(error))

    def _buscar_por_id(self):
        # Busca el ID ingresado directamente en el árbol AVL y resalta la fila si existe
        texto = self.entry_buscar.get().strip()
        if not texto.isdigit():
            messagebox.showwarning("Dato inválido", "Ingrese un ID numérico.")
            return

        tarea = self.gestor.buscar_tarea(int(texto))
        if not tarea:
            self.lbl_resultado_busqueda.config(text="No encontrada en el AVL.")
            return

        self.lbl_resultado_busqueda.config(
            text=f"Encontrada: {tarea.descripcion} ({tarea.prioridad})"
        )
        # Selecciona la tarea en la tabla para ubicarla visualmente
        for item in self.tabla.get_children():
            valores = self.tabla.item(item, "values")
            if int(valores[0]) == tarea.id:
                self.tabla.selection_set(item)
                self.tabla.see(item)
                break

    def _completar_mas_prioritaria(self):
        # Saca la raíz del montículo y la elimina también del árbol AVL
        tarea = self.gestor.completar_mas_prioritaria()
        if not tarea:
            messagebox.showinfo("Sin tareas", "No hay tareas pendientes.")
            return
        self._actualizar_vista()
        messagebox.showinfo(
            "Tarea completada",
            f"Se atendió la tarea más prioritaria:\n"
            f"[{tarea.id}] {tarea.descripcion} (Prioridad: {tarea.prioridad})",
        )

    def _eliminar_seleccionada(self):
        # Elimina la fila elegida en la tabla tanto del montículo como del árbol AVL
        seleccion = self.tabla.selection()
        if not seleccion:
            messagebox.showinfo(
                "Sin selección", "Seleccione una tarea de la tabla primero."
            )
            return

        id_tarea = int(self.tabla.item(seleccion[0], "values")[0])
        tarea = self.gestor.eliminar_tarea(id_tarea)
        if tarea:
            self._limpiar_formulario()
            self._actualizar_vista()

    def _al_seleccionar_fila(self, _evento):
        # Carga en el formulario los datos de la fila seleccionada para facilitar su edición
        seleccion = self.tabla.selection()
        if not seleccion:
            return
        id_tarea, desc, prio, fecha = self.tabla.item(seleccion[0], "values")
        self.entry_id.delete(0, tk.END)
        self.entry_id.insert(0, id_tarea)
        self.entry_desc.delete(0, tk.END)
        self.entry_desc.insert(0, desc)
        self.combo_prioridad.set(prio)
        self.entry_fecha.delete(0, tk.END)
        self.entry_fecha.insert(0, fecha)

    def _cargar_ejemplo(self):
        # Inserta las tres tareas del ejemplo del enunciado si todavía no están cargadas
        ejemplos = [
            (101, "Estudiar para el examen", "Alta", "2026-12-15"),
            (102, "Comprar útiles escolares", "Media", "2026-12-18"),
            (103, "Revisar correos electrónicos", "Baja", "2026-12-20"),
        ]
        agregadas = 0
        for id_tarea, desc, prio, fecha in ejemplos:
            if self.gestor.buscar_tarea(id_tarea) is None:
                self.gestor.agregar_tarea(id_tarea, desc, prio, fecha)
                agregadas += 1

        self._actualizar_vista()
        if agregadas == 0:
            messagebox.showinfo("Ejemplo", "Las tareas de ejemplo ya existen.")

    def _limpiar_formulario(self):
        self.entry_id.delete(0, tk.END)
        self.entry_desc.delete(0, tk.END)
        self.combo_prioridad.set("Media")

    def _actualizar_vista(self):
        # Refresca los textos de resumen y vuelve a llenar la tabla según el orden elegido
        urgente = self.gestor.obtener_mas_prioritaria()
        if urgente:
            self.lbl_urgente.config(
                text=f"Tarea más prioritaria: [{urgente.id}] {urgente.descripcion} "
                f"(Prioridad: {urgente.prioridad} | Vence: {urgente.fecha_vencimiento})"
            )
        else:
            self.lbl_urgente.config(text="Tarea más prioritaria: Ninguna")

        total = len(self.gestor.heap)
        altura = self.gestor.avl.altura()
        self.lbl_estado.config(
            text=f"Total de tareas: {total}  |  Altura del árbol AVL: {altura}"
        )

        for fila in self.tabla.get_children():
            self.tabla.delete(fila)

        if self.modo_vista.get() == "prioridad":
            tareas = self.gestor.listar_por_prioridad()
        else:
            tareas = self.gestor.listar_por_id()

        for tarea in tareas:
            self.tabla.insert(
                "",
                tk.END,
                values=(
                    tarea.id,
                    tarea.descripcion,
                    tarea.prioridad,
                    tarea.fecha_vencimiento,
                ),
            )


if __name__ == "__main__":
    raiz = tk.Tk()
    AplicacionTareas(raiz)
    raiz.mainloop()
