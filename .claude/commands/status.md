# /status

Consulta el estado actual del proyecto invocando al Agente Status.

## Comportamiento
1. Invocar al Agente Status
2. El agente lee `CONTEXT.md` y `CHANGELOG.md`
3. Retorna un reporte con: fase actual, último agente activo, última acción, próximo paso

## Notas
- Disponible en cualquier momento del ciclo
- No modifica ningún archivo
- Si el entorno no está configurado (IT-0 no completado), informa esa situación
