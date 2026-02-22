# API de Usuarios - FastAPI y PostgreSQL

Este proyecto es una API REST desarrollada con FastAPI y PostgreSQL. 
Permite realizar operaciones básicas de gestión de usuarios utilizando una base de datos relacional.

# Funcionalidades

- Crear usuarios
- Listar usuarios
- Eliminar usuarios
- Conexión a base de datos PostgreSQL
- Manejo básico de errores
- Documentación automática con Swagger

# Tecnologías utilizadas

- Python
- FastAPI
- PostgreSQL
- Psycopg2

# Cómo ejecutar el proyecto

1. Clonar el repositorio

2. Crear entorno virtual  
   python -m venv venv

3. Activar entorno virtual  
   venv\Scripts\activate

4. Instalar dependencias  
   pip install -r requirements.txt

5. Ejecutar el servidor  
   uvicorn main:app --reload

# Endpoints disponibles

GET /

POST /usuarios

GET /usuarios

DELETE /usuarios/{id}

# Autor

Fabricio Lecuna