from fastapi import FastAPI, HTTPException
import psycopg2
from pydantic import BaseModel

app = FastAPI()

try:
    conexion = psycopg2.connect(
        host="localhost",
        database="empresa_db",
        user="postgres",
        password="1234"
    )
    cursor = conexion.cursor()
except Exception as e:
    print("Error al conectar con la base de datos:", e)


class Usuario(BaseModel):
    nombre: str
    email: str
    edad: int


@app.get("/")
def home():
    return {"mensaje": "API funcionando correctamente"}


@app.post("/usuarios")
def crear_usuario(usuario: Usuario):
    try:
        cursor.execute(
            "INSERT INTO usuarios (nombre, email, edad) VALUES (%s, %s, %s)",
            (usuario.nombre, usuario.email, usuario.edad)
        )
        conexion.commit()
        return {"mensaje": "Usuario creado correctamente"}
    except Exception:
        conexion.rollback()
        raise HTTPException(status_code=500, detail="Error al crear usuario")


@app.get("/usuarios")
def listar_usuarios():
    try:
        cursor.execute("SELECT * FROM usuarios")
        usuarios = cursor.fetchall()

        resultado = []
        for usuario in usuarios:
            resultado.append({
                "id": usuario[0],
                "nombre": usuario[1],
                "email": usuario[2],
                "edad": usuario[3]
            })

        return resultado
    except Exception:
        raise HTTPException(status_code=500, detail="Error al obtener usuarios")


@app.delete("/usuarios/{usuario_id}")
def eliminar_usuario(usuario_id: int):
    try:
        cursor.execute("DELETE FROM usuarios WHERE id = %s", (usuario_id,))
        conexion.commit()

        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="Usuario no encontrado")

        return {"mensaje": "Usuario eliminado correctamente"}
    except HTTPException:
        raise
    except Exception:
        conexion.rollback()
        raise HTTPException(status_code=500, detail="Error al eliminar usuario")