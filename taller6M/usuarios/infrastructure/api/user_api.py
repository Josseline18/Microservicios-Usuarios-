from fastapi import FastAPI, HTTPException
from usuarios.application.services.user_service import UserService
from usuarios.domain.user_entidad import UsuarioCreate, UsuarioUpdate

app = FastAPI()

# Instancia del servicio con un repositorio en memoria
from usuarios.infrastructure.adapters.memory_user_repository import MemoryUserRepository
user_service = UserService(MemoryUserRepository())

@app.post("/usuarios/", response_model=dict)
def create_user(usuario: UsuarioCreate):
    nuevo_usuario = user_service.register_user(usuario)
    return {"message": "Usuario creado", "usuario": nuevo_usuario}

@app.get("/usuarios/", response_model=list)
def list_users():
    return user_service.get_all_users()

@app.get("/usuarios/{idusuario}", response_model=dict)
def get_user(idusuario: int):
    usuario = user_service.get_user(idusuario)
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return usuario

@app.put("/usuarios/{idusuario}", response_model=dict)
def update_user(idusuario: int, usuario_update: UsuarioUpdate):
    usuario_actualizado = user_service.update_user(idusuario, usuario_update)
    if not usuario_actualizado:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return {"message": "Usuario actualizado", "usuario": usuario_actualizado}

@app.delete("/usuarios/{idusuario}", response_model=dict)
def delete_user(idusuario: int):
    eliminado = user_service.delete_user(idusuario)
    if not eliminado:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return {"message": "Usuario eliminado"}