# ──────────────────────────────────────────────
#  CAPA MODELO: Clase Tarea
#  Define la estructura de datos de una tarea.
#  No contiene lógica de negocio ni de interfaz.
# ──────────────────────────────────────────────

from dataclasses import dataclass, field


@dataclass
class Tarea:
    id: int
    descripcion: str
    completada: bool = field(default=False)

    def __post_init__(self):
        self.descripcion = self.descripcion.strip()

    def __repr__(self):
        estado = "✅" if self.completada else "⏳"
        return f"Tarea({self.id}, '{self.descripcion}', {estado})"
