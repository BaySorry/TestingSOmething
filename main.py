import sys
import os

# s0dıa.py'nin kodunu buraya entegre ediyoruz
# Konsol çıktısını Kivy TextInput'e yönlendiriyoruz

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.label import Label
from kivy.clock import Clock
from kivy.utils import platform

class TerminalOutput:
    def __init__(self, text_widget):
        self.text_widget = text_widget
        self.buffer = ""

    def write(self, text):
        self.buffer += text
        Clock.schedule_once(self.update_widget)

    def update_widget(self, dt):
        self.text_widget.text += self.buffer
        self.text_widget.cursor = (len(self.text_widget.text), 0)
        self.buffer = ""

    def flush(self):
        pass


class ConsoleApp(App):
    def build(self):
        layout = BoxLayout(orientation="vertical", spacing=5, padding=10)

        self.output = TextInput(
            readonly=True,
            font_size=16,
            background_color=[0.1, 0.1, 0.1, 1],
            foreground_color=[0, 1, 0, 1],
            cursor_color=[0, 1, 0, 1],
        )

        self.input = TextInput(
            font_size=16,
            size_hint_y=0.15,
            background_color=[0.15, 0.15, 0.15, 1],
            foreground_color=[1, 1, 1, 1],
            multiline=False,
        )
        self.input.bind(on_text_validate=self.on_enter)

        layout.add_widget(self.output)
        layout.add_widget(self.input)

        # stdout'u yakala
        self.old_stdout = sys.stdout
        sys.stdout = TerminalOutput(self.output)

        # Programı başlat
        self.input_disabled = False
        self.command_buffer = ""
        self.awaiting_input = False
        self.input_callback = None

        Clock.schedule_once(lambda dt: self.run_program(), 0.5)

        return layout

    def run_program(self):
        print("=== HOŞ GELDİN ===")
        print("1- Mesaj Yaz")
        print("2- Çıkış")
        self.prompt()

    def prompt(self):
        print("\nSeçim: ", end="", flush=True)
        self.awaiting_input = True
        self.input_callback = self.handle_menu_choice

    def handle_menu_choice(self, text):
        text = text.strip()
        if text == "1":
            print("Mesajınız: ", end="", flush=True)
            self.input_callback = self.handle_message
        elif text == "2":
            print("Güle güle!")
            self.stop()
        else:
            print("1 veya 2 seçin!")
            self.prompt()

    def handle_message(self, text):
        print(f"\n{text}")
        self.prompt()

    def on_enter(self, instance):
        if self.awaiting_input:
            text = instance.text
            instance.text = ""
            self.awaiting_input = False
            cb = self.input_callback
            self.input_callback = None
            if cb:
                cb(text)

    def on_stop(self):
        sys.stdout = self.old_stdout


if __name__ == "__main__":
    ConsoleApp().run()
