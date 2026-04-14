# sistema-clientes-poc

## Descripción
Sistema para cargar, almacenar y consultar información de clientes.
Prueba conceptual (POC) de gestión de clientes con acceso controlado por roles.

## Stack tecnológico
- **Backend:** FastAPI + SQLAlchemy + SQLite
- **Frontend:** HTML/JS (sin framework)
- **Auth:** JWT simple (sin refresh tokens)
- **Secrets:** `.env` + `python-dotenv`
- **Observabilidad:** Logging estructurado (JSON logs)
- **Entorno:** Desarrollo local + Docker

## Repositorio
- **URL:** https://github.com/CarlosHermelo/Estandar_desa_claude_cli
- **Rama principal:** `main`

---

## Agentes activos

| Agente | Carpeta | Responsabilidad |
|---|---|---|
| Orquestador | `agents/orquestador/` | Coordina todo el ciclo, gestiona fallas y retry |
| Arquitecto Técnico | `agents/arquitecto/` | Define estándares técnicos transversales |
| Builder Backend | `agents/builder-backend/` | Construye API, lógica de negocio y capa de datos |
| Builder Frontend | `agents/builder-frontend/` | Construye UI según DESIGN.md |
| Agente de Diseño | `agents/diseno/` | Genera prototipo y Design System (requiere aprobación humana) |
| QA / Testing | `agents/qa/` | Valida construcción y corre tests |
| Deploy | `agents/deploy/` | Empaqueta y despliega (requiere aprobación humana) |
| Status | `agents/status/` | Responde /status leyendo CONTEXT.md y CHANGELOG.md |
| Gestión de Cambios | `agents/cambios/` | Gestiona modificaciones post-deploy |

---

## Roles del sistema

- **admin:** CRUD completo de clientes
- **usuario:** consulta + carga básica (alcance a definir en IT-1)

---

## Convenciones del proyecto

### Nomenclatura
- Archivos Python: `snake_case`
- Endpoints: `/kebab-case`
- Variables de entorno: `UPPER_SNAKE_CASE`
- Tablas de BD: `snake_case` en plural

### Estructura de carpetas
```
estandar_desarrollo_claude/
├── src/                    # Código fuente
│   ├── backend/            # FastAPI app
│   └── frontend/           # HTML/JS
├── agents/                 # claude.md de cada agente
├── artifacts/              # Artefactos generados
│   └── history/            # Snapshots versionados con timestamp
├── .claude/
│   ├── commands/           # Slash commands
│   └── skills/             # Skills reutilizables
├── PLANNING.md             # Plan del proyecto
├── CONTEXT.md              # Estado actual
├── CHANGELOG.md            # Historial de cambios
├── EXECUTION_PLAN.md       # Plan de ejecución (generado por Orquestador)
└── .env                    # Variables de entorno (no commitear)
```

### Logging
- Formato: JSON estructurado
- Campos obligatorios: `timestamp`, `level`, `agent`, `action`, `detail`
- Ejemplo:
  ```json
  {"timestamp": "2026-04-13T10:00:00", "level": "INFO", "agent": "builder-backend", "action": "endpoint_created", "detail": "POST /clientes"}
  ```

---

## Instrucciones para todos los agentes

1. **Al iniciar cada sesión:** leer `CONTEXT.md` para conocer el estado actual del proyecto.
2. **Al finalizar cada operación:** actualizar `CHANGELOG.md` con la acción realizada.
3. **Ante cualquier error:** registrar en `CHANGELOG.md` con nivel `ERROR` y notificar al Orquestador.
4. **No escribir fuera de las carpetas asignadas** sin autorización explícita del Orquestador.
5. **No hacer deploy** sin aprobación humana explícita.
6. **No avanzar de fase** sin que el Orquestador confirme el resultado de la anterior.

---

## Aprobaciones requeridas (no omitir)

- `EXECUTION_PLAN.md` — aprobación humana antes de iniciar construcción
- Prototipo de diseño — aprobación humana antes de que Frontend empiece
- Cada deploy — confirmación explícita del humano
- Cada `CHANGE.md` en IT-5 — aprobación humana antes de aplicar cambios

---

## Configuración del Orquestador

- **Intentos máximos por falla:** 3
- **Estrategias alternativas antes de escalar:** 2
- **MCPs activos:** playwright
