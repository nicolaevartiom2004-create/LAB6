from abc import abstractmethod

from model.phone_interface import PhoneInterface
from model.filter_option import FilterOption
from model.form_field import FormField


class BaseSmartphone(PhoneInterface):
    """Базовый класс смартфона (лаба 1).

    Константы описывают категорию, кнопку фильтра и поле формы добавления.
    Каждый дочерний класс задаёт свои значения.
    """

    CATEGORY = None        # название категории (по нему работает фильтр)
    BUTTON_TEXT = None     # текст кнопки фильтра
    BUTTON_COLOR = None    # цвет кнопки
    HOVER_COLOR = None     # цвет кнопки при наведении
    UNIQUE_FIELD = None    # поле формы для уникального параметра (FormField)
    CHART_COLOR = "#7F7F7F" # цвет столбцов этой категории на графиках
    IMAGE = "images/default.png"   # иконка категории (путь от папки проекта)

    MEMORY_OPTIONS = [
        "4/64 ГБ", "4/128 ГБ", "6/128 ГБ", "8/256 ГБ", "8/512 ГБ",
        "12/256 ГБ", "12/512 ГБ", "16/512 ГБ", "12/1 ТБ",
    ]
    COLOR_OPTIONS = [
        "Черный", "Белый", "Серебристый", "Золотой", "Зеленый",
        "Серый", "Титан", "Синий", "Красный",
    ]

    # Поля формы, общие для всех смартфонов
    COMMON_FIELDS = [
        FormField("brand", "Бренд", hint="например, Xiaomi Redmi 12"),
        FormField("screen", "Диагональ экрана (дюймы)", float, hint="например, 6.5"),
        FormField("battery", "Емкость батареи (мАч)", int, hint="например, 5000"),
        FormField("memory", "Память (ОЗУ/ПЗУ)", options=MEMORY_OPTIONS),
        FormField("color", "Цвет", options=COLOR_OPTIONS),
    ]

    def __init__(self, brand, screen, battery, memory, color):
        self._id = None              # присваивает модель при добавлении
        self._brand = brand          # Бренд
        self._screen = screen        # Диагональ экрана (дюймы)
        self._battery = battery      # Емкость батареи (мАч)
        self._memory = memory        # Объем памяти (ОЗУ/ПЗУ)
        self._color = color          # Цвет

    def set_parameters(self, screen, battery, memory):
        self._screen = screen
        self._battery = battery
        self._memory = memory

    def get_parameters(self):
        return f"Экран: {self._screen}\", Батарея: {self._battery} мАч, Память: {self._memory}"

    def get_id(self):
        return self._id

    def set_id(self, phone_id):
        self._id = phone_id

    def get_brand(self):
        return self._brand

    def get_screen(self):
        return self._screen

    def get_battery(self):
        return self._battery

    def get_memory(self):
        return self._memory

    def get_color(self):
        return self._color

    @abstractmethod
    def get_unique_param(self):
        """Уникальный параметр для вывода (с подписью), есть у каждого типа."""
        pass

    @abstractmethod
    def get_unique_value(self):
        """Само значение уникального параметра, без подписи (его хранит БД)."""
        pass

    # --- методы класса: работают и для самого класса, и для его объектов ---
    @classmethod
    def get_category(cls):
        return cls.CATEGORY

    @classmethod
    def get_chart_color(cls):
        return cls.CHART_COLOR

    @classmethod
    def get_image_path(cls):
        return cls.IMAGE

    @classmethod
    def get_filter_option(cls):
        """Описание кнопки фильтра для этой категории."""
        return FilterOption(
            cls.BUTTON_TEXT, cls.CATEGORY, cls.BUTTON_COLOR, cls.HOVER_COLOR
        )

    @classmethod
    def get_form_fields(cls):
        """Поля формы добавления: общие + уникальное."""
        return cls.COMMON_FIELDS + [cls.UNIQUE_FIELD]

    @classmethod
    def from_values(cls, values):
        """Создаёт объект из словаря уже проверенных значений формы."""
        return cls(
            values["brand"], values["screen"], values["battery"],
            values["memory"], values["color"],
            values[cls.UNIQUE_FIELD.get_key()],
        )
