from typing import List
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app import crud, schemas
from app.database import get_db

router = APIRouter(prefix="/clientes", tags=["clientes"])


@router.get("/", response_model=List[schemas.ClienteOut])
def listar_clientes(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_clientes(db, skip=skip, limit=limit)


@router.get("/buscar", response_model=List[schemas.ClienteOut])
def buscar_clientes(q: str = Query(..., min_length=1), db: Session = Depends(get_db)):
    return crud.buscar_clientes(db, q)


@router.get("/{cliente_id}", response_model=schemas.ClienteOut)
def obtener_cliente(cliente_id: int, db: Session = Depends(get_db)):
    cliente = crud.get_cliente(db, cliente_id)
    if not cliente:
        raise HTTPException(status_code=404, detail="Cliente no encontrado")
    return cliente


@router.post("/", response_model=schemas.ClienteOut, status_code=201)
def crear_cliente(data: schemas.ClienteCreate, db: Session = Depends(get_db)):
    existente = crud.get_cliente_by_documento(db, data.documento)
    if existente:
        raise HTTPException(status_code=400, detail="Ya existe un cliente con ese documento")
    return crud.crear_cliente(db, data)


@router.put("/{cliente_id}", response_model=schemas.ClienteOut)
def actualizar_cliente(
    cliente_id: int, data: schemas.ClienteUpdate, db: Session = Depends(get_db)
):
    cliente = crud.actualizar_cliente(db, cliente_id, data)
    if not cliente:
        raise HTTPException(status_code=404, detail="Cliente no encontrado")
    return cliente


@router.delete("/{cliente_id}", status_code=204)
def eliminar_cliente(cliente_id: int, db: Session = Depends(get_db)):
    eliminado = crud.eliminar_cliente(db, cliente_id)
    if not eliminado:
        raise HTTPException(status_code=404, detail="Cliente no encontrado")
