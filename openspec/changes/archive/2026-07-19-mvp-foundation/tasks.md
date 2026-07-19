# Tasks: Inicialización Base del MVP (mvp-foundation)

## Phase 1: Foundation & Git Configuration
- [x] 1.1 Modificar `/.gitignore` agregando exclusiones para entornos virtuales de Python (`.venv/`, `__pycache__/`), directorios de Next.js (`node_modules/`, `.next/`) y archivos de variables de entorno (`.env*`).

## Phase 2: Backend Core Setup
- [x] 2.1 Crear `/backend/requirements.txt` declarando `fastapi`, `uvicorn`, `pytest` y `httpx`.
- [x] 2.2 Crear `/backend/app/main.py` con la inicialización de FastAPI, el endpoint `GET /health` que retorne `{"status": "ok"}` y la configuración de `CORSMiddleware` restringido a `http://localhost:3000`.

## Phase 3: Frontend Project Setup
- [x] 3.1 Inicializar Next.js en `/frontend` usando `npx -y create-next-app@14.2.3 frontend --typescript --tailwind --eslint --app --src-dir --use-npm --import-alias "@/*"` (ejecutar primero con `--help` para validar).
- [x] 3.2 Crear `/frontend/.env.local.example` como plantilla para variables de entorno locales.

## Phase 4: Testing & Verification
- [x] 4.1 Crear `/backend/app/test_main.py` con pruebas unitarias/integración usando `TestClient` para validar la respuesta HTTP 200 de `/health` y las cabeceras CORS de origen cruzado.
- [x] 4.2 Ejecutar `pytest` en backend y levantar el servidor de desarrollo frontend para realizar una comprobación final con `curl`.
