import sys
import os

# Agrega la raíz del proyecto al PYTHONPATH automáticamente,
# eliminando la necesidad de ejecutar pytest con PYTHONPATH=. manualmente.
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
