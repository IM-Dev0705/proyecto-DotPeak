---

# 🚀 DotPeak
**Elevando tu productividad al máximo nivel mediante la integración inteligente.**

DotPeak es una herramienta diseñada para monitorizar el enfoque en aplicaciones específicas, actuando como un puente entre tus objetivos definidos en la nube (**Notion**) y tu actividad local.

---

## 📋 Descripción del Proyecto
El sistema permite gestionar flujos de trabajo de alto rendimiento mediante:
* **Objetivos de tiempo:** Definición de horas totales de enfoque por proyecto.
* **Stack de Aplicaciones:** Control de qué herramientas se deben usar para cada tarea específica.
* **Persistencia Local:** Registro de sesiones en archivos `JSON` para un control total de la data antes de cualquier exportación masiva.

---

## ✨ Características Principales
* **Sincronización con Notion:** Lectura dinámica de bases de datos para obtener metas y parámetros en tiempo real.
* **Captura de Actividad:** Monitorización automática de procesos del sistema.
* **Logging Estructurado:** Registro detallado de sesiones de trabajo listo para análisis.
* **Arquitectura Modular:** Diseñado para escalar fácilmente de logs locales a bases de datos relacionales o Excel.

---

## 📂 Estructura del Proyecto

```text
DotPeak/
├── main.py                   # Script principal de ejecución
├── config/                   # Configuración y parámetros (settings.json)
├── data/                     # Almacena datos de actividad y logs históricos
├── modules/                  # Lógica del sistema
│   ├── capturar_actividad.py # Captura de procesos del sistema
│   ├── procesador.py         # Análisis y procesamiento de datos
│   ├── notion_api.py         # Comunicación con la API de Notion
│   └── resumen.py            # Generación de reportes diarios          
└── requirements.txt          # Dependencias del proyecto

---

## 🛠️ Requisitos e Instalación

### Requisitos del Sistema

* **Python 3.8+**
* **Notion API Token** y acceso a la base de datos correspondiente.

### Instalación

1. Clonar el repositorio:
```bash
git clone [https://github.com/tu-usuario/DotPeak.git](https://github.com/tu-usuario/DotPeak.git)
cd DotPeak

```


2. Instalar las dependencias necesarias:
```bash
pip install -r requirements.txt

```


*Dependencias clave: `requests`, `psutil`, `notion-client`.*

---

## ⚙️ Configuración y Uso

### 1. Configuración

Antes de iniciar, actualiza el archivo `config/settings.json` con tus credenciales:

* `NOTION_TOKEN`: Tu Integration Secret de Notion.
* `DATABASE_ID`: El ID de tu base de datos de proyectos.

### 2. Ejecución

Para iniciar el monitor de productividad, ejecuta:

```bash
python main.py

```

---

## 🗺️ Roadmap (Próximas Mejoras)

* [ ] **Módulo de Exportación:** Automatización para subir logs de JSON a Notion/Excel.
* [ ] **Interfaz Gráfica (GUI):** Panel visual moderno para prescindir de la terminal.
* [ ] **Sistema de Calendario:** Visualización histórica de rachas y horas de enfoque.

---

Desarrollado con enfoque y café. ☕

```
