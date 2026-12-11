import customtkinter

from view.phone_card import PhoneCard


class CardList(customtkinter.CTkScrollableFrame):
    """Прокручиваемый список карточек."""

    def __init__(self, master):
        super().__init__(master)
        self._card_widgets = []

    def show_cards(self, cards, on_delete):
        """cards - список CardData, on_delete(item_id) - callback удаления."""
        self._remove_widgets()

        if not cards:
            empty_label = customtkinter.CTkLabel(
                self, text="Объекты не найдены.",
                font=("Courier", 14), text_color="lightcoral"
            )
            empty_label.pack(pady=20)
            self._card_widgets.append(empty_label)
            return

        for card in cards:
            widget = PhoneCard(self, card, on_delete)
            widget.pack(fill="x", padx=5, pady=6)
            self._card_widgets.append(widget)

    def _remove_widgets(self):
        for widget in self._card_widgets:
            widget.destroy()
        self._card_widgets = []
