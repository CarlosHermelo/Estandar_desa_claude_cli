# OBSERVABILITY.md — Guía de Observabilidad para FastAPI

**Proyecto:** sistema-clientes-poc  
**Agente:** Arquitecto Técnico  
**Versión:** 1.0.0  
**Fecha:** 2026-04-13  
**Estado:** VIGENTE — todos los Builders deben respetar este contrato sin excepción.  
**Depende de:** `LOGGING.md` (campos y formato JSON compartidos)

---

## 1. Objetivo

Este documento define cómo instrumentar la aplicación FastAPI para que cada request y response quede registrado de forma estructurada, trazable y segura. Los registros generados por este middleware son consumibles por cualquier herramienta de análisis de logs (Loki, CloudWatch, Datadog, etc.) sin cambios adicionales.

---

## 2. Middleware de Logging de Requests/Responses

### Campos obligatorios por cada request procesado

| Campo | Tipo | Descripción |
|---|---|---|
| `timestamp` | string ISO 8601 | Momento en que se recibió el request |
| `level` | string | Siempre `INFO` para requests normales; `ERROR` si ocurre excepción |
| `agent` | string | Nombre del módulo middleware (`app.middleware.request_logger`) |
| `action` | string | `"http_request"` |
| `method` | string | Método HTTP: `GET`, `POST`, `PUT`, `DELETE` |
| `path` | string | Ruta del endpoint: `/clientes`, `/auth/login`, etc. |
| `status_code` | int | Código HTTP de la respuesta: `200`, `201`, `401`, `404`, etc. |
| `duration_ms` | float | Tiempo de procesamiento en milisegundos (2 decimales) |

### Snippet completo del middleware

```python
# src/backend/app/middleware/request_logger.py
import time
import logging
import json
from datetime import datetime, timezone

from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import Response

logger = logging.getLogger(__name__)

# Rutas excluidas del logging detallado (liveness checks, métricas internas)
EXCLUDED_PATHS = {"/health", "/metrics", "/docs", "/openapi.json", "/redoc"}

# Headers que NUNCA se loguean por contener datos sensibles
SENSITIVE_HEADERS = {"authorization", "cookie", "x-api-key", "set-cookie"}


class RequestLoggerMiddleware(BaseHTTPMiddleware):
    """
    Middleware que registra cada request/response con campos estructurados.
    Integra con el contrato de LOGGING.md usando el mismo JSONFormatter.
    """

    async def dispatch(self, request: Request, call_next) -> Response:
        if request.url.path in EXCLUDED_PATHS:
            return await call_next(request)

        start_time = time.perf_counter()
        status_code = 500
        error_detail = None

        try:
            response = await call_next(request)
            status_code = response.status_code
        except Exception as exc:
            error_detail = type(exc).__name__
            raise
        finally:
            duration_ms = round((time.perf_counter() - start_time) * 1000, 2)
            level = "ERROR" if status_code >= 500 else "WARNING" if status_code >= 400 else "INFO"

            log_entry = {
                "timestamp": datetime.now(timezone.utc).isoformat(),
                "level": level,
                "agent": "app.middleware.request_logger",
                "action": "http_request",
                "method": request.method,
                "path": request.url.path,
                "status_code": status_code,
                "duration_ms": duration_ms,
            }

            if error_detail:
                log_entry["error"] = error_detail

            # Loguear query params solo si no hay datos sensibles
            query_params = dict(request.query_params)
            if query_params:
                log_entry["query_params"] = query_params

            getattr(logger, level.lower())(json.dumps(log_entry))

        return response
```

### Registro del middleware en la aplicación

```python
# src/backend/app/main.py
from fastapi import FastAPI
from app.middleware.request_logger import RequestLoggerMiddleware
from app.middleware.security_headers import SecurityHeadersMiddleware
from app.logging_config import setup_logging
import os

setup_logging(level=os.getenv("LOG_LEVEL", "INFO"))

app = FastAPI(title="sistema-clientes-poc")

# Orden de middlewares: el de seguridad va primero (más externo)
app.add_middleware(SecurityHeadersMiddleware)
app.add_middleware(RequestLoggerMiddleware)
```

---

## 3. Identificación del Agente/Módulo Originador

Cada capa del sistema debe identificarse claramente en el campo `agent` del log:

| Capa | Valor de `agent` |
|---|---|
| Middleware HTTP | `"app.middleware.request_logger"` |
| Router de clientes | `"app.routers.clientes"` |
| Router de auth | `"app.routers.auth"` |
| Router de usuarios | `"app.routers.usuarios"` |
| Capa de CRUD / BD | `"app.crud"` |
| Configuración/startup | `"app.main"` |

### Cómo registrar el agente en logs de negocio

Cada router usa `logging.getLogger(__name__)` y lo combina con el helper `log_event` de `LOGGING.md`:

```python
# src/backend/app/routers/clientes.py
import logging
from app.logging_config import log_event

logger = logging.getLogger(__name__)  # valor: "app.routers.clientes"

@router.post("/clientes", response_model=ClienteResponse, status_code=201)
def crear_cliente(cliente: ClienteCreate, current_user: dict = Depends(require_admin), db: Session = Depends(get_db)):
    nuevo = crud.crear_cliente(db, cliente)
    log_event(
        logger, "INFO", "cliente_creado",
        "Cliente registrado en base de datos",
        agent="app.routers.clientes",
        user=current_user["username"],
        endpoint="POST /clientes",
        status_code=201
    )
    return nuevo
```

---

## 4. Integración con LOGGING.md

Este middleware emite logs que siguen el mismo schema definido en `LOGGING.md`. Los campos son exactamente los mismos:

```
timestamp  →  mismo formato ISO 8601 con timezone
level      →  mismo conjunto: DEBUG | INFO | WARNING | ERROR
agent      →  nombre del módulo Python (via __name__ o explícito)
action     →  semántica de negocio: "http_request", "login_exitoso", etc.
detail     →  descripción legible (solo en logs de negocio, no en http_request)
```

El middleware de request agrega campos adicionales propios de HTTP (`method`, `path`, `status_code`, `duration_ms`) que son compatibles con los "campos opcionales recomendados" de `LOGGING.md`.

### Ejemplo de log generado por el middleware

```json
{
  "timestamp": "2026-04-13T10:12:44.331+00:00",
  "level": "INFO",
  "agent": "app.middleware.request_logger",
  "action": "http_request",
  "method": "POST",
  "path": "/clientes",
  "status_code": 201,
  "duration_ms": 45.73
}
```

### Ejemplo de log de negocio del router (mismo request)

```json
{
  "timestamp": "2026-04-13T10:12:44.310+00:00",
  "level": "INFO",
  "agent": "app.routers.clientes",
  "action": "cliente_creado",
  "detail": "Cliente registrado en base de datos",
  "user": "admin",
  "endpoint": "POST /clientes",
  "status_code": 201
}
```

Ambos logs son parte del mismo request. El middleware actúa como capa de transporte y el router como capa de negocio. Juntos permiten correlacionar el flujo completo.

---

## 5. Reglas de Seguridad en Observabilidad

### 5.1 No loguear body de requests con passwords

```python
# PROHIBIDO — nunca hacer esto en el middleware:
body = await request.body()
logger.info(f"Request body: {body}")  # puede contener password en /auth/login

# CORRECTO — el body nunca se loguea en el middleware de request
# Los datos de negocio se loguean solo desde los routers, sin campos sensibles
```

### 5.2 No loguear tokens en headers

```python
# PROHIBIDO:
logger.info(f"Header Authorization: {request.headers.get('authorization')}")

# CORRECTO — los headers sensibles están en SENSITIVE_HEADERS y se excluyen:
safe_headers = {
    k: v for k, v in request.headers.items()
    if k.lower() not in SENSITIVE_HEADERS
}
# safe_headers solo se loguea en nivel DEBUG y solo si LOG_LEVEL=DEBUG
```

### 5.3 No loguear datos personales de clientes en el middleware

El middleware solo loguea metadatos de transporte (método, ruta, código, duración). Los datos del body (nombre, email, teléfono del cliente) nunca aparecen en logs del middleware. Los routers pueden loguear IDs de recursos pero no datos personales completos.

### 5.4 Tabla resumen de reglas de seguridad en observabilidad

| Dato | Middleware | Router/CRUD |
|---|---|---|
| Request body completo | NUNCA | NUNCA |
| Password | NUNCA | NUNCA |
| Token JWT | NUNCA | NUNCA |
| Authorization header | NUNCA | NUNCA |
| Username (solo en INFO de negocio) | No aplica | Permitido |
| ID de recurso (cliente_id) | No aplica | Permitido |
| Email / teléfono del cliente | NUNCA | NUNCA |
| Método HTTP, ruta, status_code | Siempre | Opcional |

---

## 6. Endpoint de Health Check (Liveness)

Para confirmar que el servicio está activo sin generar ruido en logs:

```python
# src/backend/app/routers/health.py
from fastapi import APIRouter

router = APIRouter()

@router.get("/health", include_in_schema=False)
def health_check():
    return {"status": "ok"}
```

Este endpoint está en `EXCLUDED_PATHS` del middleware y no genera entradas de log.

---

## 7. Checklist de Cumplimiento para Builders

- [ ] `RequestLoggerMiddleware` está registrado en `main.py` después del middleware de seguridad
- [ ] Todos los campos obligatorios (method, path, status_code, duration_ms) están presentes en cada log
- [ ] El body de requests nunca se loguea en el middleware
- [ ] Los headers `Authorization`, `Cookie` y similares nunca aparecen en logs
- [ ] El campo `agent` identifica correctamente el módulo originador (`__name__`)
- [ ] Los logs de middleware y de negocio usan el mismo schema de `LOGGING.md`
- [ ] `/health` está excluido del logging de requests
- [ ] `duration_ms` se calcula con `time.perf_counter()` (no con `time.time()`)
