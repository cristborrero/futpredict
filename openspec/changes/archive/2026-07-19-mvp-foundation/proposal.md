# Proposal: Inicialización Base del MVP (mvp-foundation)

## Intent
Establecer la estructura base del repositorio y la configuración inicial de los subproyectos desacoplados (backend FastAPI y frontend Next.js) para comenzar el desarrollo del MVP de FutPredict.

## Scope

### In Scope
- Estructura del repositorio en subcarpetas `/backend` y `/frontend`.
- Inicialización de backend con FastAPI, dependencias iniciales (`requirements.txt`), Dockerfile de desarrollo y endpoint de `GET /health`.
- Inicialización de frontend con Next.js, React, TypeScript y Tailwind CSS.
- Configuración de CORS en backend para permitir peticiones del frontend local.
- Archivos `.env.example` en ambos entornos.

### Out of Scope
- Conexión real o esquemas de base de datos en Supabase.
- Integración de APIs de datos de fútbol o pipelines de ML.
- Páginas de UI funcionales (diseño o lógica de predicción).

## Capabilities

### New Capabilities
- `system-foundation`: Esqueleto base del proyecto con comunicación local HTTP configurada.

### Modified Capabilities
None

## Approach
Implementar un esquema monorepo con dos aplicaciones desacopladas:
- `/backend` corriendo FastAPI (Python 3.11) en puerto 8000.
- `/frontend` corriendo Next.js en puerto 3000.
- Configuración de CORS en FastAPI usando `fastapi.middleware.cors.CORSMiddleware`.

## Affected Areas

| Area | Impact | Description |
|------|--------|-------------|
| `/backend` | New | Directorio del backend Python y FastAPI |
| `/frontend` | New | Directorio del frontend React/Next.js |
| `/.gitignore` | Modified | Añadir exclusiones de entorno virtual, node_modules y variables de entorno |

## Risks

| Risk | Likelihood | Mitigation |
|------|------------|------------|
| Conflictos de puertos en desarrollo local | Low | Fijar FastAPI en puerto 8000 y Next.js en puerto 3000 |
| Problemas de CORS en comunicación local | Med | Configurar CORSMiddleware en FastAPI apuntando a `http://localhost:3000` |

## Rollback Plan
Eliminar los directorios `/backend` y `/frontend`, y revertir cambios en `/.gitignore` mediante `git checkout` / `git clean`.

## Dependencies
- Node.js >= 18.x
- Python 3.11.x

## Success Criteria
- [ ] El backend levanta localmente y responde exitosamente a `GET http://localhost:8000/health`.
- [ ] El frontend compila sin errores y levanta en `http://localhost:3000`.
