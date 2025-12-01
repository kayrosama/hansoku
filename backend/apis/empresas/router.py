from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from config.conn_bdd import get_db
from apis.empresas.views import get_empresas, get_empresa, create_empresa, update_empresa, delete_empresa
from apis.empresas.serializers import EmpresaCreate, EmpresaUpdate, EmpresaResponse
from typing import List

router = APIRouter(prefix="/empresas", tags=["Empresas"])

@router.get("/", response_model=List[EmpresaResponse])
def listar_empresas(db: Session = Depends(get_db)):
    return get_empresas(db)

@router.get("/{empresa_id}", response_model=EmpresaResponse)
def obtener_empresa(empresa_id: int, db: Session = Depends(get_db)):
    return get_empresa(db, empresa_id)

@router.post("/", response_model=EmpresaResponse)
def crear_empresa(empresa: EmpresaCreate, db: Session = Depends(get_db)):
    return create_empresa(db, empresa)

@router.put("/{empresa_id}", response_model=EmpresaResponse)
def actualizar_empresa(empresa_id: int, empresa: EmpresaUpdate, db: Session = Depends(get_db)):
    return update_empresa(db, empresa_id, empresa)

@router.delete("/{empresa_id}")
def eliminar_empresa(empresa_id: int, db: Session = Depends(get_db)):
    return delete_empresa(db, empresa_id)
