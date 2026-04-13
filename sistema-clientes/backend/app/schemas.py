from datetime import date
from typing import Optional
from pydantic import BaseModel, EmailStr, field_validator


class ClienteBase(BaseModel):
    nombre: str
    apellido: str
    documento: str
    email: EmailStr
    telefono: Optional[str] = None
    direccion: Optional[str] = None

    @field_validator("nombre", "apellido", "documento")
    @classmethod
    def no_vacio(cls, v: str) -> str:
        if not v or not v.strip():
            raise ValueError("El campo no puede estar vacío")
        return v.strip()


class ClienteCreate(ClienteBase):
    fecha_alta: Optional[date] = None


class ClienteUpdate(BaseModel):
    nombre: Optional[str] = None
    apellido: Optional[str] = None
    email: Optional[EmailStr] = None
    telefono: Optional[str] = None
    direccion: Optional[str] = None


class ClienteOut(ClienteBase):
    id: int
    fecha_alta: date

    model_config = {"from_attributes": True}
