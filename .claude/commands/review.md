# /review

Revisión de un componente específico invocando a QA + Arquitecto en conjunto.

## Uso
```
/review [componente]
```
Ejemplos:
- `/review auth` — revisar módulo de autenticación
- `/review clientes` — revisar endpoint y modelo de clientes
- `/review frontend` — revisar la UI completa

## Comportamiento
1. Invocar al Agente Arquitecto para revisar cumplimiento de contratos técnicos
2. Invocar al Agente QA para correr los tests del componente indicado
3. Combinar resultados en un reporte de revisión
4. Mostrar: cumplimiento de SECURITY.md, LOGGING.md, cobertura de tests, sugerencias

## Notas
- No modifica código — solo revisa y reporta
- Útil antes de un merge o antes de invocar /deploy
- Si no se especifica componente, revisa todo el proyecto
