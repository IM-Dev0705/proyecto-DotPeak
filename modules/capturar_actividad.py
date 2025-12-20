# capturar_actividad.py
# Módulo para capturar actividades usando psutil o activitywatch

import psutil
import time
from notion_api import leerBaseDeDatosNotion

def capturar_actividad( horaInicio, horaFin):
    """
    Captura la actividad del usuario durante un período de tiempo especificado.
    """

    Actividad = {}

    