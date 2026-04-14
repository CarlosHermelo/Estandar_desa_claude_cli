# Estado del Proyecto — sistema-clientes-poc

## Fase actual
**IT-1 completado — listo para IT-2**

## Agentes configurados
- Orquestador
- Arquitecto Técnico
- Builder Backend
- Builder Frontend
- Agente de Diseño
- QA / Testing
- Deploy
- Status
- Gestión de Cambios

## MCPs activos
- playwright (v0.0.70)

## Hooks activos
- PreToolUse — bloquea comandos peligrosos
- PostToolUse (Edit|Write) — corre python -m pytest
- SubagentStop — loguea en CHANGELOG.md
- SessionStart — muestra git status + CONTEXT.md
- PreCompact — backup en artifacts/history/
- Stop — notificación desktop Windows

## Skills activos
- leer-md, validar-schema, generar-tests, analizar-error, notificar, versionar, status

## Contratos técnicos disponibles (IT-1)
- `artifacts/SECURITY.md` — JWT, roles, headers, bcrypt
- `artifacts/LOGGING.md` — JSON logs, campos obligatorios, reglas PII
- `artifacts/OBSERVABILITY.md` — Middleware FastAPI, request/response logging

## Última actualización
2026-04-13T00:00:00

## Próximo paso
Iniciar IT-2: construcción del backend (FastAPI + auth + CRUD clientes).

El Builder Backend debe leer:
- `PLANNING.md` — requerimientos funcionales
- `artifacts/SECURITY.md` — contratos de seguridad
- `artifacts/LOGGING.md` — contrato de logging
- `artifacts/OBSERVABILITY.md` — middleware de observabilidad

Tip: podés consultar el estado en cualquier momento con /status
