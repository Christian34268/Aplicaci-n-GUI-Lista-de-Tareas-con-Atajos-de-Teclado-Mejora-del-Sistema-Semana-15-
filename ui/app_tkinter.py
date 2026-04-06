# ──────────────────────────────────────────────
#  CAPA UI: AppTkinter
#  Solo maneja la interfaz y eventos.
#  Toda la lógica se delega al servicio.
# ──────────────────────────────────────────────

import tkinter as tk
from tkinter import ttk, messagebox
from servicios.tarea_servicio import TareaServicio


class AppTkinter:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("📝 Lista de Tareas")
        self.root.geometry("560x430")
        self.root.resizable(False, False)
        self.root.configure(bg="#f6f5ff")  # pastel lila claro

        # Instancia del servicio (lógica de negocio)
        self.servicio = TareaServicio()

        # Diccionario: item_id del Treeview → tarea_id del modelo
        self.mapa_items: dict[str, int] = {}

        self._construir_ui()
        self._bind_eventos()
        self._refrescar_lista()

    # ──────────────────────────────────────────
    #  Construcción de la UI
    # ──────────────────────────────────────────
    def _construir_ui(self):
        # Título
        tk.Label(
            self.root, text="📝 Lista de Tareas",
            font=("Helvetica", 16, "bold"),
            bg="#f6f5ff", fg="#5f4e8c"  # pastel morado
        ).pack(pady=(18, 8))

        # Frame entrada
        frame_entrada = tk.Frame(self.root, bg="#f0f4f8")
        frame_entrada.pack(padx=20, fill="x")

        self.entry_tarea = tk.Entry(
            frame_entrada,
            font=("Helvetica", 12),
            relief="flat", bd=2,
            highlightthickness=1,
            highlightbackground="#d3c0f9",  # pastel lila
            highlightcolor="#a6b8ff"        # pastel azul
        )
        self.entry_tarea.pack(side="left", fill="x", expand=True, ipady=6, padx=(0, 8))

        # Botón Añadir (evento command)
        tk.Button(
            frame_entrada, text="Añadir Tarea",
            font=("Helvetica", 10, "bold"),
            bg="#9fc5ff", fg="white",  # pastel celeste
            relief="flat", cursor="hand2",
            padx=10, pady=6,
            command=self.agregar_tarea   # Manejador por command=
        ).pack(side="left")

        # Frame Treeview
        frame_lista = tk.Frame(self.root, bg="#f6f5ff")
        frame_lista.pack(padx=20, pady=12, fill="both", expand=True)

        self.tree = ttk.Treeview(
            frame_lista,
            columns=("estado", "tarea"),
            show="headings",
            height=10,
            selectmode="browse"
        )
        self.tree.heading("estado", text="Estado")
        self.tree.heading("tarea",  text="Descripción")
        self.tree.column("estado", width=100, anchor="center")
        self.tree.column("tarea",  width=390, anchor="w")

        # Tag visual para tareas completadas (texto gris)
        self.tree.tag_configure("completada", foreground="#a0aec0")

        self.tree.pack(side="left", fill="both", expand=True)

        scroll = ttk.Scrollbar(frame_lista, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scroll.set)
        scroll.pack(side="right", fill="y")

        # Botones de acción
        frame_botones = tk.Frame(self.root, bg="#f6f5ff")
        frame_botones.pack(pady=(0, 16))

        # Botón Marcar Completada (evento command)
        tk.Button(
            frame_botones, text="✔ Marcar Completada",
            font=("Helvetica", 10), bg="#a4d4af", fg="white",  # pastel verde
            relief="flat", cursor="hand2", padx=10, pady=6,
            command=self.marcar_completada   # Manejador por command=
        ).pack(side="left", padx=6)

        # Botón Eliminar (evento command)
        tk.Button(
            frame_botones, text="🗑 Eliminar",
            font=("Helvetica", 10), bg="#f4b2b2", fg="white",  # pastel rosa
            relief="flat", cursor="hand2", padx=10, pady=6,
            command=self.eliminar_tarea      # Manejador por command=
        ).pack(side="left", padx=6)

    # ──────────────────────────────────────────
    #  Bind de eventos con .bind()
    # ──────────────────────────────────────────
    def _bind_eventos(self):
        # Evento teclado: Enter en el Entry agrega la tarea
        # Se usa lambda para ignorar el argumento 'event' que bind envía
        self.entry_tarea.bind("<Return>", lambda event: self.agregar_tarea())

        # Evento ratón: doble clic sobre un ítem lo marca como completado
        self.tree.bind("<Double-1>", lambda event: self.marcar_completada())

        # Tecla C → marcar tarea seleccionada como completada
        self.root.bind("<C>", lambda event: self.marcar_completada())

        # Tecla Delete y D → eliminar tarea seleccionada
        self.root.bind("<Delete>", lambda event: self.eliminar_tarea())
        self.root.bind("<d>", lambda event: self.eliminar_tarea())
        self.root.bind("<D>", lambda event: self.eliminar_tarea())

        # Tecla Escape → cerrar la aplicación
        self.root.bind("<Escape>", lambda event: self.root.destroy())

    def _refrescar_lista(self):
        """Carga todas las tareas desde el servicio y actualiza la tabla."""
        self.tree.delete(*self.tree.get_children())
        self.mapa_items.clear()

        for tarea in self.servicio.listar():
            estado_texto = "✅ Hecho" if tarea.completada else "⏳ Pendiente"
            tags = ("completada",) if tarea.completada else ()
            item_id = self.tree.insert("", "end", values=(estado_texto, tarea.descripcion), tags=tags)
            self.mapa_items[item_id] = tarea.id

    # ──────────────────────────────────────────
    #  Acciones: delegan al servicio
    # ──────────────────────────────────────────
    def agregar_tarea(self):
        """Lee el Entry, llama al servicio y actualiza el Treeview."""
        texto = self.entry_tarea.get().strip()
        if not texto:
            messagebox.showwarning("Campo vacío", "Escribe una descripción para la tarea.")
            return

        try:
            self.servicio.agregar(texto)
        except ValueError as ex:
            messagebox.showwarning("Error", str(ex))
            return

        self.entry_tarea.delete(0, tk.END)
        self._refrescar_lista()

    def marcar_completada(self):
        """Obtiene el ítem seleccionado, llama al servicio y actualiza visualmente."""
        seleccion = self.tree.selection()
        if not seleccion:
            messagebox.showinfo("Sin selección", "Selecciona una tarea para marcarla.")
            return

        tarea_id = self.mapa_items.get(seleccion[0])
        if tarea_id is None:
            return

        if not self.servicio.completar(tarea_id):
            messagebox.showinfo("Ya completada", "La tarea ya está marcada como completada.")
            return

        self._refrescar_lista()

    def eliminar_tarea(self):
        """Obtiene el ítem seleccionado, llama al servicio y lo quita del Treeview."""
        seleccion = self.tree.selection()
        if not seleccion:
            messagebox.showinfo("Sin selección", "Selecciona una tarea para eliminarla.")
            return

        confirmar = messagebox.askyesno("Confirmar", "¿Eliminar la tarea seleccionada?")
        if confirmar:
            tarea_id = self.mapa_items.get(seleccion[0])
            if tarea_id is None:
                return

            self.servicio.eliminar(tarea_id)
            self._refrescar_lista()
