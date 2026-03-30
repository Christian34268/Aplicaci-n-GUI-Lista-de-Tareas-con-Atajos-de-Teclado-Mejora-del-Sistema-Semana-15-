# ──────────────────────────────────────────────
#  CAPA SERVICIO: TareaServicio
#  Contiene toda la lógica de negocio.
#  La UI llama a estos métodos; nunca manipula
#  la lista de tareas directamente.
# ──────────────────────────────────────────────

import json
from pathlib import Path
from modelos.tarea import Tarea


class TareaServicio:
    def __init__(self, storage_path: str = "tareas.json"):
        # Lista interna de objetos Tarea
        self._tareas: list[Tarea] = []
        # Contador para generar IDs únicos y crecientes
        self._contador_id = 1
        # Archivo para persistir tareas
        self._data_file = Path(storage_path)
        self._cargar()

    def _cargar(self):
        if not self._data_file.exists():
            return

        try:
            data = json.loads(self._data_file.read_text(encoding="utf-8"))
            self._tareas = [Tarea(**item) for item in data]
            self._contador_id = max((t.id for t in self._tareas), default=0) + 1
        except Exception:
            self._tareas = []
            self._contador_id = 1

    def _guardar(self):
        self._data_file.write_text(
            json.dumps([t.__dict__ for t in self._tareas], ensure_ascii=False, indent=2),
            encoding="utf-8"
        )

    # ── Agregar una nueva tarea ──────────────────
    def agregar(self, descripcion: str) -> Tarea:
        """Crea una Tarea y la agrega a la lista. Retorna el objeto creado."""
        descripcion = descripcion.strip()
        if not descripcion:
            raise ValueError("La descripción no puede estar vacía")

        nueva = Tarea(self._contador_id, descripcion)
        self._tareas.append(nueva)
        self._contador_id += 1
        self._guardar()
        return nueva

    # ── Marcar tarea como completada ────────────
    def completar(self, tarea_id: int) -> bool:
        """Busca la tarea por ID y la marca como completada. Retorna True si tuvo éxito."""
        tarea = self._buscar_por_id(tarea_id)
        if tarea and not tarea.completada:
            tarea.completada = True
            self._guardar()
            return True
        return False

    # ── Eliminar una tarea ──────────────────────
    def eliminar(self, tarea_id: int) -> bool:
        """Elimina la tarea con el ID dado. Retorna True si tuvo éxito."""
        tarea = self._buscar_por_id(tarea_id)
        if tarea:
            self._tareas.remove(tarea)
            self._guardar()
            return True
        return False

    # ── Listar todas las tareas ─────────────────
    def listar(self) -> list[Tarea]:
        """Retorna una copia de la lista de tareas."""
        return list(self._tareas)

    # ── Método interno: buscar por ID ───────────
    def _buscar_por_id(self, tarea_id: int):
        """Busca y retorna la tarea con el ID dado, o None si no existe."""
        for t in self._tareas:
            if t.id == tarea_id:
                return t
        return None
