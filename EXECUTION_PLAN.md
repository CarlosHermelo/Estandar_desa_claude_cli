# EXECUTION_PLAN.md — IT-1: Especificación formal + contratos técnicos

**Estado:** COMPLETADO — aprobado y ejecutado el 2026-04-13
**Generado por:** Orquestador
**Fecha:** 2026-04-13

---

## Objetivo de IT-1

Producir los contratos técnicos formales que los Builders (IT-2 y IT-3) deben respetar.
Al finalizar IT-1, el proyecto tendrá definidos: seguridad, logging y observabilidad.

---

## Agentes involucrados

| Agente | Acción | Output esperado |
|---|---|---|
| Orquestador | Coordina y valida | EXECUTION_PLAN.md (este archivo) |
| Arquitecto Técnico | Genera contratos técnicos | SECURITY.md, LOGGING.md, OBSERVABILITY.md |

---

## Pasos de ejecución

### Paso 1 — Orquestador: Generar EXECUTION_PLAN.md
- **Estado:** COMPLETADO
- **Output:** Este archivo
- **Requiere aprobación humana antes de continuar**

### Paso 2 — Arquitecto Técnico: Generar SECURITY.md
- **Input:** PLANNING.md, CONTEXT.md
- **Output:** `artifacts/SECURITY.md`
- **Contenido mínimo:**
  - Algoritmo JWT: HS256, expiración configurable via `.env`
  - Validación de inputs: Pydantic en todos los endpoints
  - Headers de seguridad: `X-Content-Type-Options`, `X-Frame-Options`
  - Roles: `admin` / `usuario` validados por decorador en cada endpoint
  - Secrets en `.env`: `JWT_SECRET_KEY`, `DATABASE_URL`
  - Regla: nunca loguear tokens ni passwords

### Paso 3 — Arquitecto Técnico: Generar LOGGING.md
- **Input:** PLANNING.md, CONTEXT.md
- **Output:** `artifacts/LOGGING.md`
- **Contenido mínimo:**
  - Formato: JSON estructurado
  - Campos obligatorios: `timestamp`, `level`, `agent`, `action`, `detail`
  - Niveles: `DEBUG`, `INFO`, `WARNING`, `ERROR`
  - Prohibición: no loguear datos sensibles (passwords, tokens, PII)
  - Logger name: nombre del módulo Python

### Paso 4 — Arquitecto Técnico: Generar OBSERVABILITY.md
- **Input:** PLANNING.md, CONTEXT.md
- **Output:** `artifacts/OBSERVABILITY.md`
- **Contenido mínimo:**
  - Middleware de logging para FastAPI (request/response)
  - Campos adicionales por request: `method`, `path`, `status_code`, `duration_ms`
  - Guía de integración con `logging` estándar de Python
  - Ejemplo de configuración del logger

### Paso 5 — Orquestador: Actualizar CONTEXT.md y CHANGELOG.md
- Marcar IT-1 como COMPLETADO
- Registrar artefactos generados
- Dejar CONTEXT.md listo para IT-2

---

## Criterios de éxito de IT-1

- [ ] `artifacts/SECURITY.md` generado y completo
- [ ] `artifacts/LOGGING.md` generado y completo
- [ ] `artifacts/OBSERVABILITY.md` generado y completo
- [ ] `CONTEXT.md` actualizado: fase → IT-2 pendiente
- [ ] `CHANGELOG.md` actualizado con registro de IT-1

---

## Riesgos identificados

| Riesgo | Probabilidad | Mitigación |
|---|---|---|
| PLANNING.md incompleto | Baja | Ya fue revisado en IT-0 |
| Conflicto entre contratos | Baja | Arquitecto genera todos en secuencia |

---

**ACCIÓN REQUERIDA:** Confirmar aprobación de este plan para que el Orquestador proceda a invocar al Arquitecto Técnico.
