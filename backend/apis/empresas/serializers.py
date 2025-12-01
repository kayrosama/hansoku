from pydantic import BaseModel, Field, constr
from typing import Optional

class EmpresaBase(BaseModel):
    empresa_codigo: constr(max_length=10)
    empresa_estado: int = Field(..., ge=0, le=99)
    empresa_nombre: constr(min_length=3)
    empresa_contacto: int
    empresa_telefono: Optional[constr(max_length=20)] = None
    empresa_direccion: Optional[constr(max_length=150)] = None

class EmpresaCreate(EmpresaBase):
    pass

class EmpresaUpdate(EmpresaBase):
    pass

class EmpresaResponse(EmpresaBase):
    id_empresa: int

    class Config:
        orm_mode = True
