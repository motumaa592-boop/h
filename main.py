from kivymd.app import MDApp
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.label import MDLabel
from kivymd.uix.button import MDRaisedButton
from kivymd.uix.textfield import MDTextField
from kivymd.uix.card import MDCard
from kivy.uix.scrollview import ScrollView
 

class MotumaSocialApp(MDApp):

    def build(self):
        self.theme_cls.primary_palette = "Green"
        self.theme_cls.theme_style = "Light"

        main = MDBoxLayout(
            orientation="vertical",
            padding=15,
            spacing=12
        )

        header = MDLabel(
            text="MOTUMA LEARNING NETWORK",
            font_style="H5",
            halign="center",
            size_hint_y=None,
            height=55
        )

        self.post_input = MDTextField(
            hint_text="Barreeffama kee asitti barreessi...",
            multiline=True,
            size_hint_y=None,
            height=100
        )

        post_button = MDRaisedButton(
            text="MAXXANSI"
        )
        post_button.bind(on_release=self.create_post)

        self.feed = MDBoxLayout(
            orientation="vertical",
            spacing=10,
            size_hint_y=None
        )

        self.feed.bind(
            minimum_height=self.feed.setter("height")
        )

        scroll = ScrollView()
        scroll.add_widget(self.feed)

        main.add_widget(header)
        main.add_widget(self.post_input)
        main.add_widget(post_button)
        main.add_widget(scroll)

        return main

    def create_post(self, instance):
        post_text = self.post_input.text.strip()

        if not post_text:
            return

        card = MDCard(
            orientation="vertical",
            padding=15,
            spacing=10,
            size_hint_y=None,
            height=130,
            elevation=2
        )

        card.add_widget(
            MDLabel(text="Barataa")
        )

        card.add_widget(
            MDLabel(text=post_text)
        )

        self.feed.add_widget(card)
        self.post_input.text = ""


MotumaSocialApp().run()