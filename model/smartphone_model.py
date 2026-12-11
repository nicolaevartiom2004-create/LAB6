from model.filter_option import FilterOption
from model.smartphone_factory import SmartphoneFactory
from model.battery_chart import BatteryChart
from model.screen_chart import ScreenChart
from model.category_count_chart import CategoryCountChart
from model.average_battery_chart import AverageBatteryChart


class SmartphoneModel:
    """Model: вся работа с данными. Сами данные хранятся в PostgreSQL."""

    RESET_BUTTON_TEXT = "Все объекты / Сброс"

    def __init__(self, repository):
        self._repository = repository

        # Реестр графиков. Новый график - новый класс + одна строка здесь.
        self._charts = [
            BatteryChart(),
            ScreenChart(),
            CategoryCountChart(),
            AverageBatteryChart(),
        ]

    def initialize(self):
        """Готовит хранилище: при первом запуске создаёт таблицу и данные на сервере."""
        self._repository.initialize()

    # --- чтение (каждый раз прямо из базы данных) ---
    def get_all(self):
        return self._repository.get_all()

    def get_by_category(self, category):
        """category = None возвращает все объекты."""
        if category is None:
            return self.get_all()
        return self._repository.get_by_category(category)

    def get_filter_options(self):
        """Кнопки фильтра строятся по реестру типов, а не по данным:
        после удаления всех объектов категории её кнопка не пропадёт."""
        options = [t.get_filter_option() for t in SmartphoneFactory.get_types()]
        options.append(FilterOption(self.RESET_BUTTON_TEXT, None))
        return options

    def get_categories(self):
        return [t.get_category() for t in SmartphoneFactory.get_types()]

    def get_form_fields(self, category):
        return SmartphoneFactory.get_type(category).get_form_fields()

    # --- графики ---
    def get_chart_names(self):
        return [chart.get_name() for chart in self._charts]

    def get_chart_data(self, name, descending=False):
        """Возвращает ChartData для графика с указанным названием."""
        for chart in self._charts:
            if chart.get_name() == name:
                return chart.build(self.get_all(), descending)
        raise ValueError(f"Неизвестный график: {name}")

    # --- изменение (сразу на сервер) ---
    def add_phone(self, category, raw_values):
        """Проверяет введённые строки, создаёт смартфон и сохраняет его в базе.

        Бросает ValueError, если какое-то поле заполнено неверно,
        и DatabaseError, если не удалось сохранить на сервере.
        """
        phone_type = SmartphoneFactory.get_type(category)
        values = {}
        for field in phone_type.get_form_fields():
            raw = raw_values.get(field.get_key(), "")
            values[field.get_key()] = field.parse(raw)
        self._repository.add(phone_type.from_values(values))

    def remove_phone(self, phone_id):
        self._repository.delete(phone_id)
