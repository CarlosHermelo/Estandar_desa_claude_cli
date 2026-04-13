import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.main import app
from app.database import Base, get_db

# Base de datos en memoria para tests
engine_test = create_engine(
    "sqlite:///:memory:", connect_args={"check_same_thread": False}
)
SessionTest = sessionmaker(autocommit=False, autoflush=False, bind=engine_test)


def override_get_db():
    db = SessionTest()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db
Base.metadata.create_all(bind=engine_test)

client = TestClient(app)

CLIENTE_BASE = {
    "nombre": "Juan",
    "apellido": "Pérez",
    "documento": "12345678",
    "email": "juan.perez@example.com",
    "telefono": "011-1234-5678",
    "direccion": "Calle Falsa 123",
}


def test_crear_cliente():
    response = client.post("/api/clientes/", json=CLIENTE_BASE)
    assert response.status_code == 201
    data = response.json()
    assert data["documento"] == CLIENTE_BASE["documento"]
    assert data["email"] == CLIENTE_BASE["email"]
    assert "id" in data


def test_documento_duplicado():
    response = client.post("/api/clientes/", json=CLIENTE_BASE)
    assert response.status_code == 400
    assert "documento" in response.json()["detail"].lower()


def test_listar_clientes():
    response = client.get("/api/clientes/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) >= 1


def test_obtener_cliente():
    response = client.get("/api/clientes/1")
    assert response.status_code == 200
    assert response.json()["id"] == 1


def test_obtener_cliente_inexistente():
    response = client.get("/api/clientes/9999")
    assert response.status_code == 404


def test_buscar_cliente():
    response = client.get("/api/clientes/buscar?q=Juan")
    assert response.status_code == 200
    resultados = response.json()
    assert any("Juan" in c["nombre"] for c in resultados)


def test_actualizar_cliente():
    response = client.put("/api/clientes/1", json={"telefono": "099-999-9999"})
    assert response.status_code == 200
    assert response.json()["telefono"] == "099-999-9999"


def test_eliminar_cliente():
    response = client.delete("/api/clientes/1")
    assert response.status_code == 204


def test_eliminar_cliente_inexistente():
    response = client.delete("/api/clientes/9999")
    assert response.status_code == 404
