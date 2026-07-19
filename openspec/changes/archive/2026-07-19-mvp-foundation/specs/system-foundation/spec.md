# system-foundation Specification

## Purpose
Establecer la estructura base del proyecto, asegurando que el backend FastAPI y el frontend Next.js estén correctamente inicializados, configurados para comunicarse de manera local y con CORS habilitado.

## Requirements

### Requirement: Estructura de Directorios Desacoplada
El repositorio MUST estar dividido en carpetas independientes para el backend y el frontend.
- `/backend` contenerizará la aplicación Python.
- `/frontend` contenerizará la aplicación Next.js.

#### Scenario: Verificación de estructura de archivos
- GIVEN el repositorio raíz recién inicializado
- WHEN se lista la raíz del proyecto
- THEN los directorios `backend` y `frontend` MUST estar presentes

### Requirement: Disponibilidad y Healthcheck del Backend
El backend FastAPI MUST estar disponible localmente en el puerto 8000 y responder a consultas de estado de salud.

#### Scenario: Petición exitosa a Healthcheck
- GIVEN el servidor FastAPI corriendo en `http://localhost:8000`
- WHEN se envía una petición GET a `/health`
- THEN el servidor MUST retornar código HTTP 200
- AND la respuesta de la petición MUST ser `{"status": "ok"}`

### Requirement: Habilitación de CORS para el Frontend
El backend FastAPI MUST permitir peticiones HTTP desde el origen del frontend local (`http://localhost:3000`).

#### Scenario: Verificación de cabeceras CORS
- GIVEN el servidor FastAPI corriendo en `http://localhost:8000`
- WHEN se envía una petición OPTIONS a `/health` con cabecera `Origin: http://localhost:3000`
- THEN el servidor MUST retornar código HTTP 200
- AND la respuesta MUST incluir la cabecera `Access-Control-Allow-Origin` con valor `http://localhost:3000`

### Requirement: Disponibilidad del Servidor Frontend
El frontend Next.js MUST levantar en el puerto 3000 y cargar la landing page base sin errores de ejecución.

#### Scenario: Carga exitosa del Frontend en desarrollo
- GIVEN el servidor Next.js corriendo localmente en `http://localhost:3000`
- WHEN un cliente accede a la ruta raíz `/`
- THEN la página de inicio de Next.js MUST cargar con código HTTP 200
