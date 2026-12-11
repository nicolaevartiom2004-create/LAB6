class CardData:
    """Данные одной карточки: то, что Presenter передаёт во View."""

    def __init__(self, item_id, title, lines, image_path=None):
        self._item_id = item_id
        self._image_path = image_path
        self._title = title
        self._lines = lines

    def get_item_id(self):
        return self._item_id

    def get_title(self):
        return self._title

    def get_lines(self):
        return list(self._lines)

    def get_image_path(self):
        return self._image_path
