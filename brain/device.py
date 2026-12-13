import subprocess
import shutil

class JarvisDevice:

    APPS = {
        "whatsapp": "com.whatsapp",
        "youtube": "com.google.android.youtube",
        "chrome": "com.android.chrome",
        "telegram": "org.telegram.messenger",
        "settings": "com.android.settings",
        "play store": "com.android.vending"
    }

    def open_app(self, name):
        package = self.APPS.get(name.lower().strip())

        if not package:
            return "یہ ایپ فہرست میں موجود نہیں۔"

        try:
            result = subprocess.run(
                [
                    "am", "start",
                    "-a", "android.intent.action.MAIN",
                    "-c", "android.intent.category.LAUNCHER",
                    "-p", package
                ],
                capture_output=True,
                text=True,
                timeout=10
            )

            if result.returncode == 0:
                return "ایپ کھولنے کی درخواست بھیج دی گئی۔"

            return "ایپ نہیں کھل سکی۔"

        except Exception as error:
            return f"Android Error: {error}"

    def device_status(self):
        try:
            return subprocess.check_output(
                ["getprop", "ro.product.model"],
                text=True
            ).strip()
        except Exception:
            return "Android device connected"
