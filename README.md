# chatbot-ollama

Bot de chat simple por consola que usa un modelo de IA **corriendo localmente** en tu máquina con [Ollama](https://ollama.com). Mantiene el contexto durante la sesión.

Todo es local: **no necesitas API key, no hay límites de uso, no cuesta nada y tus datos nunca salen de tu computadora.** Ollama expone una API compatible con OpenAI, así que el bot está hecho con el SDK de OpenAI apuntando a tu Ollama local.

## Requisitos

- Python 3.10 o superior
- [Ollama](https://ollama.com) instalado
- Un modelo descargado (ver abajo)

## Paso 1: Instalar Ollama y descargar un modelo

1. Descarga e instala Ollama desde [ollama.com](https://ollama.com). En Windows queda corriendo en segundo plano automáticamente.
2. Descarga un modelo. Para empezar, `llama3.2` (3B) es ligero y va bien en la mayoría de laptops:

   ```bash
   ollama pull llama3.2
   ```

   Puedes ver tus modelos descargados con `ollama list`.

> **Sobre el tamaño del modelo:** los modelos de 3-4B (`llama3.2`, `gemma2:2b`, `phi4-mini`) corren bien en GPUs de 4-6 GB de VRAM. Si tu GPU tiene 8 GB o más, puedes probar modelos de 7-8B como `llama3.1:8b` o `qwen2.5:7b` para mejor calidad. Los modelos más pequeños son más rápidos.

## Paso 2: Instalar el proyecto

```bash
# 1. Clonar el repositorio
git clone https://github.com/Shadow-King-Cyber/chatbot-ollama.git
cd chatbot-ollama

# 2. Crear y activar un entorno virtual
python -m venv .venv

# Windows:
.venv\Scripts\activate
# Linux / macOS:
source .venv/bin/activate

# 3. Instalar dependencias
pip install -r requirements.txt
```

## Uso

Con Ollama corriendo y el modelo descargado:

```bash
python bot.py
```

Escribe tu mensaje y el bot responde. Para terminar, escribe `salir` (o presiona `Ctrl+C`).

```
Bot listo (modelo: llama3.2). Escribe tu mensaje (o 'salir' para terminar).

Tú: hola, ¿qué puedes hacer?
Bot: Puedo responder preguntas, explicar temas y ayudarte con texto. ¿Qué necesitas?

Tú: salir
¡Hasta luego!
```

## Personalización

Puedes ajustar el bot en las primeras líneas de `bot.py`, o sin tocar el código creando un archivo `.env` (copia `.env.example`):

- **Modelo** — cambia `MODEL` (o `OLLAMA_MODEL` en el `.env`). Debe ser un modelo que hayas descargado con `ollama pull`.
- **Personalidad** — edita `SYSTEM_PROMPT` para cambiar el tono, el idioma o el estilo de las respuestas.

## Estructura

```
chatbot-ollama/
├── bot.py             # El bot
├── requirements.txt   # Dependencias
├── .env.example       # Configuración opcional (modelo, host)
├── .gitignore
└── README.md
```

## Licencia

MIT — puedes usar y modificar este código libremente.
