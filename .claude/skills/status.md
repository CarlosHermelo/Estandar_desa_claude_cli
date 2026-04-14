# Skill: status

## Descripción
Genera un reporte formateado del estado actual del proyecto leyendo CONTEXT.md y CHANGELOG.md. Usado por el Agente Status y por el Orquestador al inicio de cada fase.

## Cuándo se activa
Cuando se ejecuta `/status` o cuando el Orquestador necesita saber el estado antes de iniciar una fase.

## Lógica
1. Leer `CONTEXT.md` → extraer fase actual, próximo paso, agentes completados
2. Leer `CHANGELOG.md` → extraer las últimas 5 entradas
3. Leer `QA_REPORT.md` si existe → extraer resultado
4. Formatear reporte

## Formato de reporte
```markdown
# Estado — sistema-clientes-poc
Fecha: [timestamp]

## Fase actual
[del CONTEXT.md]

## Progreso de agentes
[lista de agentes completados vs pendientes]

## Últimas acciones
[últimas 5 entradas del CHANGELOG.md]

## Tests
[PASS / FAIL / No ejecutados — del QA_REPORT.md]

## Próximo paso
[del CONTEXT.md]

## Bloqueos
[INCIDENT.md si existe y está activo]
```

## Output
Reporte en markdown mostrado al usuario. No modifica ningún archivo.
