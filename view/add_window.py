import customtkinter

from view.form_panel import FormPanel


class AddWindow(customtkinter.CTkToplevel):
    """Окно добавления нового объекта."""

    def __init__(self, master, categories, fields, on_category_changed, on_confirm):
        super().__init__(master)
        self.title("Добавление смартфона")
        self.geometry("440x680")
        self.resizable(False, False)
        self.grid_columnconfigure(0, weight=1)

        self._on_confirm = on_confirm

        category_label = customtkinter.CTkLabel(self, text="Категория", anchor="w")
        category_label.grid(row=0, column=0, padx=20, pady=(20, 0), sticky="ew")

        # при выборе другой категории вызывается callback Presenter
        self._category_menu = customtkinter.CTkOptionMenu(
            self, values=categories, command=on_category_changed
        )
        self._category_menu.grid(row=1, column=0, padx=20, pady=(2, 0), sticky="ew")

        self._form = FormPanel(self)
        self._form.grid(row=2, column=0, sticky="ew")
        self._form.show_fields(fields)

        self._error_label = customtkinter.CTkLabel(
            self, text="", text_color="#FF5555", wraplength=380
        )
        self._error_label.grid(row=3, column=0, padx=20, pady=(15, 0), sticky="ew")

        buttons = customtkinter.CTkFrame(self, fg_color="transparent")
        buttons.grid(row=4, column=0, pady=15)
        customtkinter.CTkButton(
            buttons, text="Добавить", width=140, command=self._confirm
        ).grid(row=0, column=0, padx=10)
        customtkinter.CTkButton(
            buttons, text="Отмена", width=140,
            fg_color="gray40", hover_color="gray30", command=self.destroy
        ).grid(row=0, column=1, padx=10)

        # окно сразу выходит на передний план и блокирует главное
        self.transient(master)
        self.after(100, self._take_focus)

    def show_fields(self, fields):
        self._form.show_fields(fields)
        self.show_error("")

    def show_error(self, text):
        self._error_label.configure(text=text)

    def _confirm(self):
        self._on_confirm(self._category_menu.get(), self._form.get_values())

    def _take_focus(self):
        if self.winfo_exists():
            self.lift()
            self.focus_force()
            self.grab_set()
