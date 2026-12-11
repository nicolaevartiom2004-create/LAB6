import math


class FormField:
    """Описание одного поля формы добавления: ключ, подпись, тип значения.

    Если задан список options - во View будет выпадающий список (OptionMenu),
    иначе - обычное поле ввода (Entry).
    """

    _TYPE_NAMES = {int: "целым числом", float: "числом"}

    def __init__(self, key, label, value_type=str, options=None, hint=""):
        self._key = key
        self._label = label
        self._value_type = value_type
        self._options = options
        self._hint = hint

    def get_key(self):
        return self._key

    def get_label(self):
        return self._label

    def get_options(self):
        return list(self._options) if self._options else []

    def has_options(self):
        return bool(self._options)

    def get_hint(self):
        return self._hint

    def parse(self, raw):
        """Проверяет введённую строку и приводит её к нужному типу.

        При ошибке бросает ValueError с понятным текстом.
        """
        text = raw.strip()
        if not text:
            raise ValueError(f"Поле «{self._label}» не заполнено.")
        if self._value_type is str:
            return text

        type_name = self._TYPE_NAMES.get(self._value_type, "числом")
        try:
            value = self._value_type(text.replace(",", "."))
        except ValueError:
            raise ValueError(f"Поле «{self._label}» должно быть {type_name}.")
        if not math.isfinite(value) or value <= 0:
            raise ValueError(f"Поле «{self._label}» должно быть больше нуля.")
        return value
