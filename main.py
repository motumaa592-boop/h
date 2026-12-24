from kivymd.app import MDApp
from kivymd.uix.label import MDLabel
from kivymd.uix.button import MDRaisedButton
from kivymd.uix.boxlayout import MDBoxLayout


class LearningApp(MDApp):

    def build(self):
        self.theme_cls.primary_palette = "Green"

        layout = MDBoxLayout(
            orientation="vertical",
            padding=25,
            spacing=20
        )

        layout.add_widget(
            MDLabel(
                text="MOTUMA LEARNING",
                halign="center"
            )
        )

        self.message = MDLabel(
            text="Baga nagaan dhuftan!",
            halign="center"
        )

        button = MDRaisedButton(
            text="JALQABI",
            pos_hint={"center_x": 0.5}
        )

        button.bind(on_release=self.change_text)

        layout.add_widget(self.message)
        layout.add_widget(button)

        return layout

    def change_text(self, instance):
        self.message.text = "Barnoota kee itti fufi!"


LearningApp().run()