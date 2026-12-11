import customtkinter


class TopBar(customtkinter.CTkFrame):
    """Верхняя панель с кнопками «Добавить» и «График»."""

    def __init__(self, master, on_add, on_chart):
        super().__init__(master, fg_color="transparent")
        self.grid_columnconfigure(0, weight=3)
        self.grid_columnconfigure(1, weight=1)

        add_button = customtkinter.CTkButton(
            self, text="+ Добавить смартфон", height=45,
            font=("Arial", 14, "bold"),
            fg_color="#2E8B57", hover_color="#256D46",
            command=on_add,
        )
        add_button.grid(row=0, column=0, padx=(20, 10), pady=(20, 0), sticky="ew")

        chart_button = customtkinter.CTkButton(
            self, text="График", height=45,
            font=("Arial", 14, "bold"),
            fg_color="#4B6BCF", hover_color="#3A55A8",
            command=on_chart,
        )
        chart_button.grid(row=0, column=1, padx=(10, 20), pady=(20, 0), sticky="ew")
