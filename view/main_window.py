import customtkinter
from tkinter import messagebox

from view.top_bar import TopBar
from view.button_panel import ButtonPanel
from view.card_list import CardList
from view.add_window import AddWindow
from view.chart_window import ChartWindow


class MainWindow(customtkinter.CTk):
    """View: главное окно. Только виджеты, никакой логики данных."""

    def __init__(self):
        super().__init__()
        self.title("MN-232 Nicolaev Artiom - LAB6 (Smartphones, PostgreSQL)")
        self.geometry("1000x700")

        self._presenter = None
        self._add_window = None
        self._chart_window = None

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=0)   # верхняя панель
        self.grid_rowconfigure(1, weight=1)   # список растягивается
        self.grid_rowconfigure(2, weight=0)   # кнопки фильтров

        self._top_bar = TopBar(self, self._on_add_click, self._on_chart_click)
        self._top_bar.grid(row=0, column=0, sticky="ew")

        self._card_list = CardList(self)
        self._card_list.grid(row=1, column=0, padx=20, pady=20, sticky="nsew")

        self._button_panel = ButtonPanel(self)
        self._button_panel.grid(row=2, column=0, sticky="ew")

    def set_presenter(self, presenter):
        self._presenter = presenter

    # --- методы, которые вызывает Presenter: главное окно ---
    def show_filters(self, options):
        self._button_panel.set_buttons(options, self._presenter.on_filter_selected)

    def show_cards(self, cards):
        self._card_list.show_cards(cards, self._presenter.on_delete_requested)

    def show_error(self, text):
        messagebox.showerror("Ошибка базы данных", text, parent=self)

    def run(self):
        self.mainloop()

    # --- методы, которые вызывает Presenter: окно добавления ---
    def show_add_window(self, categories, fields):
        if self._add_window_is_open():
            self._add_window.focus()
            return
        self._add_window = AddWindow(
            self, categories, fields,
            self._presenter.on_category_changed,
            self._presenter.on_add_confirmed,
        )

    def show_add_form(self, fields):
        if self._add_window_is_open():
            self._add_window.show_fields(fields)

    def show_add_error(self, text):
        if self._add_window_is_open():
            self._add_window.show_error(text)

    def close_add_window(self):
        if self._add_window_is_open():
            self._add_window.destroy()
        self._add_window = None

    # --- методы, которые вызывает Presenter: окно с графиком ---
    def show_chart_window(self, chart_names, chart_data, selected_name, is_sorted):
        if self._chart_window_is_open():
            self._chart_window.lift()
            self._chart_window.focus()
            return
        self._chart_window = ChartWindow(
            self, chart_names, chart_data, selected_name, is_sorted,
            self._presenter.on_chart_changed,
            self._presenter.on_chart_sort_changed,
        )

    def update_chart(self, chart_data):
        if self._chart_window_is_open():
            self._chart_window.draw(chart_data)

    # --- внутренние методы ---
    def _on_add_click(self):
        self._presenter.on_add_clicked()

    def _on_chart_click(self):
        self._presenter.on_chart_clicked()

    def _add_window_is_open(self):
        return self._add_window is not None and self._add_window.winfo_exists()

    def _chart_window_is_open(self):
        return self._chart_window is not None and self._chart_window.winfo_exists()
