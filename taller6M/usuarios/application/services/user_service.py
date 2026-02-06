from typing import List, Optional
from usuarios.domain.user_entidad import Usuario, UsuarioCreate, UsuarioUpdate
from usuarios.infrastructure.adapters.memory_user_repository import MemoryUserRepository


class UserService:
    def __init__(self, user_repository: Optional[MemoryUserRepository] = None):
        self.repository = user_repository or MemoryUserRepository()

    def register_user(self, user_data: UsuarioCreate) -> Usuario:
        if not user_data.nombre or not user_data.email:
            raise ValueError("Nombre y email son requeridos")

        existing = self.repository.find_by_email(user_data.email)
        if existing:
            raise ValueError(f"Email {user_data.email} ya registrado")

        return self.repository.save(user_data)

    def get_user(self, idusuario: int) -> Optional[Usuario]:
        return self.repository.find_by_id(idusuario)

    def get_all_users(self) -> List[Usuario]:
        return self.repository.find_all()

    def update_user(self, idusuario: int, user_update: UsuarioUpdate) -> Optional[Usuario]:
        return self.repository.update(idusuario, user_update)

    def delete_user(self, idusuario: int) -> bool:
        return self.repository.delete(idusuario)

