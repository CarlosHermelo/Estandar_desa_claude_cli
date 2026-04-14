# Skill: leer-md

## Descripción
Parsea y extrae información estructurada de archivos .md del proyecto. Usado por todos los agentes al iniciar para entender el contexto del sistema.

## Cuándo se activa
Automáticamente cuando un agente necesita leer PLANNING.md, DESIGN.md, CONTEXT.md, CHANGE.md, SECURITY.md o LOGGING.md.

## Lógica
1. Leer el archivo .md indicado
2. Extraer secciones relevantes según el tipo de agente que lo invoca
3. Retornar estructura de datos con la información clave

## Archivos que puede leer
- `PLANNING.md` → requerimientos, stack, decisiones técnicas
- `CONTEXT.md` → fase actual, próximo paso, agentes completados
- `CHANGELOG.md` → últimas N entradas del historial
- `DESIGN.md` → Design System, pantallas, estado de aprobación
- `SECURITY.md` → contratos de seguridad
- `LOGGING.md` → contrato de logging
- `CHANGE.md` → descripción del cambio, impacto, aprobación
- `EXECUTION_PLAN.md` → plan de la iteración actual

## Output
Objeto con las secciones extraídas del .md, listo para ser usado por el agente invocante.
