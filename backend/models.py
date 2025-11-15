from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, func
from sqlalchemy.orm import relationship
from .database import Base, engine

# -------------------------------
# MODELO: Usuario
# -------------------------------
class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False)
    correo = Column(String(120), unique=True, nullable=False)
    contrasena = Column(String(255), nullable=False)

    # Relación con Conversaciones
    conversaciones = relationship("Conversacion", back_populates="usuario")


# -------------------------------
# MODELO: Conversacion
# -------------------------------
class Conversacion(Base):
    __tablename__ = "conversaciones"

    id = Column(Integer, primary_key=True, index=True)
    mensaje_usuario = Column(String, nullable=False)
    respuesta_ia = Column(String, nullable=False)
    fecha = Column(DateTime(timezone=True), server_default=func.getdate())
    usuario_id = Column(Integer, ForeignKey("usuarios.id"), nullable=True)

    # Relación con Usuario
    usuario = relationship("Usuario", back_populates="conversaciones")


# -------------------------------
# CREACIÓN DE TABLAS
# -------------------------------
if __name__ == "__main__":
    Base.metadata.create_all(bind=engine)
    print("Tablas creadas correctamente en la base de datos assistant_mini_ia.")

