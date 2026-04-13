from datetime import date
from sqlalchemy import Column, Integer, String, Date
from app.database import Base


class Cliente(Base):
    __tablename__ = "clientes"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False)
    apellido = Column(String(100), nullable=False)
    documento = Column(String(20), nullable=False, unique=True, index=True)
    email = Column(String(150), nullable=False)
    telefono = Column(String(30))
    direccion = Column(String(255))
    fecha_alta = Column(Date, default=date.today)
