# Skill: validar-schema

## Descripción
Valida la estructura de datos (schemas Pydantic, modelos SQLAlchemy) contra los contratos definidos en PLANNING.md y SECURITY.md. Usado por Builder Backend y QA.

## Cuándo se activa
Cuando el Builder Backend define un nuevo modelo o schema, o cuando el QA verifica la implementación contra los contratos.

## Lógica
1. Leer el schema/modelo a validar
2. Leer los contratos de PLANNING.md y SECURITY.md
3. Verificar:
   - Campos requeridos presentes
   - Tipos de datos correctos
   - Validaciones de Pydantic aplicadas
   - Campos sensibles no expuestos en responses
   - Campos de roles/permisos correctamente definidos

## Validaciones para sistema-clientes-poc
```
Modelo Cliente:
  - id: int (auto-increment)
  - nombre: str (requerido, min 2 chars)
  - email: str (requerido, formato email)
  - telefono: str (opcional)
  - created_at: datetime (auto)
  - updated_at: datetime (auto)

Modelo Usuario:
  - id: int
  - username: str (único)
  - hashed_password: str (nunca exponer en response)
  - rol: str (valores: "admin" | "usuario")
  - activo: bool

Schema Response Cliente:
  - NO incluir campos de auditoría internos
  - NO incluir hashed_password en ningún caso
```

## Output
- VÁLIDO: confirmación de cumplimiento
- INVÁLIDO: lista de violaciones con campo y razón
