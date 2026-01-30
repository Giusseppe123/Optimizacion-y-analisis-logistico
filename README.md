# 🚀 Sistema de Optimización Logística con IA

Sistema avanzado de optimización para problemas de transporte y asignación, potenciado con análisis de Inteligencia Artificial mediante Google Gemini.

## 📋 Descripción

Este proyecto implementa dos algoritmos clásicos de Investigación de Operaciones:

- **Método de Vogel (VAM)**: Para problemas de transporte con múltiples orígenes y destinos
- **Algoritmo Húngaro**: Para problemas de asignación óptima 1-a-1

Además, integra **Google Gemini AI** para generar análisis estratégicos, identificar patrones y proporcionar recomendaciones ejecutivas basadas en los resultados de optimización.

## ✨ Características

- 🎯 **Dos modos de entrada**: Consola interactiva o archivo JSON
- 📊 **Análisis comparativo**: Compara resultados entre diferentes métodos
- 🤖 **IA integrada**: Análisis estratégico automatizado con Gemini
- 📈 **Análisis temporal**: Detecta tendencias entre múltiples periodos
- 📄 **Reportes profesionales**: Genera documentos Markdown detallados
- 🎨 **Interfaz mejorada**: Salida formateada con emojis y colores

## 🛠️ Tecnologías Utilizadas

- **Python 3.x**
- **Google Generative AI (Gemini)**: Análisis con IA
- **Munkres**: Implementación del algoritmo Húngaro
- **python-dotenv**: Gestión de variables de entorno

## 📦 Instalación

### 1. Clonar el repositorio

```bash
git clone <URL_DEL_REPOSITORIO>
cd Proyecto
```

### 2. Instalar dependencias

```bash
pip install google-generativeai munkres python-dotenv
```

### 3. Configurar API Key de Google Gemini

1. Obtén tu API key en [Google AI Studio](https://makersuite.google.com/app/apikey)

2. Copia el archivo de ejemplo:
   ```bash
   copy .env.example .env
   ```

3. Edita `.env` y agrega tu API key:
   ```
   GEMINI_API_KEY=tu_api_key_aqui
   ```

## 🚀 Uso

### Modo Automático (JSON)

```bash
python main.py
# Selecciona opción 2
```

El sistema cargará los datos desde `data_demo.json` y procesará todos los escenarios automáticamente.

### Modo Manual (Consola)

```bash
python main.py
# Selecciona opción 1
```

Ingresa los datos manualmente siguiendo las instrucciones en pantalla.

## 📁 Estructura del Proyecto

```
Proyecto/
├── main.py                    # Programa principal
├── apoyo.py                   # Clase Matriz (gestión de datos)
├── voguel_transporte.py       # Algoritmo de Vogel
├── hungaro_asignacion.py      # Algoritmo Húngaro
├── gemini.py                  # Integración con IA
├── data_demo.json             # Datos de ejemplo
├── .env.example               # Plantilla de configuración
├── .env                       # Configuración real (NO SUBIR)
├── .gitignore                 # Archivos ignorados por Git
├── SEGURIDAD_GIT.md          # Guía de seguridad
└── Reportes/                  # Reportes generados
    ├── *_Mes_1_*.md
    ├── *_Mes_2_*.md
    └── *_ANALISIS_GLOBAL_*.md
```

## 📊 Ejemplo de Datos (JSON)

```json
{
  "proyecto": "SAOAL - Análisis Logístico 2026",
  "configuracion": {
    "moneda": "USD",
    "algoritmo_transporte": "Vogel",
    "algoritmo_asignacion": "Hungaro"
  },
  "escenarios": [
    {
      "periodo": "Mes 1",
      "tipo_problema": "transporte",
      "datos": {
        "origenes": ["Planta A", "Planta B"],
        "destinos": ["Centro 1", "Centro 2", "Centro 3"],
        "matriz_costos": [
          [10, 15, 20],
          [12, 18, 14]
        ],
        "oferta": [500, 700],
        "demanda": [400, 400, 400]
      }
    }
  ]
}
```

## 🔐 Seguridad

⚠️ **IMPORTANTE**: El archivo `.env` contiene tu API key y **NO debe subirse al repositorio**.

- ✅ `.env` está protegido en `.gitignore`
- ✅ Usa `.env.example` como plantilla
- ✅ Nunca compartas tu API key públicamente

Ver [SEGURIDAD_GIT.md](SEGURIDAD_GIT.md) para más detalles.

## 📈 Reportes Generados

El sistema genera tres tipos de reportes en formato Markdown:

1. **Reportes individuales**: Análisis detallado de cada periodo
2. **Reporte comparativo**: Análisis de tendencias entre periodos
3. **Análisis de IA**: Conclusiones estratégicas y recomendaciones






