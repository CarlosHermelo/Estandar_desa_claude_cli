# /design

Inicia el Agente de Diseño para generar el prototipo y Design System del proyecto.

## Comportamiento
1. Invocar al Agente de Diseño
2. El agente lee `PLANNING.md` para entender pantallas y flujos requeridos
3. El agente genera `DESIGN.md` con Design System + especificación de pantallas
4. El agente presenta el resultado y **espera aprobación humana explícita**
5. Tras aprobación: notificar al Orquestador que el Builder Frontend puede comenzar

## Gate de aprobación
El campo de aprobación en `DESIGN.md` debe completarse antes de continuar el ciclo.
El Builder Frontend **no puede iniciar** sin ese campo completado.

## Notas
- La aprobación humana del diseño es obligatoria y no configurable
- El agente puede generar previsualizaciones HTML simples con playwright si el usuario lo solicita
