PRD: FutPredict — App de Predicción de Marcadores de Fútbol
FutPredict es una aplicación web que predice marcadores de partidos de fútbol combinando historial de equipos, forma actual y modelos estadísticos, priorizando un stack económico pero de calidad profesional.

Stack Técnico Recomendado
Para minimizar costos sin sacrificar calidad, conviene apoyarse en herramientas ya validadas por la comunidad en lugar de reinventar todo desde cero.

Datos: API-Football (plan free/bajo costo, +15 años de histórico, actualización cada 15s) combinado con StatsBomb Open Data y FBref para métricas avanzadas (xG, forma, H2H) sin costo
api-football
+2

Modelo ML base: partir de repos probados como SoccerPredictor_byRichardSzita (pipeline con CatBoost/Random Forest) o AIFootballPredictions (Over/Under con probabilidades) como punto de partida, no como caja negra
github
+1

Algoritmos: Random Forest y Regresión Logística son los más usados y con mejor relación rendimiento/complejidad (~70% accuracy en outcomes 1X2); para marcador exacto se recomienda Poisson/Dixon-Coles combinado con XGBoost/CatBoost para ajustar por forma reciente
github
+2

Backend: FastAPI + Python (coherente con tu stack actual)

Frontend: Next.js + React, hosting en Vercel/Cloudflare (gratis en tier inicial)

Base de datos: PostgreSQL (Supabase free tier) o SQLite para MVP

Costos: iniciar con datos scrapeados gratis (StatsBomb, Understat, FBref) y migrar a API-Football pago solo cuando haya tráfico real que lo justifique
mckayjohns.substack

Objetivo del Producto
Ofrecer predicciones de marcador (no solo 1X2) con nivel de confianza, basadas en histórico de enfrentamientos, forma reciente, estadísticas avanzadas (xG, posesión, lesiones) y modelos entrenados, presentadas de forma simple y visual.

Arquitectura de Datos y Algoritmo
El motor de predicción combina tres capas: histórico agregado (rendimiento histórico entre equipos), estado actual (últimos 5-10 partidos, lesiones, racha) y modelo predictivo entrenado (Poisson/CatBoost) que genera la probabilidad de cada marcador exacto y el resultado más probable.
doria
+1

Ingesta de datos: job diario (cron) que actualiza resultados, calendarios y estadísticas desde las APIs/scrapers

Feature engineering: goles anotados/recibidos promedio, xG histórico, forma últimos N partidos, ventaja local, H2H directo

Entrenamiento: re-entrenamiento periódico (semanal) del modelo con datos nuevos

Salida: distribución de probabilidad de marcadores (ej. Poisson bivariante) + score de confianza

Páginas de la Aplicación
1. Página de Inicio (Home)
Vista principal con los próximos partidos y predicciones destacadas del día.

Elementos y comportamiento:

Barra superior con logo, buscador de equipos/ligas y selector de idioma

Carrusel/lista de "Partidos de hoy" mostrando escudos de ambos equipos, hora, liga y predicción rápida (ej. "2-1, 68% confianza")

Al hacer clic en una tarjeta de partido → navega a la Página de Detalle de Predicción

Filtros laterales: por liga (Premier League, La Liga, etc.), por fecha, por nivel de confianza mínimo

Sección "Predicciones destacadas" con los partidos donde el modelo tiene mayor confianza (>75%)

Botón flotante "Actualizar datos" que refresca predicciones si hay cambios de última hora (lesiones, alineaciones)

2. Página de Detalle de Predicción
Vista profunda de un partido específico con todo el análisis que sustenta la predicción.

Elementos y comportamiento:

Encabezado con escudos, nombres de equipos, fecha, estadio y árbitro

Marcador predicho grande y visible (ej. "2 - 1") con barra de confianza (%)

Tabla de probabilidades por resultado: victoria local / empate / victoria visitante con porcentajes

Gráfico de distribución de marcadores posibles (top 5 marcadores más probables con su %) — al pasar el cursor muestra el detalle numérico

Pestañas interactivas: "Forma reciente" (últimos 5 partidos de cada equipo con iconos W/D/L clicables que expanden el resultado completo), "Head to Head" (histórico de enfrentamientos directos), "Estadísticas clave" (xG, posesión promedio, goles esperados)

Sección "Factores considerados por el modelo" listando variables usadas (lesiones, racha, local/visitante) con iconos explicativos

Botón "Guardar predicción" (requiere login) que la añade al historial personal del usuario

Botón "Compartir" que genera imagen/link de la predicción para redes sociales

3. Página de Ligas y Calendario
Explorador de competiciones y calendario completo de partidos.

Elementos y comportamiento:

Grid de tarjetas de ligas (Premier League, La Liga, Serie A, etc.) con logo — clic navega a la vista de esa liga

Dentro de cada liga: tabla de clasificación actual (posición, puntos, PJ, DG) y lista de próximos partidos con predicción resumida

Selector de temporada/jornada mediante dropdown

Al hacer clic en cualquier partido → redirige a Página de Detalle de Predicción

4. Página de Perfil de Equipo
Ficha completa de un equipo con su rendimiento histórico y actual.

Elementos y comportamiento:

Encabezado con escudo, nombre, liga, estadio, entrenador

Gráfico de línea de rendimiento (puntos por jornada) de la temporada actual, interactivo (hover muestra el partido y resultado)

Lista de próximos partidos del equipo con predicción rápida por cada uno

Sección "Jugadores clave" con mini-tarjetas (foto, nombre, posición, goles/asistencias) — clic abre modal con estadísticas del jugador

Historial de enfrentamientos contra rivales frecuentes en tabla filtrable

5. Página de Historial Personal (requiere cuenta)
Panel donde el usuario ve sus predicciones guardadas y su precisión de seguimiento.

Elementos y comportamiento:

Tabla de predicciones guardadas: partido, predicción del modelo, resultado real (una vez jugado), acierto/error marcado con icono ✅/❌

Filtro por rango de fechas y por liga

Gráfico de "precisión acumulada del modelo" mostrando % de aciertos en el tiempo

Botón "Eliminar" por fila para quitar predicciones guardadas

6. Página de Login / Registro
Autenticación simple para guardar predicciones y personalizar la experiencia.

Elementos y comportamiento:

Formulario con email/contraseña y opción de login social (Google)

Validación en tiempo real de campos (formato email, longitud contraseña)

Al registrarse exitosamente → redirige automáticamente al Home con mensaje de bienvenida

7. Página de Configuración/Ajustes
Preferencias del usuario sobre notificaciones y visualización.

Elementos y comportamiento:

Toggle para notificaciones (email/push) de partidos guardados próximos a jugarse

Selector de ligas favoritas (checkboxes) que personalizan el Home

Toggle de tema claro/oscuro

Consideraciones de Desarrollo Económico
Comenzar con datos gratuitos (StatsBomb, Understat) y un modelo Random Forest/Poisson simple entrenado localmente, evitando pagar APIs premium hasta validar demanda
doria
+1

Reutilizar y adaptar código abierto bien calificado (SoccerPredictor_byRichardSzita, AIFootballPredictions) en lugar de programar el pipeline de ML desde cero, ahorrando tiempo de desarrollo
github
+1

Desplegar en tiers gratuitos (Vercel, Supabase, Cloudflare) durante el MVP, escalando solo cuando haya usuarios reales