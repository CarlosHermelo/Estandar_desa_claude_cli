# /build

Inicia el ciclo de construcción del proyecto invocando al Orquestador.

## Comportamiento
1. Leer `PLANNING.md` para entender el scope de la iteración actual
2. Leer `CONTEXT.md` para saber la fase actual
3. Invocar al Orquestador con la instrucción: "Iniciá el ciclo de construcción para la iteración actual según PLANNING.md"
4. El Orquestador genera `EXECUTION_PLAN.md` y espera aprobación humana antes de continuar

## Precondiciones
- `PLANNING.md` debe existir y tener requerimientos definidos
- `CONTEXT.md` debe existir (generado en IT-0)

## Notas
- No omitir el gate de aprobación del EXECUTION_PLAN.md
- Si ya hay una iteración en curso, el Orquestador retomará desde donde quedó
