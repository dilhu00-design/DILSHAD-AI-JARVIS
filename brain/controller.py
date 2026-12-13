from brain.assistant import JarvisBrain
from brain.device import JarvisDevice
from brain.camera import JarvisCamera
from brain.voice import JarvisVoice


class JarvisController:

    def __init__(self):
        self.ai = JarvisBrain()
        self.device = JarvisDevice()
        self.camera = JarvisCamera()
        self.voice = JarvisVoice()

    def process(self, message):
        text = message.strip().lower()

        if text.startswith("open "):
            app_name = text.replace("open ", "", 1)
            return self.device.open_app(app_name)

        if "camera status" in text:
            return self.camera.camera_status()

        return self.ai.ask(message)
