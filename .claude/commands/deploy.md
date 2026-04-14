# /deploy

Empaqueta y despliega el sistema invocando al agente Deploy. Requiere aprobación explícita.

## Comportamiento
1. Verificar que `QA_REPORT.md` existe y dice PASS
2. Invocar al agente Deploy
3. El agente muestra el plan de deploy y solicita confirmación explícita
4. Tras aprobación: ejecutar build Docker y levantar servicios
5. Actualizar `CONTEXT.md` y `CHANGELOG.md` con resultado

## Gate de aprobación
El agente Deploy mostrará exactamente qué comandos va a ejecutar y pedirá confirmación antes de proceder.

## Precondiciones
- `QA_REPORT.md` debe decir PASS
- Docker debe estar instalado y corriendo

## Notas
- Sin aprobación explícita, el agente no ejecuta ningún comando de deploy
- El agente genera `.env.example` si no existe
