from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from config.conn_bdd import Base

class Empresa(Base):
    __tablename__ = "empresas"

    id_empresa = Column(Integer, primary_key=True, autoincrement=True)
    empresa_codigo = Column(String(10), nullable=False)
    empresa_estado = Column(Integer, nullable=False)
    empresa_nombre = Column(String(100), nullable=False)
    empresa_contacto = Column(Integer, ForeignKey("users.id_user"), nullable=False)
    empresa_telefono = Column(String(20), nullable=True)
    empresa_direccion = Column(String(150), nullable=True)

    contacto = relationship("User", back_populates="empresas")
