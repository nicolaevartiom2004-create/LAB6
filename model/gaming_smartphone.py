from model.base_smartphone import BaseSmartphone
from model.form_field import FormField


class GamingSmartphone(BaseSmartphone):
    CATEGORY = "Игровой"
    BUTTON_TEXT = "Игровые"
    BUTTON_COLOR = "#F85462"
    HOVER_COLOR = "#842673"
    CHART_COLOR = "#D62728"
    IMAGE = "images/gaming.png"
    UNIQUE_FIELD = FormField(
        "refresh_rate", "Частота экрана (Гц)", int,
        options=["60", "90", "120", "144", "165"],
    )

    def __init__(self, brand, screen, battery, memory, color, refresh_rate):
        super().__init__(brand, screen, battery, memory, color)
        self._refresh_rate = refresh_rate

    def get_unique_value(self):
        return self._refresh_rate

    def get_unique_param(self):
        return f"Частота экрана: {self._refresh_rate} Гц"
