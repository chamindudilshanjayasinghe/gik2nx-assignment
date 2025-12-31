from kivy.lang import Builder # type: ignore
from kivy.clock import Clock # type: ignore
from kivy.metrics import dp # type: ignore

from kivymd.app import MDApp # type: ignore
from kivymd.uix.menu import MDDropdownMenu # type: ignore

from scraper import get_weather
from storage import save_records

# ---------------------------
# Sweden cities
# ---------------------------
CITIES = [
    "Stockholm", "Gothenburg", "Malmo", "Uppsala",
    "Orebro", "Vasteras", "Linkoping", "Helsingborg",
    "Jonkoping", "Norrkoping", "Falun", "Borlange"
]

KV = """
MDScreen:

    MDBoxLayout:
        orientation: "vertical"
        padding: dp(16)
        spacing: dp(16)

        # -------- Header --------
        MDLabel:
            text: "Weather Scraper – Task 4"
            font_style: "H5"
            halign: "center"

        # -------- City selector --------
        MDCard:
            padding: dp(16)
            radius: [16, 16, 16, 16]
            elevation: 2

            MDBoxLayout:
                orientation: "vertical"
                spacing: dp(12)

                MDLabel:
                    text: "Select City"
                    font_style: "Subtitle1"

                MDRaisedButton:
                    id: city_btn
                    text: "Choose city"
                    on_release: app.open_city_menu()

        # -------- Fetch button --------
        MDRaisedButton:
            text: "Fetch Weather"
            md_bg_color: app.theme_cls.primary_color
            on_release: app.start_fetch()

        # -------- Result card --------
        MDCard:
            padding: dp(16)
            radius: [16, 16, 16, 16]
            elevation: 2

            MDBoxLayout:
                orientation: "vertical"
                spacing: dp(8)

                MDLabel:
                    text: "Result"
                    font_style: "Subtitle1"

                MDLabel:
                    id: city_val
                    text: "City: -"

                MDLabel:
                    id: source_val
                    text: "Source: -"

                MDLabel:
                    id: temp_val
                    text: "Temperature: -"

                MDLabel:
                    id: cond_val
                    text: "Condition: -"

                MDLabel:
                    id: time_val
                    text: "Timestamp: -"

        # -------- Status --------
        MDLabel:
            id: status_label
            text: ""
            halign: "center"
            theme_text_color: "Secondary"
"""

class Task4App(MDApp):
    def build(self):
        self.title = "Task 4 – Weather App"
        self.selected_city = None

        self.city_menu = MDDropdownMenu(
            caller=None,
            items=[
                {
                    "text": city,
                    "viewclass": "OneLineListItem",
                    "on_release": lambda x=city: self.set_city(x),
                }
                for city in CITIES
            ],
            width_mult=4,
        )

        return Builder.load_string(KV)

    # ---------------------------
    # Dropdown handling
    # ---------------------------
    def open_city_menu(self):
        self.city_menu.caller = self.root.ids.city_btn
        self.city_menu.open()

    def set_city(self, city):
        self.selected_city = city
        self.root.ids.city_btn.text = city
        self.city_menu.dismiss()

    # ---------------------------
    # Fetch weather
    # ---------------------------
    def start_fetch(self):
        if not self.selected_city:
            self.root.ids.status_label.text = "⚠️ Please select a city"
            return

        self.root.ids.status_label.text = "Fetching weather..."
        Clock.schedule_once(lambda *_: self.fetch_weather(), 0)

    def fetch_weather(self):
        city_key = self.selected_city.lower()
        result = get_weather(city_key)

        # Save to text file
        save_records([result])

        # Update UI
        self.root.ids.city_val.text = f"City: {self.selected_city}"
        self.root.ids.source_val.text = f"Source: {result['source']}"
        self.root.ids.time_val.text = f"Timestamp: {result['timestamp']}"

        if "error" in result:
            self.root.ids.temp_val.text = "Temperature: -"
            self.root.ids.cond_val.text = "Condition: FAILED"
            self.root.ids.status_label.text = "❌ Failed to fetch weather"
        else:
            self.root.ids.temp_val.text = f"Temperature: {result['temperature']}"
            self.root.ids.cond_val.text = f"Condition: {result['condition']}"
            self.root.ids.status_label.text = "✅ Data saved to task4_weather.txt"

if __name__ == "__main__":
    Task4App().run()
