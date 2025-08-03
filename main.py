import kivy
import kivymd

from kivymd.app import MDApp

from kivymd.uix.screen import MDScreen

class HomeScreen(MDScreen):
    pass

from kivymd.uix.screen import MDScreen

class ScanScreen(MDScreen):
    pass


class MainApp(MDApp):
    def build(self):
        self.theme_cls.primary_palette = "DeepPurple"
        self.theme_cls.primary_hue = "A700"
        self.theme_cls.theme_style = "Dark"  # or "Light"

        return
    def close(self):
        quit()

    def scanSlipScreen(self):
        self.root.current = 'scan'

    def home(self):
        self.root.current = 'home'

MainApp().run()

