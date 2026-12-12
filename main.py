__version__ = "1.0.0"

from kivy.app import App
from kivy.lang import Builder
from kivy.uix.boxlayout import BoxLayout
from kivy.core.window import Window

KV = '''
BoxLayout:
    orientation: "vertical"
    padding: 18
    spacing: 15

    canvas.before:
        Color:
            rgba: 0.025, 0.045, 0.11, 1
        Rectangle:
            pos: self.pos
            size: self.size

    Label:
        text: "DILSHAD AI"
        font_size: "30sp"
        bold: True
        color: 0.2, 0.75, 1, 1
        size_hint_y: 0.12

    Label:
        text: "J A R V I S  •  ANDROID EDITION"
        font_size: "13sp"
        color: 0.6, 0.8, 1, 1
        size_hint_y: 0.06

    Label:
        text: "🤖"
        font_size: "90sp"
        size_hint_y: 0.30

    Label:
        id: status
        text: "السلام علیکم! میں آپ کا معاون ہوں۔"
        font_size: "17sp"
        color: 1, 1, 1, 1
        size_hint_y: 0.12

    TextInput:
        id: message
        hint_text: "اپنا پیغام لکھیں..."
        multiline: False
        size_hint_y: 0.09

    Button:
        text: "SEND MESSAGE"
        size_hint_y: 0.10
        background_color: 0.05, 0.4, 0.85, 1
        on_release: app.send_message()

    Button:
        text: "🎤  VOICE ASSISTANT"
        size_hint_y: 0.10
        background_color: 0.05, 0.55, 0.55, 1
        on_release: app.voice_message()

    Label:
        text: "DILSHAD AI JARVIS"
        color: 0.5, 0.65, 0.8, 1
        size_hint_y: 0.06
'''

class JarvisApp(App):
    def build(self):
        self.title = "DILSHAD AI JARVIS"
        Window.clearcolor = (0.025, 0.045, 0.11, 1)
        return Builder.load_string(KV)

    def send_message(self):
        msg = self.root.ids.message.text.strip()
        if msg:
            self.root.ids.status.text = "آپ: " + msg
            self.root.ids.message.text = ""

    def voice_message(self):
        self.root.ids.status.text = "وائس فیچر اگلے مرحلے میں شامل ہوگا۔"

JarvisApp().run()
