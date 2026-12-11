from model.database_error import DatabaseError
from presenter.card_data import CardData


class SmartphonePresenter:
    """Presenter: связывает Model и View. Model и View друг о друге не знают."""

    def __init__(self, model, view):
        self._model = model
        self._view = view
        self._current_category = None   # активный фильтр (None = все)
        self._chart_name = None         # выбранный график (None = ещё не открывали)
        self._chart_sorted = False      # сортировка столбцов по убыванию
        # View получает ссылку на Presenter, чтобы вызывать его методы (callback-и)
        self._view.set_presenter(self)

    def start(self):
        self._view.show_filters(self._model.get_filter_options())
        try:
            self._model.initialize()    # при первом запуске создаёт таблицу и данные на сервере
        except DatabaseError as error:
            self._view.show_error(str(error))
            self._view.show_cards([])
        else:
            self._refresh()
        self._view.run()

    # --- callback-и главного окна ---
    def on_filter_selected(self, category):
        self._current_category = category
        self._refresh()

    def on_delete_requested(self, phone_id):
        try:
            self._model.remove_phone(phone_id)
        except DatabaseError as error:
            self._view.show_error(str(error))
            return
        self._refresh()
        self._update_chart()

    def on_add_clicked(self):
        categories = self._model.get_categories()
        fields = self._model.get_form_fields(categories[0])
        self._view.show_add_window(categories, fields)

    def on_chart_clicked(self):
        names = self._model.get_chart_names()
        if self._chart_name not in names:
            self._chart_name = names[0]
        chart_data = self._load_chart()
        if chart_data is not None:
            self._view.show_chart_window(
                names, chart_data, self._chart_name, self._chart_sorted
            )

    # --- callback-и окна добавления ---
    def on_category_changed(self, category):
        self._view.show_add_form(self._model.get_form_fields(category))

    def on_add_confirmed(self, category, raw_values):
        try:
            self._model.add_phone(category, raw_values)
        except (ValueError, DatabaseError) as error:
            # ошибка ввода или сервера: окно остаётся открытым, можно исправить и повторить
            self._view.show_add_error(str(error))
            return

        self._view.close_add_window()
        # если новый объект не попадает под активный фильтр - показываем все
        if self._current_category not in (None, category):
            self._current_category = None
        self._refresh()
        self._update_chart()

    # --- callback-и окна с графиком ---
    def on_chart_changed(self, chart_name):
        self._chart_name = chart_name
        self._update_chart()

    def on_chart_sort_changed(self, is_sorted):
        self._chart_sorted = is_sorted
        self._update_chart()

    # --- внутренние методы ---
    def _refresh(self):
        try:
            phones = self._model.get_by_category(self._current_category)
        except DatabaseError as error:
            self._view.show_error(str(error))
            return
        self._view.show_cards([self._make_card(p) for p in phones])

    def _load_chart(self):
        """Берёт данные графика из модели. При ошибке БД показывает её и возвращает None."""
        try:
            return self._model.get_chart_data(self._chart_name, self._chart_sorted)
        except DatabaseError as error:
            self._view.show_error(str(error))
            return None

    def _update_chart(self):
        """Перерисовывает график. Если окно графика закрыто, View ничего не делает."""
        if self._chart_name is None:
            return
        chart_data = self._load_chart()
        if chart_data is not None:
            self._view.update_chart(chart_data)

    def _make_card(self, phone):
        return CardData(
            phone.get_id(),
            phone.get_brand(),
            [
                f"Категория: {phone.get_category()}",
                f"Экран: {phone.get_screen()}\"",
                f"Батарея: {phone.get_battery()} мАч",
                f"Память: {phone.get_memory()}",
                f"Цвет: {phone.get_color()}",
                phone.get_unique_param(),
            ],
            phone.get_image_path(),
        )
