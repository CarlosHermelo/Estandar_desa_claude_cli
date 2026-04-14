# /change

Inicia un ciclo de cambio post-deploy invocando al Agente de Gestión de Cambios.

## Uso
```
/change [descripción del cambio solicitado]
```

## Comportamiento
1. Invocar al Agente de Gestión de Cambios con la descripción del cambio
2. El agente analiza impacto en el código actual
3. El agente genera `CHANGE.md` con análisis de riesgo y plan de rollback
4. Esperar aprobación humana de `CHANGE.md`
5. Tras aprobación: el Orquestador coordina la ejecución del delta

## Gate de aprobación
`CHANGE.md` debe tener el campo de aprobación completado antes de que el Orquestador ejecute cualquier cambio.

## Notas
- El Agente invoca `versionar` antes de aplicar cualquier cambio
- Si el riesgo es ALTO, el agente notifica antes de generar el plan completo
