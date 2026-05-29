ñññññ# Sistema Modular de Configuración y Gestión de Usuarios

Aplicación de consola en Python que gestiona usuarios de forma modular, aplicando entornos virtuales, gestión de dependencias, variables de entorno y paquetes.

---

## Estructura del proyecto

```
sistema_usuarios/
├── app/
│   ├── __init__.py
│   ├── usuarios/
│   │   ├── __init__.py
│   │   ├── gestor.py          # Registro, listado y búsqueda de usuarios
│   │   └── validaciones.py    # Validaciones de nombre, edad y email
│   └── config/
│       ├── __init__.py
│       └── settings.py        # Carga de variables de entorno
├── .env                       # Variables de entorno (NO subir a GitHub)
├── .env.example               # Plantilla pública de variables de entorno
├── main.py                    # Punto de entrada
├── requirements.txt           # Dependencias del proyecto
└── README.md
```

---

## 1. Crear el entorno virtual

### Con `venv` (incluido en Python):
```bash
python -m venv venv
```

### Con `virtualenv`:
```bash
pip install virtualenv
virtualenv venv
```

### Activar el entorno virtual:
```bash
# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

---

## 2. Instalar dependencias

### Con pip:
```bash
pip install -r requirements.txt
```

### Con uv (gestor moderno):
```bash
pip install uv
uv pip install -r requirements.txt
```

---

## 3. Configurar variables de entorno

Copia el archivo de ejemplo y ajústalo:
```bash
cp .env.example .env
```

Contenido del `.env`:
```
APP_NAME=Sistema Usuarios
APP_VERSION=1.0
ADMIN_USER=admin
```

---

## 4. Ejecutar el proyecto

```bash
python main.py
```

---

## 5. Módulos y paquetes

| Archivo | Responsabilidad |
|---|---|
| `app/config/settings.py` | Carga variables de entorno con `python-dotenv` |
| `app/usuarios/gestor.py` | Registro, listado y búsqueda de usuarios |
| `app/usuarios/validaciones.py` | Validaciones de nombre, edad y email |
| `main.py` | Punto de entrada, menú de consola |

Cada carpeta con `__init__.py` es un **paquete Python**, lo que permite importar sus módulos con rutas claras como `from app.usuarios.gestor import GestorUsuarios`.

---

## 6. Variables de entorno

Las variables se leen en `app/config/settings.py` usando la librería `python-dotenv`:

```python
from dotenv import load_dotenv
import os

load_dotenv()
app_name = os.getenv("APP_NAME", "Sistema Usuarios")
```

**Nunca subas el archivo `.env` a GitHub.** Usa `.env.example` como plantilla pública.

---

## 7. Generar requirements.txt

```bash
pip freeze > requirements.txt
```

---

## 8. Link de video: https://youtu.be/GGg8YwEyhfA

## Dependencias

- `python-dotenv==1.0.1` — Carga variables desde archivos `.env`
