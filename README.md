# Backend Similarity API

API REST desarrollada en Python con FastAPI para registrar perfiles técnicos y encontrar el usuario más similar a un perfil objetivo de habilidades.

---

## Requisitos

- Python 3.10 o superior

---

## Instalación

Clonar el repositorio y ubicarse en la carpeta raíz del proyecto.

### Crear entorno virtual

```bash
python -m venv venv

Activar el entorno virtual
venv\Scripts\activate

Instalar dependencias
pip install -r requirements.txt

Ejecucion del servidor
python -m uvicorn app.main:app --reload

El servidor quedará disponible en:
http://127.0.0.1:8000

FastAPI expone automáticamente la documentación interactiva en:
http://127.0.0.1:8000/docs
