# Skill: generar-tests

## Descripción
Genera tests pytest a partir de la definición de un endpoint o componente. Usado por QA y Builder Backend para asegurar cobertura automática.

## Cuándo se activa
Cuando el Builder Backend termina de implementar un endpoint y no incluyó tests, o cuando el QA detecta cobertura insuficiente.

## Framework
- pytest
- httpx (para testing de FastAPI con TestClient)
- Comando: `python -m pytest`

## Lógica
1. Leer la definición del endpoint (router, schema, modelo)
2. Identificar casos a testear:
   - Happy path (caso exitoso)
   - Validación de inputs inválidos
   - Autenticación requerida (401 sin token)
   - Autorización por rol (403 sin permisos)
   - Not found (404)
3. Generar archivo de test en `src/backend/tests/`

## Plantilla de test generado
```python
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_[endpoint]_exitoso():
    # Arrange
    # Act
    response = client.get("/[endpoint]", headers={"Authorization": "Bearer [token_test]"})
    # Assert
    assert response.status_code == 200

def test_[endpoint]_sin_auth():
    response = client.get("/[endpoint]")
    assert response.status_code == 401

def test_[endpoint]_sin_permisos():
    # Con token de usuario que no tiene el rol requerido
    assert response.status_code == 403
```

## Output
Archivo de tests generado en `src/backend/tests/test_[nombre].py`
