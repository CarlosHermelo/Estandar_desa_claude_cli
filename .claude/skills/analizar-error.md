# Skill: analizar-error

## Descripción
Diagnóstico estructurado de errores para el retry loop del Orquestador. Retorna causa raíz, estrategia de fix y nivel de confianza. Usado exclusivamente por el Orquestador.

## Cuándo se activa
Cuando un subagente reporta un error o cuando `python -m pytest` falla.

## Lógica
1. Leer el error completo (traceback, mensaje, contexto)
2. Clasificar el tipo de error:
   - Error de código (bug en implementación)
   - Error de configuración (env vars, dependencias)
   - Error de contrato (schema no cumple especificación)
   - Error de tests (test mal escrito vs código correcto)
   - Error de entorno (Docker, base de datos, puerto)
3. Identificar causa raíz
4. Proponer estrategia de fix con pasos concretos
5. Estimar confianza: ALTA / MEDIA / BAJA

## Formato de respuesta
```
ANÁLISIS DE ERROR
-----------------
Tipo: [código | configuración | contrato | test | entorno]
Causa raíz: [descripción precisa]
Agente responsable: [builder-backend | builder-frontend | qa | deploy]

Estrategia de fix:
  1. [paso concreto]
  2. [paso concreto]

Confianza: ALTA | MEDIA | BAJA
Razón: [por qué esta confianza]

¿Reintentar con mismo agente? SÍ / NO
¿Requiere cambio de estrategia? SÍ / NO
```

## Límites
- Si la confianza es BAJA y es el intento 3: recomendar escalar al humano
- No intentar fixes que modifiquen contratos técnicos (SECURITY.md, LOGGING.md) sin aprobación
