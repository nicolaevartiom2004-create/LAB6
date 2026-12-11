import customtkinter

from view.image_loader import ImageLoader


class PhoneCard(customtkinter.CTkFrame):
    """Карточка одного объекта: иконка, название, описание и кнопка удаления."""

    def __init__(self, master, card, on_delete):
        super().__init__(master, corner_radius=10)
        self.grid_columnconfigure(1, weight=1)

        picture = customtkinter.CTkLabel(
            self, text="", width=90, image=ImageLoader.load(card.get_image_path())
        )
        picture.grid(row=0, column=0, rowspan=2, padx=(15, 5), pady=10)

        title = customtkinter.CTkLabel(
            self, text=card.get_title(), font=("Arial", 16, "bold"), anchor="w"
        )
        title.grid(row=0, column=1, padx=10, pady=(10, 0), sticky="ew")

        description = customtkinter.CTkLabel(
            self, text="\n".join(card.get_lines()), font=("Courier", 13),
            text_color="lightcoral", justify="left", anchor="w"
        )
        description.grid(row=1, column=1, padx=10, pady=(5, 10), sticky="ew")

        delete_button = customtkinter.CTkButton(
            self, text="Удалить", width=90, height=40,
            font=("Arial", 13, "bold"),
            fg_color="#B22222", hover_color="#7F1515",
            command=lambda: on_delete(card.get_item_id()),
        )
        delete_button.grid(row=0, column=2, rowspan=2, padx=15, pady=10)
