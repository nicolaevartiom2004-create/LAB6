from model.base_smartphone import BaseSmartphone
from model.form_field import FormField


class BudgetSmartphone(BaseSmartphone):
    CATEGORY = "Бюджетный"
    BUTTON_TEXT = "Бюджетные"
    BUTTON_COLOR = "#241919"
    HOVER_COLOR = "#444444"
    CHART_COLOR = "#2CA02C"
    IMAGE = "images/budget.png"
    UNIQUE_FIELD = FormField(
        "plastic_type", "Материал корпуса",
        options=["Матовый пластик", "Глянцевый пластик", "Текстурированный пластик"],
    )

    def __init__(self, brand, screen, battery, memory, color, plastic_type):
        super().__init__(brand, screen, battery, memory, color)
        self._plastic_type = plastic_type

    def get_unique_value(self):
        return self._plastic_type

    def get_unique_param(self):
        return f"Материал корпуса: {self._plastic_type}"
