from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button


class MyAppLayout(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation='vertical', padding=20, spacing=15, **kwargs)

        # Title
        self.title = Label(
            text="Simple Test App",
            font_size=24,
            size_hint=(1, 0.2)
        )
        self.add_widget(self.title)

        # Text Input
        self.input = TextInput(
            hint_text="Type something...",
            multiline=False,
            size_hint=(1, 0.2)
        )
        self.add_widget(self.input)

        # Button
        self.button = Button(
            text="Show Text",
            size_hint=(1, 0.2)
        )
        self.button.bind(on_press=self.show_text)
        self.add_widget(self.button)

        # Output Label
        self.output = Label(
            text="Your text will appear here",
            size_hint=(1, 0.4)
        )
        self.add_widget(self.output)

    def show_text(self, instance):
        user_text = self.input.text.strip()
        if user_text:
            self.output.text = f"You typed: {user_text}"
        else:
            self.output.text = "Please enter some text!"


class MyApp(App):
    def build(self):
        return MyAppLayout()


if __name__ == "__main__":
    MyApp().run()