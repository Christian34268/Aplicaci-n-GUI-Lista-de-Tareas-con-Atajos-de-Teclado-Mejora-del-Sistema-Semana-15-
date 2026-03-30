# 📝 Lista de Tareas — To-Do App

Aplicación de escritorio desarrollada con **Python y Tkinter**, que permite gestionar tareas diarias de forma interactiva. Implementa arquitectura modular por capas y manejo avanzado de eventos de usuario.

---

## 🖥️ Entorno de Desarrollo

Este proyecto fue desarrollado íntegramente en **Linux (Linux Mint / Ubuntu)**, utilizando **Visual Studio Code** como IDE.

---

## ⚠️ Nota sobre el Ejecutable (.exe)

El enunciado solicita generar un archivo ejecutable `.exe` usando PyInstaller. Sin embargo, **el archivo `.exe` es exclusivo del sistema operativo Windows**.

Dado que este proyecto fue desarrollado en **Linux**, PyInstaller genera un **ejecutable binario nativo de Linux** (formato ELF), que cumple exactamente la misma función que un `.exe` en Windows:

| Sistema Operativo | Archivo generado por PyInstaller |
|---|---|
| Windows | `TkMiApp.exe` |
| Linux | `TkMiApp` (binario ELF) |
| macOS | `TkMiApp` (binario Mach-O) |

El ejecutable generado se encuentra en la carpeta `dist/TkMiApp` y fue creado con el comando:

```bash
pyinstaller --noconsole --onefile --name TkMiApp main.py
```

El flag `--noconsole` asegura que la aplicación se ejecute **sin una terminal de fondo**, equivalente al comportamiento de un `.exe` en Windows.

---

## 🏗️ Arquitectura del Proyecto

El proyecto respeta una arquitectura modular por capas:

```
lista_tareas_app/
│
├── main.py                  # Orquestador y punto de arranque
├── modelos/
│   └── tarea.py             # Clase Tarea (id, descripcion, completada)
├── servicios/
│   └── tarea_servicio.py    # Lógica (agregar, completar, eliminar, listar)
└── ui/
    └── app_tkinter.py       # Interfaz, diseño y captura de eventos
```

---

## ✅ Requisitos Funcionales Implementados

- Campo `Entry` para escribir nuevas tareas
- Botones: **Añadir Tarea**, **Marcar Completada**, **Eliminar**
- Lista de tareas con componente `Treeview`
- Feedback visual al completar una tarea (texto gris + ✅)
- Evento de teclado: `Enter` para añadir tarea (`.bind("<Return>")`)
- Evento de ratón: doble clic para marcar completada (`.bind("<Double-1>")`)

---

## 🚀 Cómo ejecutar el proyecto

### Opción A — Con Python
```bash
python3 -m venv venv
source venv/bin/activate
python3 main.py
```

### Opción B — Con el ejecutable generado
```bash
./dist/TkMiApp
```

---

## 📦 Dependencias

- Python 3.12
- Tkinter (incluido en Python)
- PyInstaller (solo para empaquetar)

```bash
pip install pyinstaller
```

---

## 📁 Archivos excluidos (.gitignore)

Las carpetas `build/`, `dist/` y archivos `*.spec` generados por PyInstaller están excluidos del repositorio mediante `.gitignore`.
