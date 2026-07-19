"""
Smoke test para el frontend Next.js.
Verifica que el build artifact esté presente y sea válido,
sin necesidad de levantar un servidor en vivo.

Para correr:
    cd /ruta/al/proyecto
    npm run build --prefix frontend  # genera .next/
    pytest backend/app/test_frontend_smoke.py -v
"""
import os
import pytest

FRONTEND_DIR = os.path.join(
    os.path.dirname(__file__), "..", "..", "frontend"
)


def test_frontend_directory_exists():
    """El directorio frontend/ debe existir en la raíz del proyecto."""
    assert os.path.isdir(FRONTEND_DIR), (
        f"El directorio frontend no existe en: {FRONTEND_DIR}"
    )


def test_frontend_package_json_exists():
    """package.json debe estar presente (proyecto Next.js inicializado)."""
    pkg = os.path.join(FRONTEND_DIR, "package.json")
    assert os.path.isfile(pkg), "Falta frontend/package.json"


def test_frontend_env_example_exists():
    """El template de variables de entorno debe estar versionado."""
    env_example = os.path.join(FRONTEND_DIR, ".env.local.example")
    assert os.path.isfile(env_example), "Falta frontend/.env.local.example"


def test_frontend_env_example_has_api_url():
    """.env.local.example debe declarar NEXT_PUBLIC_API_URL."""
    env_example = os.path.join(FRONTEND_DIR, ".env.local.example")
    with open(env_example) as f:
        content = f.read()
    assert "NEXT_PUBLIC_API_URL" in content, (
        "NEXT_PUBLIC_API_URL no está definida en .env.local.example"
    )


@pytest.mark.skipif(
    not os.path.isdir(os.path.join(FRONTEND_DIR, ".next")),
    reason="Build artifact .next/ no encontrado — ejecutar 'npm run build' primero",
)
def test_frontend_build_artifact_exists():
    """
    Verifica que el build de Next.js haya generado .next/.
    Se omite si el build no ha sido ejecutado (por ejemplo en CI sin step previo).
    """
    next_dir = os.path.join(FRONTEND_DIR, ".next")
    assert os.path.isdir(next_dir), ".next/ no existe tras el build"
    # El manifest de rutas debe estar presente
    build_manifest = os.path.join(next_dir, "build-manifest.json")
    assert os.path.isfile(build_manifest), (
        "build-manifest.json no encontrado en .next/ — build incompleto"
    )
