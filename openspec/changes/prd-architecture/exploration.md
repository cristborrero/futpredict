## Exploration: Arquitectura Inicial FutPredict

### Current State
El repositorio está vacío (greenfield). Contamos únicamente con el documento de requerimientos (`docs/prd-futpredict.md`) que establece las bases funcionales y técnicas del producto.

### Affected Areas
Al ser un proyecto nuevo, las áreas afectadas abarcan la estructura fundamental del código:
- `backend/` — Directorio del servidor Python (FastAPI, pipelines de ML e inferencia).
- `frontend/` — Directorio de la interfaz de usuario (Next.js, Tailwind, React).
- `openspec/` — Configuración de SDD y especificaciones de comportamiento.

### Approaches

#### 1. Arquitectura Desacoplada (FastAPI + Next.js independiente)
El backend en Python corre FastAPI para exponer endpoints de predicción y manejar los scripts de scraping y entrenamiento. El frontend en Next.js consume estas APIs y maneja la autenticación/UI.
- **Pros**:
  - Separación limpia de responsabilidades (Frontend de UI / Backend de Datos y ML).
  - FastAPI es óptimo y nativo para cargar y ejecutar modelos de ML basados en Python (XGBoost, CatBoost, Poisson).
  - Next.js se despliega de forma estática o serverless en Vercel de manera gratuita.
- **Cons**:
  - Requiere desplegar y mantener dos servicios separados (Frontend en Vercel/Cloudflare, Backend en Render/Railway/Fly.io).
  - Mayor complejidad de configuración inicial (CORS, variables de entorno cruzadas).
- **Effort**: Medium

#### 2. Monolito en Python (FastAPI + Jinja2/HTML5 o Next.js exportado a estático en el backend)
Toda la lógica de negocio, bases de datos, entrenamiento e interfaces se sirven desde una única aplicación FastAPI en Python.
- **Pros**:
  - Despliegue único (un solo servicio en Railway/Render).
  - Cero problemas de CORS o comunicación de red entre backend y frontend.
- **Cons**:
  - Las plantillas Jinja2/HTML5 carecen de la reactividad y componentes premium requeridos en el PRD (gráficos interactivos de Poisson, sliders de filtros de confianza).
  - Next.js no puede usar Server Actions ni API Routes nativas en este modelo si se sirve como contenido estático desde Python.
- **Effort**: Low

---

### Recommendation
Se recomienda la **Opción 1: Arquitectura Desacoplada**.
**Razón**: El core del producto es el motor de predicción basado en modelos de Python (Poisson, CatBoost). Intentar forzar la UI interactiva en Python con Jinja2 limita enormemente la experiencia de usuario de nivel premium solicitada. Por otro lado, intentar correr modelos complejos de ML en Next.js (Node.js) es extremadamente costoso e ineficiente.
Para mitigar la duplicidad de hosting, podemos usar tiers gratuitos:
- **Frontend**: Next.js en Vercel (gratis).
- **Backend/API**: FastAPI en Railway o Render (free tier).
- **Base de Datos**: PostgreSQL en Supabase (free tier) que provee autenticación lista para usar y base de datos relacional.
- **Entrenamiento**: Local o mediante scripts cron externos, guardando los pesos del modelo (`.pkl`) en un Supabase Storage Bucket para que la API de FastAPI los descargue y cargue en memoria de manera asíncrona al iniciar.

### Risks
- **Latencia de arranque en Free Tiers**: Servicios como Render suspenden los contenedores tras inactividad, lo que causa demoras de hasta 50s en la primera petición. Esto puede mitigarse usando cron jobs periódicos de auto-despertar o usando Railway/Fly.io.
- **Límites de memoria en Free Tiers**: El entrenamiento de modelos con CatBoost/XGBoost en servidores gratuitos puede superar el límite de RAM (512MB). La estrategia recomendada es entrenar localmente y subir los modelos entrenados al bucket.

### Ready for Proposal
**Yes**. La arquitectura propuesta es sólida, económica y viable como MVP. Estamos listos para estructurar la propuesta de cambios de la base del sistema (`/sdd-new mvp-foundation`).
