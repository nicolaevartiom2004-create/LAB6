import customtkinter


class FormPanel(customtkinter.CTkFrame):
    """Динамическая форма: поля создаются по списку FormField."""

    def __init__(self, master):
        super().__init__(master, fg_color="transparent")
        self.grid_columnconfigure(0, weight=1)
        self._labels = []
        self._inputs = {}    # ключ поля -> Entry или OptionMenu

    def show_fields(self, fields):
        """Пересоздаёт форму. Значения полей с тем же ключом сохраняются."""
        old_values = self.get_values()
        self._remove_widgets()

        for row, field in enumerate(fields):
            label = customtkinter.CTkLabel(self, text=field.get_label(), anchor="w")
            label.grid(row=row * 2, column=0, padx=20, pady=(8, 0), sticky="ew")

            if field.has_options():
                widget = customtkinter.CTkOptionMenu(self, values=field.get_options())
            else:
                widget = customtkinter.CTkEntry(self, placeholder_text=field.get_hint())
            widget.grid(row=row * 2 + 1, column=0, padx=20, pady=(2, 0), sticky="ew")

            self._restore_value(widget, field, old_values.get(field.get_key()))
            self._labels.append(label)
            self._inputs[field.get_key()] = widget

    def get_values(self):
        """Возвращает словарь {ключ поля: введённая строка}."""
        return {key: widget.get() for key, widget in self._inputs.items()}

    def _restore_value(self, widget, field, old_value):
        if not old_value:
            return
        if field.has_options():
            if old_value in field.get_options():
                widget.set(old_value)
        else:
            widget.insert(0, old_value)

    def _remove_widgets(self):
        for label in self._labels:
            label.destroy()
        for widget in self._inputs.values():
            widget.destroy()
        self._labels = []
        self._inputs = {}
