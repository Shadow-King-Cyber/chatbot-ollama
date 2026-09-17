"""Bot de chat simple por consola usando un modelo local con Ollama."""
import os
from pathlib import Path

from dotenv import load_dotenv
from openai import APIConnectionError, APIStatusError, OpenAI, OpenAIError

# Carga el .env si existe (es opcional: el bot funciona con los valores por defecto)
load_dotenv(Path(__file__).resolve().parent / ".env")

# Ollama corre local y expone una API compatible con OpenAI.
# Puedes cambiar el modelo o el host aquí, o en un archivo .env (ver .env.example).
BASE_URL = os.environ.get("OLLAMA_HOST", "http://localhost:11434/v1")
MODEL = os.environ.get("OLLAMA_MODEL", "llama3.2")

# Define cómo se comporta el bot
SYSTEM_PROMPT = "Eres un asistente útil. Respondes de forma clara y breve, en español."


def main() -> None:
    # Ollama no necesita una clave real; el api_key es obligatorio pero no se usa.
    client = OpenAI(base_url=BASE_URL, api_key="ollama")

    # Historial de la conversación, para que el bot recuerde el contexto de la sesión
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]

    print(f"Bot listo (modelo: {MODEL}). Escribe tu mensaje (o 'salir' para terminar).\n")

    while True:
        try:
            user_input = input("Tú: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n¡Hasta luego!")
            break

        if not user_input:
            continue
        if user_input.lower() in {"salir", "exit", "quit"}:
            print("¡Hasta luego!")
            break

        messages.append({"role": "user", "content": user_input})

        try:
            response = client.chat.completions.create(model=MODEL, messages=messages)
        except APIConnectionError as error:
            print(f"No se pudo conectar a Ollama en localhost:11434, ¿está corriendo? ({error})\n")
            messages.pop()  # descarta el mensaje que no se pudo responder
            continue
        except APIStatusError as error:
            status = getattr(error, "status_code", None)
            print(f"Error de la API de Ollama (HTTP {status}): {error}")
            print(f"¿Descargaste el modelo? Ejecuta 'ollama pull {MODEL}'.\n")
            messages.pop()  # descarta el mensaje que no se pudo responder
            continue
        except OpenAIError as error:
            print(f"Error al llamar al modelo: {error}")
            print(f"Revisa que Ollama esté corriendo y que hayas hecho 'ollama pull {MODEL}'.\n")
            messages.pop()  # descarta el mensaje que no se pudo responder
            continue

        answer = response.choices[0].message.content
        messages.append({"role": "assistant", "content": answer})
        print(f"Bot: {answer}\n")


if __name__ == "__main__":
    main()
