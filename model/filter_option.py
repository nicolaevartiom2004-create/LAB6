class FilterOption:
    """Описание одной кнопки фильтра: текст, категория и цвета.

    category = None означает «показать все объекты» (кнопка сброса).
    """

    def __init__(self, text, category, fg_color=None, hover_color=None):
        self._text = text
        self._category = category
        self._fg_color = fg_color
        self._hover_color = hover_color

    def get_text(self):
        return self._text

    def get_category(self):
        return self._category

    def get_fg_color(self):
        return self._fg_color

    def get_hover_color(self):
        return self._hover_color
