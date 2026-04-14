# LOGGING.md — Contrato de Logging Estructurado

**Proyecto:** sistema-clientes-poc  
**Agente:** Arquitecto Técnico  
**Versión:** 1.0.0  
**Fecha:** 2026-04-13  
**Estado:** VIGENTE — todos los Builders deben respetar este contrato sin excepción.

---

## 1. Formato Obligatorio: JSON Estructurado

Todos los logs del sistema deben emitirse en formato JSON. No se permiten logs en texto plano (f-strings, `print()`, concatenaciones, etc.).

### Campos obligatorios

| Campo | Tipo | Descripción | Ejemplo |
|---|---|---|---|
| `timestamp` | string ISO 8601 con timezone | Momento del evento | `"2026-04-13T10:00:00.123+00:00"` |
| `level` | string | Nivel de severidad | `"INFO"` |
| `agent` | string | Módulo o agente que originó el evento | `"builder-backend"` |
| `action` | string | Acción semántica realizada | `"login_exitoso"` |
| `detail` | string o dict | Descripción adicional del evento | `"Usuario admin autenticado"` |

### Campos opcionales recomendados

| Campo | Tipo | Descripción |
|---|---|---|
| `user` | string | Username (nunca el ID de sesión ni el token) |
| `endpoint` | string | Ruta del endpoint involucrado |
| `status_code` | int | Código HTTP de la respuesta |
| `duration_ms` | float | Duración de la operación en milisegundos |
| `error` | string | Tipo de excepción (sin stacktrace completo en INFO/WARNING) |

---

## 2. Niveles de Log Permitidos

| Nivel | Cuándo usarlo |
|---|---|
| `DEBUG` | Información de diagnóstico detallada. Solo en entorno de desarrollo. No se activa en producción. |
| `INFO` | Operaciones normales del sistema: login, creación/lectura de recursos, inicio de servicios. |
| `WARNING` | Situaciones inesperadas pero recuperables: login fallido, recurso no encontrado, validación rechazada. |
| `ERROR` | Errores que interrumpen una operación: falla de BD, excepción no manejada, error de configuración. |

**Regla:** en producción el nivel mínimo es `INFO`. El nivel `DEBUG` solo se activa con la variable de entorno `LOG_LEVEL=DEBUG`.

---

## 3. Datos Prohibidos en Logs

Los siguientes datos **nunca** deben aparecer en ningún log, bajo ninguna circunstancia:

| Categoría | Ejemplos concretos prohibidos |
|---|---|
| Passwords / credenciales | `password`, `password_hash`, `secret`, `pin` |
| Tokens de autenticación | `access_token`, `bearer <valor>`, cualquier JWT completo |
| Datos personales sensibles (PII) | Número de documento, fecha de nacimiento, datos bancarios |
| Secrets de configuración | `JWT_SECRET_KEY`, claves de API externas |
| Stacktraces completos en INFO | Solo en `ERROR` o `DEBUG`; en otros niveles usar `error_type` |

### Anti-patrón prohibido

```python
# NUNCA hacer esto:
logger.info(f"Login intento con password={request.password}")
logger.info(f"Token generado: {access_token}")
logger.error(f"Error: {str(e)}", exc_info=True)  # en nivel INFO/WARNING
```

---

## 4. Nombre del Logger

Cada módulo Python usa su propio logger instanciado con `__name__`. Esto garantiza que los logs sean trazables al módulo exacto que los originó.

```python
import logging
logger = logging.getLogger(__name__)
```

El campo `agent` en el JSON de log debe reflejar el nombre del módulo o del agente de negocio (no el nombre técnico del logger de Python en todos los casos — ver sección 5).

---

## 5. Configuración del Logger en Python

### Clase JSONFormatter

```python
# src/backend/app/logging_config.py
import logging
import json
from datetime import datetime, timezone

class JSONFormatter(logging.Formatter):
    """Formateador que emite cada log como una línea JSON."""

    def format(self, record: logging.LogRecord) -> str:
        log_entry = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "level": record.levelname,
            "agent": getattr(record, "agent", record.name),
            "action": getattr(record, "action", "log"),
            "detail": record.getMessage(),
        }
        # Campos opcionales: se agregan solo si existen en el record
        for optional_field in ("user", "endpoint", "status_code", "duration_ms", "error"):
            value = getattr(record, optional_field, None)
            if value is not None:
                log_entry[optional_field] = value

        if record.exc_info:
            log_entry["exception"] = self.formatException(record.exc_info)

        return json.dumps(log_entry, ensure_ascii=False)


def setup_logging(level: str = "INFO") -> None:
    """Configura el logger raíz del proyecto con formato JSON."""
    handler = logging.StreamHandler()
    handler.setFormatter(JSONFormatter())

    root_logger = logging.getLogger()
    root_logger.setLevel(getattr(logging, level.upper(), logging.INFO))
    root_logger.handlers = [handler]  # elimina handlers existentes para evitar duplicados
```

### Inicialización en main.py

```python
# src/backend/app/main.py
import os
from app.logging_config import setup_logging

setup_logging(level=os.getenv("LOG_LEVEL", "INFO"))
```

### Helper para logs enriquecidos

```python
# src/backend/app/logging_config.py (continuación)
import logging

def get_logger(name: str) -> logging.Logger:
    return logging.getLogger(name)

def log_event(
    logger: logging.Logger,
    level: str,
    action: str,
    detail: str,
    agent: str = "builder-backend",
    **extra_fields
) -> None:
    """Emite un log enriquecido con campos estructurados."""
    extra = {"agent": agent, "action": action, **extra_fields}
    log_fn = getattr(logger, level.lower(), logger.info)
    log_fn(detail, extra=extra)
```

---

## 6. Ejemplos de Log Entries Reales del Proyecto

### 6.1 Login exitoso

```json
{
  "timestamp": "2026-04-13T10:05:00.412+00:00",
  "level": "INFO",
  "agent": "builder-backend",
  "action": "login_exitoso",
  "detail": "Autenticación completada",
  "user": "admin",
  "endpoint": "POST /auth/login"
}
```

```python
log_event(logger, "INFO", "login_exitoso", "Autenticación completada",
          user=username, endpoint="POST /auth/login")
```

---

### 6.2 Login fallido (credenciales incorrectas)

```json
{
  "timestamp": "2026-04-13T10:06:12.890+00:00",
  "level": "WARNING",
  "agent": "builder-backend",
  "action": "login_fallido",
  "detail": "Credenciales inválidas",
  "user": "operador1",
  "endpoint": "POST /auth/login"
}
```

```python
log_event(logger, "WARNING", "login_fallido", "Credenciales inválidas",
          user=username, endpoint="POST /auth/login")
```

---

### 6.3 Cliente creado exitosamente

```json
{
  "timestamp": "2026-04-13T10:12:44.331+00:00",
  "level": "INFO",
  "agent": "builder-backend",
  "action": "cliente_creado",
  "detail": "Cliente registrado en base de datos",
  "user": "admin",
  "endpoint": "POST /clientes",
  "status_code": 201
}
```

```python
log_event(logger, "INFO", "cliente_creado", "Cliente registrado en base de datos",
          user=current_user["username"], endpoint="POST /clientes", status_code=201)
```

---

### 6.4 Cliente no encontrado

```json
{
  "timestamp": "2026-04-13T10:15:30.001+00:00",
  "level": "WARNING",
  "agent": "builder-backend",
  "action": "cliente_no_encontrado",
  "detail": "Recurso no existe para el ID solicitado",
  "user": "operador1",
  "endpoint": "GET /clientes/99",
  "status_code": 404
}
```

```python
log_event(logger, "WARNING", "cliente_no_encontrado", "Recurso no existe para el ID solicitado",
          user=current_user["username"], endpoint=f"GET /clientes/{cliente_id}", status_code=404)
```

---

### 6.5 Error de base de datos

```json
{
  "timestamp": "2026-04-13T10:20:05.772+00:00",
  "level": "ERROR",
  "agent": "builder-backend",
  "action": "error_base_de_datos",
  "detail": "Falla al persistir cliente en SQLite",
  "endpoint": "POST /clientes",
  "error": "OperationalError"
}
```

```python
log_event(logger, "ERROR", "error_base_de_datos", "Falla al persistir cliente en SQLite",
          endpoint="POST /clientes", error=type(exc).__name__)
```

---

## 7. Checklist de Cumplimiento para Builders

- [ ] Todos los módulos usan `logging.getLogger(__name__)`
- [ ] `setup_logging()` se llama una sola vez en `main.py`
- [ ] Ningún log contiene passwords, tokens, ni PII
- [ ] Los niveles se usan según la tabla de la sección 2
- [ ] El campo `action` usa un verbo semántico del negocio (no genérico como "error" o "ok")
- [ ] En entorno local, `LOG_LEVEL=DEBUG` se puede activar sin modificar código
- [ ] No hay llamadas a `print()` en código de producción
