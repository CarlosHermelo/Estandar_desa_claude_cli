# Skill: versionar

## Descripción
Crea un snapshot de los artefactos .md antes de aplicar cambios importantes. Genera backups en `/artifacts/history/` con timestamp. Usado por Gestión de Cambios y Orquestador.

## Cuándo se activa
Antes de que el Orquestador o Gestión de Cambios apliquen modificaciones a artefactos clave.

## Lógica
1. Identificar los archivos a versionar (por defecto: todos los .md raíz)
2. Generar timestamp: `YYYYMMDDTHHMMSS`
3. Copiar cada archivo a `artifacts/history/[nombre].[timestamp].bak`
4. Registrar el snapshot en CHANGELOG.md

## Archivos que versiona por defecto
- `PLANNING.md`
- `CONTEXT.md`
- `EXECUTION_PLAN.md`
- `DESIGN.md` (si existe)
- `CHANGE.md` (si existe)

## Comando equivalente
```python
import shutil, datetime, os
ts = datetime.datetime.now().strftime('%Y%m%dT%H%M%S')
archivos = ['PLANNING.md', 'CONTEXT.md', 'EXECUTION_PLAN.md']
for f in archivos:
    if os.path.exists(f):
        shutil.copy(f, f'artifacts/history/{os.path.basename(f)}.{ts}.bak')
```

## Output
- Archivos copiados en `artifacts/history/`
- Entrada en CHANGELOG.md: `[timestamp] versionar: snapshot creado — [lista de archivos]`
