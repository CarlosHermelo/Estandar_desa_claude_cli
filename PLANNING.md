# PLANNING.md — sistema-clientes-poc

## Estado: IT-0 completado — listo para IT-1

---

## Descripción del proyecto
Sistema para cargar, almacenar y consultar información de clientes.
Prueba conceptual (POC) de gestión de clientes con acceso controlado por roles.

---

## Stack y decisiones técnicas

| Componente | Decisión | Razón |
|---|---|---|
| Backend | FastAPI | Rápido, tipado, documentación automática |
| ORM | SQLAlchemy | Estructura ordenada y mantenible |
| Base de datos | SQLite | Simplicidad para POC, sin infraestructura adicional |
| Frontend | HTML/JS vanilla | Sin complejidad de framework para POC |
| Auth | JWT simple (sin refresh) | Suficiente para esta etapa |
| Secrets | .env + python-dotenv | Práctico para local y Docker |
| Observabilidad | JSON logs estructurados | Base para trazabilidad futura |
| Entorno | Local + Docker | Desarrollo local y empaquetado con Docker |

---

## Arquitectura de alto nivel

```
[Browser HTML/JS]
      ↓ HTTP + JWT
[FastAPI Backend]
      ↓ SQLAlchemy ORM
[SQLite Database]

Autenticación:
  - POST /auth/login → JWT token
  - Header: Authorization: Bearer {token}
  - Roles: admin / usuario

Estructura de la API:
  /auth
    POST /login
  /clientes
    GET    /           → listar (admin + usuario)
    POST   /           → crear (admin)
    GET    /{id}       → detalle (admin + usuario)
    PUT    /{id}       → editar (admin)
    DELETE /{id}       → eliminar (admin)
  /usuarios
    POST   /           → crear usuario (admin)
    GET    /           → listar usuarios (admin)
```

---

## Requerimientos funcionales

### RF-01: Autenticación
- El sistema debe permitir login con usuario y contraseña
- El login retorna un JWT con el rol del usuario
- Los endpoints protegidos validan el JWT y el rol

### RF-02: Gestión de clientes (admin)
- Crear cliente con: nombre, email, teléfono
- Editar datos de un cliente existente
- Eliminar un cliente
- Consultar lista de clientes
- Consultar detalle de un cliente

### RF-03: Consulta de clientes (usuario)
- Consultar lista de clientes (solo lectura)
- Consultar detalle de un cliente (solo lectura)

### RF-04: Gestión de usuarios (admin)
- Crear usuarios del sistema con rol asignado
- Listar usuarios del sistema

### RF-05: Docker
- El sistema debe poder ejecutarse con `docker-compose up`
- Variables de entorno en `.env`

---

## Requerimientos no funcionales

- Logging estructurado en JSON en todos los endpoints
- Validación de inputs con Pydantic en todos los endpoints
- Contraseñas hasheadas (bcrypt)
- Tests automáticos con pytest para cada endpoint
- No hardcodear secrets (usar .env)

---

## Iteraciones planificadas

| Iteración | Scope | Estado |
|---|---|---|
| IT-0 | Configuración del entorno de agentes | COMPLETADO |
| IT-1 | Especificación formal + contratos técnicos | PENDIENTE |
| IT-2 | Backend: auth + CRUD clientes | PENDIENTE |
| IT-3 | Frontend: UI completa | PENDIENTE |
| IT-4 | QA + testing E2E | PENDIENTE |
| IT-5 | Deploy Docker | PENDIENTE |

---

## Variables de entorno requeridas (.env)

```
JWT_SECRET_KEY=cambiar_en_produccion
JWT_ALGORITHM=HS256
JWT_EXPIRE_MINUTES=60
DATABASE_URL=sqlite:///./data/clientes.db
```
