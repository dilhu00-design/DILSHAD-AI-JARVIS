import os
import threading

from kivy.app import App
from kivy.lang import Builder
from kivy.clock import Clock
from brain.controller import JarvisController

KV = '''
BoxLayout:
    orientation: "vertical"
    padding: 18
    spacing: 12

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
        size_hint_y: 0.10

    Label:
        text: "JARVIS • ANDROID EDITION 🤖"
        color: 0.6, 0.8, 1, 1

    Label:
        id: status
        text: "السلام علیکم! میں تیار ہوں۔"
        color: 1, 1, 1, 1
        font_size: "17sp"

    TextInput:
        id: message
        hint_text: "دلشاد، اپنا پیغام لکھیں..."
        multiline: False
        size_hint_y: 0.10

    Button:
        text: "SEND TO JARVIS"
        size_hint_y: 0.12
        on_release: app.send_message()

    Button:
        text: "CLEAR"
        size_hint_y: 0.10
        on_release: app.clear_chat()
'''

class JarvisApp(App):

    def build(self):
        self.title = "DILSHAD AI JARVIS"
        self.jarvis = JarvisController()
        return Builder.load_string(KV)

    def send_message(self):
        msg = self.root.ids.message.text.strip()

        if not msg:
            return

        self.root.ids.message.text = ""
        self.root.ids.status.text = "JARVIS سوچ رہا ہے..."

        threading.Thread(
            target=self.get_answer,
            args=(msg,),
            daemon=True
        ).start()

    def get_answer(self, msg):
        answer = self.jarvis.process(msg)

        Clock.schedule_once(
            lambda dt: self.show_answer(answer)
        )

    def show_answer(self, answer):
        self.root.ids.status.text = answer

    def clear_chat(self):
        self.root.ids.status.text = "السلام علیکم! میں تیار ہوں۔"

JarvisApp().run()
