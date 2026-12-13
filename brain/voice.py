import os
import threading
import subprocess

class JarvisVoice:

    def speak(self, text):
        try:
            subprocess.Popen(
                ["termux-tts-speak", "-l", "ur", text]
            )
            return True
        except Exception:
            return False

    def listen(self):
        try:
            result = subprocess.run(
                ["termux-speech-to-text"],
                capture_output=True,
                text=True,
                timeout=60
            )
            return result.stdout.strip()
        except Exception:
            return ""

    def speak_async(self, text):
        threading.Thread(
            target=self.speak,
            args=(text,),
            daemon=True
        ).start()
