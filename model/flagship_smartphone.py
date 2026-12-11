from model.base_smartphone import BaseSmartphone
from model.form_field import FormField


class FlagshipSmartphone(BaseSmartphone):
    CATEGORY = "Флагманский"
    BUTTON_TEXT = "Флагманские"
    BUTTON_COLOR = "#6BC1EC"
    HOVER_COLOR = "#1909F7"
    CHART_COLOR = "#1F77B4"
    IMAGE = "images/flagship.png"
    UNIQUE_FIELD = FormField(
        "wireless_charge", "Беспроводная зарядка (Вт)", int, hint="например, 15"
    )

    def __init__(self, brand, screen, battery, memory, color, wireless_charge):
        super().__init__(brand, screen, battery, memory, color)
        self._wireless_charge = wireless_charge

    def get_unique_value(self):
        return self._wireless_charge

    def get_unique_param(self):
        return f"Беспроводная зарядка: {self._wireless_charge} Вт"
