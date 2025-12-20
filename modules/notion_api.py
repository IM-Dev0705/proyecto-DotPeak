#NOTION API MODULE
import requests
import os
import sys
import notion_client
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from config.control import verificar_tokens_notion

class NotionDatabase: 
    def __init__(self):
        self.settings = verificar_tokens_notion()
        if not self.settings:
            print("No se pudieron verificar los tokens.")
            return
        self.token = self.settings['notion_api_key']
        self.database_id = self.settings['notion_tareas_id']
        self.headers = {
            "Authorization": f"Bearer{self.token}",
            "Content-Type": "application/json",
        }
        self.base_url = "https://api.notion.com/v1"

    def LeerBaseDeDatosNotion(self):
        # Aquí iría el código para leer la base de datos de Notion
        url = f"{self.base_url}"
        data = {
            "parent": {"database_id": self.database_id},
            "properties":{
               "Nombre": {
                   "title":{
                       "text"
                   }
               }
            }
        }

        

    def EscribirBaseDeDatosNotion(self):
        # Aquí iría el código para escribir en la base de datos de Notion
        pass
