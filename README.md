# Productividad

Sistema de monitoreo y análisis de productividad personal con integración a Notion.

## Estructura

- **data/**: Almacena datos de actividad y logs
- **modules/**: Módulos principales del proyecto
  - `capturar_actividad.py`: Captura actividades del sistema
  - `procesador.py`: Procesa y analiza actividades
  - `notion_api.py`: Integración con Notion API
  - `resumen.py`: Genera reportes diarios
- **config/**: Configuración y parámetros
- **main.py**: Script principal

## Requisitos

- Python 3.8+
- psutil (para captura de actividades)
- notion-client (para integración con Notion)

## Instalación

```bash
pip install requirements.txt
```

## Configuración

Actualiza `config/settings.json` con tus credenciales de Notion.

## Uso

```bash
python main.py
```
