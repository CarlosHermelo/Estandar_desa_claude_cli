# SECURITY.md — Contrato de Seguridad

**Proyecto:** sistema-clientes-poc  
**Agente:** Arquitecto Técnico  
**Versión:** 1.0.0  
**Fecha:** 2026-04-13  
**Estado:** VIGENTE — todos los Builders deben respetar este contrato sin excepción.

---

## 1. Configuración JWT

### Algoritmo y parámetros

| Parámetro | Valor obligatorio |
|---|---|
| Algoritmo | `HS256` |
| Expiración | `60` minutos (configurable vía `JWT_EXPIRE_MINUTES`) |
| Tipo de token | Bearer (HTTP Authorization header) |
| Refresh tokens | NO — fuera del alcance de este POC |

### Carga del secret desde .env

El secret **nunca** se hardcodea en el código fuente. Se carga exclusivamente desde `.env` mediante `python-dotenv`:

```python
# src/backend/app/config.py
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    JWT_SECRET_KEY: str
    JWT_ALGORITHM: str = "HS256"
    JWT_EXPIRE_MINUTES: int = 60
    DATABASE_URL: str = "sqlite:///./data/clientes.db"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()
```

### Generación y verificación de tokens

```python
# src/backend/app/auth/jwt.py
from datetime import datetime, timedelta, timezone
from jose import JWTError, jwt
from app.config import settings

def create_access_token(data: dict) -> str:
    payload = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes=settings.JWT_EXPIRE_MINUTES)
    payload.update({"exp": expire})
    return jwt.encode(payload, settings.JWT_SECRET_KEY, algorithm=settings.JWT_ALGORITHM)

def decode_access_token(token: str) -> dict:
    try:
        payload = jwt.decode(token, settings.JWT_SECRET_KEY, algorithms=[settings.JWT_ALGORITHM])
        return payload
    except JWTError:
        raise HTTPException(status_code=401, detail="Token inválido o expirado")
```

El payload del token incluye obligatoriamente: `sub` (username), `rol` (admin|usuario), `exp`.

---

## 2. Validación de Inputs con Pydantic

**Regla:** Todo endpoint que reciba datos del cliente DEBE validar mediante un schema Pydantic. Ningún endpoint acepta `dict` crudo ni `Request.json()` directo.

### Ejemplo de schemas obligatorios

```python
# src/backend/app/schemas.py
from pydantic import BaseModel, EmailStr, Field, field_validator
import re

class ClienteCreate(BaseModel):
    nombre: str = Field(..., min_length=2, max_length=100)
    email: EmailStr
    telefono: str = Field(..., pattern=r"^\+?[0-9]{7,15}$")
    activo: bool = True

    @field_validator("nombre")
    @classmethod
    def nombre_no_vacio(cls, v: str) -> str:
        if not v.strip():
            raise ValueError("El nombre no puede ser solo espacios")
        return v.strip()

class ClienteResponse(BaseModel):
    id: int
    nombre: str
    email: str
    telefono: str
    activo: bool

    model_config = {"from_attributes": True}

class LoginRequest(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    password: str = Field(..., min_length=8, max_length=128)

class LoginResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    rol: str

class UsuarioCreate(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    password: str = Field(..., min_length=8, max_length=128)
    rol: str = Field(..., pattern=r"^(admin|usuario)$")
```

### Reglas Pydantic adicionales
- Usar `EmailStr` para todos los campos de email (requiere `pydantic[email]`).
- Usar `Field(..., pattern=...)` para validar formatos (teléfonos, roles, etc.).
- Los schemas de respuesta (`*Response`) nunca exponen campos sensibles (password_hash, etc.).

---

## 3. Headers de Seguridad HTTP Obligatorios

Todos los responses deben incluir los siguientes headers. Se implementan como middleware global en FastAPI:

```python
# src/backend/app/middleware/security_headers.py
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request

class SecurityHeadersMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        response = await call_next(request)
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["X-XSS-Protection"] = "1; mode=block"
        response.headers["Strict-Transport-Security"] = "max-age=63072000; includeSubDomains"
        response.headers["Cache-Control"] = "no-store"
        return response
```

Registro en la app principal:

```python
# src/backend/app/main.py
from app.middleware.security_headers import SecurityHeadersMiddleware

app = FastAPI()
app.add_middleware(SecurityHeadersMiddleware)
```

| Header | Valor obligatorio | Propósito |
|---|---|---|
| `X-Content-Type-Options` | `nosniff` | Previene MIME sniffing |
| `X-Frame-Options` | `DENY` | Previene clickjacking |
| `X-XSS-Protection` | `1; mode=block` | Protección básica XSS |
| `Strict-Transport-Security` | `max-age=63072000` | Fuerza HTTPS (cuando aplique) |
| `Cache-Control` | `no-store` | Evita caché de datos sensibles |

---

## 4. Definición de Roles y Validación con Dependencies

### Roles válidos

| Rol | Descripción |
|---|---|
| `admin` | Acceso total: CRUD completo de clientes y usuarios |
| `usuario` | Solo lectura de clientes; sin acceso a gestión de usuarios |

### Dependency para obtener el usuario actual

```python
# src/backend/app/auth/dependencies.py
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from app.auth.jwt import decode_access_token

bearer_scheme = HTTPBearer()

def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme)
) -> dict:
    token = credentials.credentials
    payload = decode_access_token(token)
    username = payload.get("sub")
    rol = payload.get("rol")
    if not username or not rol:
        raise HTTPException(status_code=401, detail="Token con estructura inválida")
    return {"username": username, "rol": rol}

def require_admin(current_user: dict = Depends(get_current_user)) -> dict:
    if current_user["rol"] != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Acceso denegado: se requiere rol admin"
        )
    return current_user

def require_usuario(current_user: dict = Depends(get_current_user)) -> dict:
    if current_user["rol"] not in ("admin", "usuario"):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Acceso denegado: se requiere autenticación"
        )
    return current_user
```

### Uso en endpoints

```python
# Solo admin puede crear clientes
@router.post("/clientes", response_model=ClienteResponse)
def crear_cliente(
    cliente: ClienteCreate,
    current_user: dict = Depends(require_admin)
):
    ...

# admin y usuario pueden leer clientes
@router.get("/clientes", response_model=list[ClienteResponse])
def listar_clientes(
    current_user: dict = Depends(require_usuario)
):
    ...
```

---

## 5. Manejo de Passwords (bcrypt)

### Reglas obligatorias
- Las passwords se almacenan **siempre** como hash bcrypt. Nunca en texto plano.
- La comparación se realiza con `bcrypt.checkpw()` — nunca comparando strings directamente.
- Las passwords **nunca** aparecen en logs, respuestas de API ni mensajes de error.
- Los schemas de respuesta (`UsuarioResponse`) no incluyen `password_hash`.

```python
# src/backend/app/auth/password.py
import bcrypt

def hash_password(plain_password: str) -> str:
    salt = bcrypt.gensalt(rounds=12)
    return bcrypt.hashpw(plain_password.encode("utf-8"), salt).decode("utf-8")

def verify_password(plain_password: str, hashed: str) -> bool:
    return bcrypt.checkpw(
        plain_password.encode("utf-8"),
        hashed.encode("utf-8")
    )
```

### Anti-patrones prohibidos

```python
# PROHIBIDO — nunca hacer esto:
logger.info(f"Usuario {username} con password {password}")   # log de password
user.password = plain_password                                # almacenar texto plano
if user.password == request.password:                         # comparar strings directos
```

---

## 6. Gestión de Secrets

| Regla | Detalle |
|---|---|
| Única fuente | Solo desde `.env` vía `pydantic_settings.BaseSettings` |
| No hardcodear | Ningún secret en código fuente, comentarios ni docstrings |
| No en logs | Ningún valor de `.env` aparece en logs |
| No en git | `.env` está en `.gitignore`; se commitea solo `.env.example` |
| No en respuestas | Ningún endpoint expone valores de configuración interna |

El archivo `.env.example` (sí permitido en git) contiene solo los nombres de variables con valores de ejemplo no reales:

```
JWT_SECRET_KEY=CAMBIAR_EN_PRODUCCION_minimo_32_caracteres
JWT_ALGORITHM=HS256
JWT_EXPIRE_MINUTES=60
DATABASE_URL=sqlite:///./data/clientes.db
```

---

## 7. Tabla de Control de Acceso por Endpoint

| Endpoint | Método | Rol requerido | Dependency a usar |
|---|---|---|---|
| `/auth/login` | POST | Ninguno (público) | — |
| `/clientes` | GET | admin, usuario | `require_usuario` |
| `/clientes/{id}` | GET | admin, usuario | `require_usuario` |
| `/clientes` | POST | admin | `require_admin` |
| `/clientes/{id}` | PUT | admin | `require_admin` |
| `/clientes/{id}` | DELETE | admin | `require_admin` |
| `/usuarios` | GET | admin | `require_admin` |
| `/usuarios` | POST | admin | `require_admin` |

---

## 8. Checklist de Cumplimiento para Builders

Antes de hacer merge, el Builder debe verificar:

- [ ] Ningún secret hardcodeado en el código
- [ ] Todos los endpoints con datos de entrada usan schema Pydantic
- [ ] Los schemas de respuesta no exponen `password_hash` ni secrets
- [ ] Todas las rutas protegidas usan `require_admin` o `require_usuario`
- [ ] El middleware `SecurityHeadersMiddleware` está registrado
- [ ] Las passwords se hashean con bcrypt antes de guardar
- [ ] No hay passwords ni tokens en ningún log
- [ ] `.env` está en `.gitignore`
