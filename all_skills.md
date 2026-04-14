---
name: leer-md
description: Parsea y extrae información estructurada de cualquier archivo .md del proyecto. Úsalo cuando necesites leer PLANNING.md, DESIGN.md, CHANGE.md u otro artefacto y trabajar con su contenido de forma programática.
---

# Skill: leer-md

Cuando necesites extraer información de un artefacto .md:

1. Leé el archivo con la herramienta Read
2. Identificá las secciones principales (encabezados ##)
3. Extraé los datos relevantes según lo que el agente necesita
4. Retorná la información en formato estructurado para que el agente pueda usarla

Si el archivo no existe: informalo claramente al agente que te invocó.
Si el archivo está vacío o incompleto: informalo y describí qué falta.


---
name: validar-schema
description: Valida la estructura de un objeto de datos contra el modelo definido en PLANNING.md. Úsalo antes de insertar o actualizar datos en la BD, o al validar requests de la API.
---

# Skill: validar-schema

Cuando necesites validar datos contra el esquema del proyecto:

1. Leé la sección de modelos de datos en PLANNING.md
2. Comparar el objeto recibido contra el schema definido
3. Verificar campos obligatorios, tipos de datos y restricciones
4. Reportar: VÁLIDO o INVÁLIDO con detalle de cada campo que falla

Formato de reporte:
```
Schema: [nombre del modelo]
Estado: VÁLIDO / INVÁLIDO
Campos con error:
  - campo: [nombre] | esperado: [tipo] | recibido: [valor]
```


---
name: generar-tests
description: Genera tests a partir de la definición de un componente, endpoint o función. Úsalo cuando el Builder termine una unidad de código y QA necesite cobertura.
---

# Skill: generar-tests

Cuando necesites generar tests para un componente:

1. Leé el código del componente o la definición del endpoint
2. Identificá los casos felices (happy path)
3. Identificá los casos de error (inputs inválidos, errores de BD, timeouts)
4. Identificá los edge cases relevantes
5. Generá los tests en el framework del proyecto (según PLANNING.md)

Estructura de test por caso:
- Descripción clara de qué se testea
- Setup del contexto (mocks, fixtures)
- Acción
- Assertion con mensaje de error descriptivo

Cobertura mínima esperada: happy path + al menos 2 casos de error.


---
name: analizar-error
description: Diagnóstico de errores para el retry loop del Orquestador. Analiza el error, determina la causa raíz y propone una estrategia de fix con nivel de confianza.
---

# Skill: analizar-error

Cuando el Orquestador detecta una falla:

1. Leé el error completo (stack trace, mensaje, contexto)
2. Clasificá el tipo de error:
   - Error de código (bug en la implementación)
   - Error de configuración (variable de entorno, MCP, permisos)
   - Error de dependencia (librería, servicio externo)
   - Error de schema (BD, contrato de API)
   - Error de timeout (servicio lento o caído)
3. Determiná la causa raíz probable
4. Propón una estrategia de fix específica (no genérica)
5. Indicá nivel de confianza: ALTO / MEDIO / BAJO

Formato de reporte:
```
Tipo de error: [clasificación]
Causa raíz: [descripción]
Estrategia de fix: [pasos concretos]
Confianza: ALTO / MEDIO / BAJO
Estrategia alternativa (si confianza < ALTO): [descripción]
```


---
name: notificar
description: Escala al humano cuando el Orquestador agota sus estrategias. Genera INCIDENT.md con el diagnóstico completo y notifica al usuario.
---

# Skill: notificar

Cuando el Orquestador necesita escalar al humano:

1. Recopilá toda la información del incidente:
   - Qué se intentó construir
   - Qué error ocurrió
   - Cuántos intentos se hicieron y con qué estrategias
   - Por qué ninguna estrategia funcionó
   - Qué necesita el sistema para continuar

2. Generá INCIDENT.md con este formato:
```markdown
# Incidente Activo

## Fecha: [timestamp]
## Estado: ABIERTO

## Qué se estaba haciendo
[descripción de la tarea]

## Error encontrado
[error completo]

## Intentos realizados
1. [estrategia 1] → [resultado]
2. [estrategia 2] → [resultado]

## Por qué no se resolvió
[análisis]

## Qué necesita para continuar
[instrucción clara para el humano]
```

3. Notificá al usuario claramente:
```
⚠️ El Orquestador necesita tu intervención.

[descripción del problema en 2 oraciones]

Qué necesito de vos: [instrucción concreta]

Ver INCIDENT.md para el diagnóstico completo.
```


---
name: versionar
description: Genera un snapshot de un artefacto .md antes de modificarlo. Úsalo antes de cualquier cambio en PLANNING.md, DESIGN.md, CONTEXT.md u otros artefactos críticos.
---

# Skill: versionar

Antes de modificar un artefacto crítico:

1. Leé el archivo actual
2. Generá un nombre de backup: `[nombre]-[timestamp].md`
   Ejemplo: `PLANNING-20260413-143022.md`
3. Copiá el contenido actual a `artifacts/history/[nombre-backup]`
4. Confirmá que el backup existe antes de continuar
5. Reportá: "Backup generado: artifacts/history/[nombre-backup]"

Si la carpeta `artifacts/history/` no existe: creála primero.
Si el archivo original no existe: reportalo y no generés backup.


---
name: status
description: Genera un reporte del estado actual del proyecto leyendo CONTEXT.md y CHANGELOG.md. Úsalo cuando el usuario pregunta por el estado o cuando el Orquestador necesita orientarse al iniciar.
---

# Skill: status

Para generar un reporte de estado:

1. Leé CONTEXT.md — fase actual, subagentes, bloqueos
2. Leé las últimas 10 entradas de CHANGELOG.md
3. Si existe PLANNING.md: verificá qué requerimientos están completos
4. Si existe INCIDENT.md: incluirlo como alerta prioritaria

Generá el reporte en este formato:

```
## Estado del Proyecto — [timestamp]

### Fase actual
[iteración y descripción]

### Progreso
[qué está completo / en progreso / pendiente]

### Últimas operaciones
[últimas 3-5 entradas de CHANGELOG]

### Alertas
[INCIDENT.md si existe, aprobaciones pendientes]

### Próximo paso
[qué debería pasar a continuación]
```

Respondé en lenguaje natural y directo. Sin relleno.
