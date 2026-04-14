# /test

Ejecuta la suite de tests del proyecto invocando al agente QA.

## Comportamiento
1. Invocar al agente QA
2. QA ejecuta `python -m pytest --tb=short -v`
3. QA verifica contratos de SECURITY.md y LOGGING.md
4. QA genera `QA_REPORT.md` con resultado PASS o FAIL
5. Mostrar resumen del reporte al usuario

## Precondiciones
- `src/backend/` debe tener tests en `tests/`
- El entorno Python debe estar activo

## Notas
- Si hay fallas, el reporte incluye detalle de cada test fallido
- Para correr tests E2E con playwright, el servidor debe estar levantado
