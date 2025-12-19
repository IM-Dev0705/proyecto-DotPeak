# notion_api.py
# Módulo para integración con Notion API
import requests
import json
import os
from notion_client import Client
from dotenv import load_dotenv
from datetime import datetime

 # 📌 Configuración del Archivo
FILE_PATH = "config/settings.json"
try:
    # --- PASO 1: Cargar los datos del JSON ---
    with open(FILE_PATH, 'r') as f:
        config_data = json.load(f)

    # 🔑 Asignar las variables (Token y ambos IDs)
    NOTION_TOKEN = config_data["notion_api_key"]
    DB_PROYECTOS_ID = config_data["notion_tareas_id"]
except FileNotFoundError:
    print(f"❌ Error: El archivo de configuración '{FILE_PATH}' no se encontró.")
    NOTION_TOKEN = ""
    DB_PROYECTOS_ID = ""

headers = {
    "Authorization": f"Bearer {NOTION_TOKEN}",
    "Content-Type": "application/json",
    "Notion-Version": "2022-06-28",
}

def leer_notion():
    """
    Lee datos desde Notion y los imprime en formato de tabla
    """
    pass

def escribir_notion(Nombre, Name_app, Goal, Actual_time, Done = False, Date = None):
    url = f"https://api.notion.com/v1/pages"
    data = {
        "parent": { "database_id": DB_PROYECTOS_ID },
        "properties": {
            "Nombre": {
                "title": [
                    {
                        "text": {
                            "content": Nombre
                        }
                    }
                ]
            },
            "Name_app": {
                "rich_text": [
                    {
                        "text": {
                            "content": Name_app
                        }
                    }
                ]
            },
            "Goal": {
                "rich_text": [
                    {
                        "text": {
                            "content": Goal
                        }
                    }
                ]
            },
            "Actual_time": {
                "number": Actual_time
            },
            "Done": {
                "checkbox": Done
            },
            "Date": {
                "date": {
                    "start": Date if Date else datetime.now().isoformat()
                }
            }
        } 
    }
    response = requests.post(url, headers=headers, json=data)  # Ejemplo de uso
    if response.status_code == 200:
        print("✅ Página creada exitosamente en Notion.")
    else:
        print(f"❌ Error al crear la página en Notion: {response.status_code} - {response.text}")

escribir_notion("Proyecto X", "App Y", "Completar la integración", 5, False)
