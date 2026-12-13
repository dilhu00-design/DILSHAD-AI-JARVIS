import os
from pathlib import Path

CONFIG_DIR = Path.home() / ".dilshad_jarvis"
CONFIG_FILE = CONFIG_DIR / ".env"

def load_config():
    CONFIG_DIR.mkdir(parents=True, exist_ok=True)

    if not CONFIG_FILE.exists():
        CONFIG_FILE.write_text(
            "OPENAI_API_KEY=\n"
            "AI_MODEL=gpt-4.1-mini\n"
            "AI_URL=https://api.openai.com/v1/chat/completions\n"
        )

    for line in CONFIG_FILE.read_text().splitlines():
        if "=" in line and not line.startswith("#"):
            key, value = line.split("=", 1)
            os.environ[key.strip()] = value.strip()

def save_api_key(key):
    load_config()
    lines = CONFIG_FILE.read_text().splitlines()

    lines = [
        "OPENAI_API_KEY=" + key if x.startswith("OPENAI_API_KEY=") else x
        for x in lines
    ]

    CONFIG_FILE.write_text("\n".join(lines) + "\n")
    CONFIG_FILE.chmod(0o600)
