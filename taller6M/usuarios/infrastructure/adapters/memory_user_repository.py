from typing import List, Optional
from usuarios.domain.user_entidad import Usuario, UsuarioCreate, UsuarioUpdate


class MemoryUserRepository:  #No usa base de datos, Guarda los datos en memoria (listas de Python)
    def __init__(self):
        self.usuarios: List[Usuario] = []
        self.next_id = 1

    #Métodos básicos que utilizan los nombres establecidos
    def create(self, usuario_data: UsuarioCreate) -> Usuario:
        usuario = Usuario(
            idusuario=self.next_id,
            nombre=usuario_data.nombre,
            email=usuario_data.email,
        )
        self.usuarios.append(usuario) #Guarda el usuario en memoria
        self.next_id += 1   #incrementa el id
        return usuario  #devuelve el usuario creado

    def get_all(self) -> List[Usuario]:
        return list(self.usuarios)

    def get_by_id(self, idusuario: int) -> Optional[Usuario]:
        for usuario in self.usuarios:
            if usuario.idusuario == int(idusuario):
                return usuario
        return None

    def update(self, idusuario: int, usuario_data: UsuarioUpdate) -> Optional[Usuario]:
        usuario = self.get_by_id(idusuario)
        if usuario:
            if usuario_data.nombre is not None:
                usuario.nombre = usuario_data.nombre
            if usuario_data.email is not None:
                usuario.email = usuario_data.email
            return usuario
        return None

    def delete(self, idusuario: int) -> bool:
        usuario = self.get_by_id(idusuario)
        if usuario:
            self.usuarios.remove(usuario)
            return True
        return False

    #Métodos de adaptador para que coincidan con nombres de interfaz más antiguos o esperados
    def find_all(self) -> List[Usuario]:
        return self.get_all()

    def find_by_id(self, idusuario) -> Optional[Usuario]:
        try:
            return self.get_by_id(int(idusuario))
        except Exception:
            return None

    def save(self, usuario_data: UsuarioCreate) -> Usuario:
        return self.create(usuario_data)

    def find_by_email(self, email: str) -> List[Usuario]:
        return [u for u in self.usuarios if u.email == email]