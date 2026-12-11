import customtkinter


class ButtonPanel(customtkinter.CTkFrame):
    """Панель кнопок. Кнопки создаются динамически по списку FilterOption."""

    def __init__(self, master):
        super().__init__(master, fg_color="transparent")
        self._option_buttons = []

    def set_buttons(self, options, on_click):
        """options - список описаний кнопок, on_click(category) - callback."""
        self._remove_buttons()

        for column, option in enumerate(options):
            self.grid_columnconfigure(column, weight=1)

            button_kwargs = {
                "text": option.get_text(),
                "command": lambda cat=option.get_category(): on_click(cat),
                "font": ("Arial", 13, "bold"),
                "width": 200,
                "height": 45,
            }
            if option.get_fg_color() and option.get_hover_color():
                button_kwargs["fg_color"] = option.get_fg_color()
                button_kwargs["hover_color"] = option.get_hover_color()

            button = customtkinter.CTkButton(self, **button_kwargs)
            button.grid(row=0, column=column, padx=10, pady=20, sticky="ew")
            self._option_buttons.append(button)

    def _remove_buttons(self):
        for column, button in enumerate(self._option_buttons):
            button.destroy()
            self.grid_columnconfigure(column, weight=0)
        self._option_buttons = []
