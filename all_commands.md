# /build

Iniciá el ciclo de construcción del proyecto usando el Orquestador.

Antes de empezar:
1. Leé PLANNING.md para verificar que el requerimiento está definido
2. Leé CONTEXT.md para conocer el estado actual
3. Si no hay REQUIREMENT.md: pedile al usuario que describa qué quiere construir

Luego invocá al Orquestador con la instrucción de iniciar IT-2 basándose en PLANNING.md.

---

# /status

Consultá el estado actual del proyecto via el Agente Status.

Invocá al agente `status` con la instrucción de generar un reporte completo del estado actual.

El reporte debe incluir:
- Fase actual y porcentaje de avance estimado
- Últimas 5 operaciones de CHANGELOG.md
- Aprobaciones pendientes si las hay
- Incidentes activos si los hay
- Próximo paso recomendado

---

# /test

Ejecutá la suite de tests del proyecto via el Agente QA.

Invocá al agente `qa` con la instrucción de:
1. Correr todos los tests disponibles
2. Verificar cumplimiento de estándares técnicos (SECURITY.md, LOGGING.md)
3. Generar reporte de resultado

Mostrá el resultado en pantalla. Si hay failures, indicá qué agente es responsable de cada uno.

---

# /deploy

Iniciá el proceso de deploy. Este command requiere confirmación explícita.

Antes de hacer cualquier cosa:
1. Verificá que QA reportó PASS en el último ciclo (leer CHANGELOG.md)
2. Preguntá al usuario: "¿Confirmás el deploy a [entorno]? (sí/no)"
3. Si confirma: invocá al agente `deploy`
4. Si no confirma: cancelá sin hacer nada

Registrá el resultado en CHANGELOG.md.

---

# /change

Iniciá el proceso de gestión de un cambio o nueva funcionalidad.

Invocá al agente `cambios` con la instrucción de:
1. Recibir la descripción del cambio del usuario
2. Analizar impacto y generar CHANGE.md
3. Presentar CHANGE.md al usuario para aprobación
4. Si aprueba: transferir al Orquestador para ejecución

Argumentos: $ARGUMENTS (descripción del cambio, puede estar vacía — el agente pregunta)

---

# /design

Iniciá el agente de Diseño para crear o actualizar el Design System.

Invocá al agente `diseno` con la instrucción de iniciar el proceso completo:
1. Relevamiento de identidad visual
2. Generación de prototipo HTML interactivo
3. Esperar aprobación humana
4. Generar DESIGN.md

IMPORTANTE: Este proceso requiere tu participación activa para aprobar el prototipo.
El agente va a pausar en el Paso 3 hasta que des tu OK explícito.

---

# /review

Revisá un componente o módulo específico.

Argumentos: $ARGUMENTS (nombre del componente o módulo a revisar)

Invocá al agente `qa` con foco específico en $ARGUMENTS para:
1. Revisar calidad del código
2. Verificar cumplimiento de estándares técnicos
3. Verificar que el componente respeta DESIGN.md (si es frontend)
4. Generar reporte de mejoras recomendadas

Si no se especifica un componente: pedí al usuario que especifique qué revisar.
