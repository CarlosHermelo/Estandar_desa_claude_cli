# Skill: notificar

## Descripción
Escalada al humano cuando el Orquestador agota todos los intentos y estrategias de fix. Genera INCIDENT.md y detiene el ciclo hasta recibir instrucciones.

## Cuándo se activa
Cuando el Orquestador supera max_retries (3) y max_strategies (2) sin resolver el problema.

## Lógica
1. Recopilar toda la información del incidente:
   - Error original
   - Intentos realizados
   - Estrategias probadas
   - Estado actual del sistema
2. Generar `INCIDENT.md`
3. Actualizar `CONTEXT.md` con estado: BLOQUEADO
4. Actualizar `CHANGELOG.md` con nivel ERROR
5. Detener el ciclo y notificar al humano

## Estructura de INCIDENT.md
```markdown
# Incidente — [descripción breve]
Fecha: [timestamp]
Estado: BLOQUEADO — requiere intervención humana

## Error original
[descripción del error]

## Intentos realizados
1. [estrategia 1 — resultado]
2. [estrategia 2 — resultado]
3. [estrategia 3 — resultado]

## Estado actual del sistema
[qué está funcionando, qué no]

## Archivos afectados
[lista]

## Instrucciones para el humano
[qué revisar, qué decidir]

## Para retomar el ciclo
Corregir el problema y ejecutar /build para retomar desde el punto de falla.
```

## Output
- `INCIDENT.md` generado
- `CONTEXT.md` actualizado con estado BLOQUEADO
- Mensaje al humano indicando que el ciclo está detenido
