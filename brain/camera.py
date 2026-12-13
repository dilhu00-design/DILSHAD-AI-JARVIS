import os
import threading
from pathlib import Path

class JarvisCamera:

    def __init__(self):
        self.last_image = None
        self.available = False

    def check_camera(self):
        try:
            from jnius import autoclass
            autoclass("org.kivy.android.PythonActivity")
            self.available = True
            return True
        except Exception:
            return False

    def camera_status(self):
        if self.check_camera():
            return "Android Camera API دستیاب ہے۔"
        return "Camera native integration ابھی درکار ہے۔"

    def set_image(self, image_path):
        path = Path(image_path)

        if path.exists():
            self.last_image = str(path)
            return True

        return False
