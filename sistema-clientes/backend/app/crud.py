from datetime import date
from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import or_

from app import models, schemas


def get_cliente(db: Session, cliente_id: int) -> Optional[models.Cliente]:
    return db.query(models.Cliente).filter(models.Cliente.id == cliente_id).first()


def get_cliente_by_documento(db: Session, documento: str) -> Optional[models.Cliente]:
    return db.query(models.Cliente).filter(models.Cliente.documento == documento).first()


def get_clientes(db: Session, skip: int = 0, limit: int = 100) -> List[models.Cliente]:
    return db.query(models.Cliente).offset(skip).limit(limit).all()


def buscar_clientes(db: Session, q: str) -> List[models.Cliente]:
    term = f"%{q}%"
    return db.query(models.Cliente).filter(
        or_(
            models.Cliente.nombre.ilike(term),
            models.Cliente.apellido.ilike(term),
            models.Cliente.documento.ilike(term),
            models.Cliente.email.ilike(term),
        )
    ).all()


def crear_cliente(db: Session, data: schemas.ClienteCreate) -> models.Cliente:
    cliente = models.Cliente(
        nombre=data.nombre,
        apellido=data.apellido,
        documento=data.documento,
        email=data.email,
        telefono=data.telefono,
        direccion=data.direccion,
        fecha_alta=data.fecha_alta or date.today(),
    )
    db.add(cliente)
    db.commit()
    db.refresh(cliente)
    return cliente


def actualizar_cliente(
    db: Session, cliente_id: int, data: schemas.ClienteUpdate
) -> Optional[models.Cliente]:
    cliente = get_cliente(db, cliente_id)
    if not cliente:
        return None
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(cliente, field, value)
    db.commit()
    db.refresh(cliente)
    return cliente


def eliminar_cliente(db: Session, cliente_id: int) -> bool:
    cliente = get_cliente(db, cliente_id)
    if not cliente:
        return False
    db.delete(cliente)
    db.commit()
    return True
