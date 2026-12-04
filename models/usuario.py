
# Importar herramientas de SQLAlchemy
from sqlalchemy import Column, Integer, String

# Importar la Base del proyecto
from core.database import Base


# Modelo de usuarios
class Usuario(Base):

    __tablename__ = "usuarios"

    # Identificador
    id = Column(Integer, primary_key=True, index=True)

    # Nombre de usuario único
    username = Column(String(50), unique=True, nullable=False)

    # Contraseña almacenada como hash bcrypt
    password_hash = Column(String(255), nullable=False)

    # Rol: gerente o mecanico
    rol = Column(String(20), nullable=False)
