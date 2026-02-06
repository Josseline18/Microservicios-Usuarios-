from datetime import datetime
from enum import Enum
from typing import Optional
from pydantic import BaseModel, Field 

class UserStatus(str, Enum):
    ACTIVE = "active"
    INACTIVE = "inactive"

class User(BaseModel):
    id: str 
    username: str
    email: str
    status: UserStatus = UserStatus.ACTIVE
    created_at: datetime

    def activate(self):
        self.status = UserStatus.ACTIVE

    def deactivate(self):
        self.status = UserStatus.INACTIVE

    def is_active(self) -> bool:
        return self.status == UserStatus.ACTIVE
    
class UserCreate(BaseModel): #solamente se crea un usuario
    username: str
    email: str

class UserUpdate(BaseModel): #actualizar un usuario
    username: Optional[str] = None
    email: Optional[str] = None
    status: Optional[UserStatus] = None

class Usuario(BaseModel):
    idusuario: int = Field(..., description="Identificador único del usuario")
    nombre: str = Field(..., description="Nombre del usuario")
    email: str = Field(..., description="Correo electrónico del usuario")

class UsuarioCreate(BaseModel):
    nombre: str = Field(..., description="Nombre del usuario")
    email: str = Field(..., description="Correo electrónico del usuario")

class UsuarioUpdate(BaseModel):
    nombre: Optional[str] = Field(None, description="Nuevo nombre del usuario")
    email: Optional[str] = Field(None, description="Nuevo correo electrónico del usuario")

