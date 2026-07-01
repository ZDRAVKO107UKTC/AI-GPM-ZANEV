"""Тънък клиент към Ollama REST API (/api/chat).

Ollama слуша локално на localhost:11434 и не иска ключ. Това е единственото
място, което говори с модела — ако някой ден минеш към друг локален сървър,
сменяш само тук.
"""
import json
import requests

import config


def check_ollama():
    """Връща (наличен: bool, съобщение: str, модели: list[str])."""
    try:
        r = requests.get(f"{config.OLLAMA_URL}/api/tags", timeout=5)
        r.raise_for_status()
        models = [m.get("name", "") for m in r.json().get("models", [])]
        return True, "OK", models
    except requests.exceptions.ConnectionError:
        return False, "Ollama не отговаря. Стартирай 'ollama serve'.", []
    except Exception as e:  # noqa: BLE001
        return False, f"Грешка при връзка с Ollama: {e}", []


def chat_stream(messages, model=None, temperature=None):
    """Стриймва съдържанието на отговора парче по парче.

    messages: списък от {"role": "system|user|assistant", "content": "..."}
    """
    model = model or config.MODEL
    temperature = config.TEMPERATURE if temperature is None else temperature
    payload = {
        "model": model,
        "messages": messages,
        "stream": True,
        "options": {"temperature": temperature},
    }
    with requests.post(
        f"{config.OLLAMA_URL}/api/chat",
        json=payload,
        stream=True,
        timeout=config.REQUEST_TIMEOUT,
    ) as r:
        r.raise_for_status()
        for line in r.iter_lines():
            if not line:
                continue
            try:
                data = json.loads(line)
            except json.JSONDecodeError:
                continue
            chunk = (data.get("message") or {}).get("content", "")
            if chunk:
                yield chunk
            if data.get("done"):
                break


def chat(messages, model=None, temperature=None):
    """Не-стриймнат вариант — събира целия отговор в низ."""
    return "".join(chat_stream(messages, model=model, temperature=temperature))
