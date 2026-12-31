# Caso práctico: MongoDB con Python

Proyecto del Laboratorio 6: CRUD, consultas, índices y agregaciones con pymongo sobre la base `biblioteca27`, con Git y Jenkins.

## Pasos rápidos (Git Bash en Windows)

    python -m venv myenv
    source myenv/Scripts/activate
    pip install -r requirements.txt
    cp .env.example .env
    python notebook/inserts.py

En `.env` usar `MONGODB_URI=mongodb://localhost:27017` y `MONGODB_NAME=biblioteca27`.

## Contenido

- `notebook/`: conexión, CRUD, consultas, índices, agregaciones y notebook interactivo
- `data/`: datos de muestra
- `evidence/`: capturas de cada punto
- `Jenkinsfile`: pipeline de Jenkins para Windows
