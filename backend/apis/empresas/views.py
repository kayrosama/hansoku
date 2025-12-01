from fastapi import HTTPException
from sqlalchemy.orm import Session
from models.empresas import Empresa
from apis.empresas.serializers import EmpresaCreate, EmpresaUpdate

def get_empresas(db: Session):
    return db.query(Empresa).all()

def get_empresa(db: Session, empresa_id: int):
    empresa = db.query(Empresa).filter(Empresa.id_empresa == empresa_id).first()
    if not empresa:
        raise HTTPException(status_code=404, detail="Empresa no encontrada")
    return empresa

def create_empresa(db: Session, empresa: EmpresaCreate):
    new_empresa = Empresa(**empresa.dict())
    db.add(new_empresa)
    db.commit()
    db.refresh(new_empresa)
    return new_empresa

def update_empresa(db: Session, empresa_id: int, empresa_data: EmpresaUpdate):
    empresa = get_empresa(db, empresa_id)
    for key, value in empresa_data.dict().items():
        setattr(empresa, key, value)
    db.commit()
    db.refresh(empresa)
    return empresa

def delete_empresa(db: Session, empresa_id: int):
    empresa = get_empresa(db, empresa_id)
    db.delete(empresa)
    db.commit()
    return {"status": "success", "message": "Empresa eliminada"}
