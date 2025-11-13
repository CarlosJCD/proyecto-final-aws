# Proyecto Final AWS - REST API Alumnos y Profesores

Repositorio para alojar el proyecto final de la asignatura AWS.


## 📦 Requisitos
- Python 3.8 o superior
- pip

## 🚀 Instalación
```bash
pip install -r requirements.txt
python app.py
```

## 🧭 Endpoints

| Método | Ruta             | Descripción                |
| ------ | ---------------- | -------------------------- |
| GET    | /alumnos         | Lista todos los alumnos    |
| GET    | /alumnos/{id}    | Devuelve un alumno         |
| POST   | /alumnos         | Crea un nuevo alumno       |
| PUT    | /alumnos/{id}    | Actualiza un alumno        |
| DELETE | /alumnos/{id}    | Elimina un alumno          |
| GET    | /profesores      | Lista todos los profesores |
| GET    | /profesores/{id} | Devuelve un profesor       |
| POST   | /profesores      | Crea un nuevo profesor     |
| PUT    | /profesores/{id} | Actualiza un profesor      |
| DELETE | /profesores/{id} | Elimina un profesor        |

## 🧱 Resumen de la Arquitectura del Proyecto

| Capa                           | Responsabilidad                                           | carpeta        |
| ------------------------------ | --------------------------------------------------------- | ------------- |
| **Entities (Domain Models)**   | Objetos principales del dominio (Alumno, Profesor)        | `entities/`   |
| **Use Cases (Business Logic)** | Operaciones CRUD y validaciones                           | `use_cases/`  |
| **Adapters (Interface Layer)** | Gestión de entradas/salidas (HTTP endpoints, serializers) | `interfaces/` |
| **Framework (Infrastructure)** | Framework e inicialización de la app                      | `frameworks/` |

## 📁 Estructura del Proyecto
```
proyecto/
├── app.py
├── frameworks/
│   └── flask_app.py
├── entities/
│   ├── alumno.py
│   └── profesor.py
├── use_cases/
│   ├── alumno_use_cases.py
│   └── profesor_use_cases.py
├── interfaces/
│   ├── alumno_controller.py
│   └── profesor_controller.py
├── requirements.txt
└── README.md
```