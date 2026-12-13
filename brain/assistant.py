import os
import requests
from brain.config import load_config

class JarvisBrain:

    def __init__(self):
        load_config()
        self.api_key = os.getenv("OPENAI_API_KEY", "")
        self.model = os.getenv("AI_MODEL", "gpt-4.1-mini")
        self.url = os.getenv(
            "AI_URL",
            "https://api.openai.com/v1/chat/completions"
        )

    def ask(self, message):
        if not self.api_key:
            return "براہ کرم پہلے AI API Key سیٹ کریں۔"

        try:
            response = requests.post(
                self.url,
                headers={
                    "Authorization": f"Bearer {self.api_key}",
                    "Content-Type": "application/json"
                },
                json={
                    "model": self.model,
                    "messages": [
                        {
                            "role": "system",
                            "content": (
                                "You are DILSHAD AI JARVIS. "
                                "Speak in natural Pakistani Urdu. "
                                "Give short, intelligent and accurate answers. "
                                "Never claim an action succeeded unless verified."
                            )
                        },
                        {"role": "user", "content": message}
                    ],
                    "temperature": 0.5
                },
                timeout=45
            )

            response.raise_for_status()
            data = response.json()

            return data["choices"][0]["message"]["content"]

        except Exception as error:
            return "AI Connection Error: " + str(error)


if __name__ == "__main__":
    brain = JarvisBrain()
    print(brain.ask("السلام علیکم، اپنا تعارف کرو۔"))
