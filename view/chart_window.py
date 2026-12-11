import customtkinter
from tkinter import filedialog

from view.chart_frame import ChartFrame


class ChartWindow(customtkinter.CTkToplevel):
    """Окно с графиком: кадр с графиком + выбор графика, сортировка, сохранение."""

    def __init__(self, master, chart_names, chart_data, selected_name, is_sorted,
                 on_chart_changed, on_sort_changed):
        super().__init__(master)
        self.title("Графики")
        self.geometry("1000x640")
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)    # график растягивается
        self.grid_rowconfigure(1, weight=0)

        self._on_sort_changed = on_sort_changed

        self._chart_frame = ChartFrame(self)
        self._chart_frame.grid(row=0, column=0, padx=20, pady=(20, 10), sticky="nsew")

        controls = customtkinter.CTkFrame(self)
        controls.grid(row=1, column=0, padx=20, pady=(0, 20), sticky="ew")
        controls.grid_columnconfigure(0, weight=1)

        # выбор графика: при выборе вызывается callback Presenter
        self._chart_menu = customtkinter.CTkOptionMenu(
            controls, values=chart_names, command=on_chart_changed, width=300
        )
        self._chart_menu.set(selected_name)
        self._chart_menu.grid(row=0, column=0, padx=15, pady=15, sticky="w")

        self._sort_check = customtkinter.CTkCheckBox(
            controls, text="Сортировать по убыванию", command=self._on_sort_toggle
        )
        if is_sorted:
            self._sort_check.select()
        self._sort_check.grid(row=0, column=1, padx=15, pady=15)

        save_button = customtkinter.CTkButton(
            controls, text="Сохранить PNG", width=130, command=self._on_save_click
        )
        save_button.grid(row=0, column=2, padx=15, pady=15)

        close_button = customtkinter.CTkButton(
            controls, text="Закрыть", width=100,
            fg_color="gray40", hover_color="gray30", command=self.destroy
        )
        close_button.grid(row=0, column=3, padx=15, pady=15)

        self.draw(chart_data)
        self.after(100, self._bring_to_front)

    def draw(self, chart_data):
        self._chart_frame.draw(chart_data)

    def _on_sort_toggle(self):
        self._on_sort_changed(bool(self._sort_check.get()))

    def _on_save_click(self):
        # сохранение - чисто графическая операция, данных она не меняет
        path = filedialog.asksaveasfilename(
            parent=self, title="Сохранить график", defaultextension=".png",
            filetypes=[("PNG", "*.png")], initialfile="chart.png",
        )
        if path:
            self._chart_frame.save(path)

    def _bring_to_front(self):
        if self.winfo_exists():
            self.lift()
            self.focus_force()
