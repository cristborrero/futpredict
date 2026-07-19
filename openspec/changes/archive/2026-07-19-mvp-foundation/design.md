# Design: Inicialización Base del MVP (mvp-foundation)

## Technical Approach
Crearemos una estructura de subdirectorios desacoplada (`/backend` y `/frontend`) en la raíz del proyecto para alojar de manera independiente la API de Python y el cliente de React/Next.js. La comunicación local se estructurará mediante peticiones HTTP estándar utilizando CORS configurado de forma permisiva en desarrollo local.

## Architecture Decisions

| Decision | Choices Considered | Choice | Rationale |
|----------|--------------------|--------|-----------|
| Inicializador Frontend | `create-next-app` vs manual | `create-next-app --typescript --tailwind --app` | Automatiza el boilerplate estándar del App Router, soporte de TypeScript y Tailwind de forma nativa sin errores de configuración. |
| Estructura Backend | Monolito de FastAPI vs Múltiples microservicios | Monolito de FastAPI simple | La simplicidad de una única API simplifica el despliegue del MVP y es suficiente para cargar los modelos en memoria. |
| CORS Policy | Permisivo wildcard (`*`) vs Específico | Origen específico (`http://localhost:3000`) | Permite a Next.js comunicarse localmente sin exponer la API del backend a cualquier origen arbitrario en desarrollo. |

## Data Flow
El flujo de datos inicial consiste únicamente en el healthcheck:

```
[Cliente / Navegador]
       │ (1) GET http://localhost:8000/health
       ▼
[FastAPI (main.py)] ──→ [Retorna JSON {"status": "ok"}]
```

## File Changes

| File | Action | Description |
|------|--------|-------------|
| `backend/requirements.txt` | Create | Archivo de dependencias de Python (FastAPI, Uvicorn). |
| `backend/app/main.py` | Create | Punto de entrada del backend, inicialización de FastAPI y configuración de CORS. |
| `frontend/` | Create | Proyecto Next.js inicializado por herramienta CLI. |
| `.gitignore` | Modify | Añadir excepciones para entornos virtuales Python, `.env`, y directorios de Next.js (`.next/`, `node_modules/`). |

## Interfaces / Contracts

### API Endpoint Contract: Healthcheck
- **Route**: `/health`
- **Method**: `GET`
- **Response Format**: `application/json`
- **Response Payload**:
```json
{
  "status": "ok"
}
```

## Testing Strategy

| Layer | What to Test | Approach |
|-------|-------------|----------|
| Unit | Endpoint `/health` de FastAPI | Test unitario con `TestClient` de FastAPI y `pytest`. |
| Integration | CORS Preflight Request | Test unitario validando cabeceras `Access-Control-Allow-Origin` de respuesta. |
| E2E | Carga básica de frontend | Comando simple `curl` contra Next.js y FastAPI levantados. |

## Migration / Rollout
No migration required (Greenfield setup).

## Open Questions
None
