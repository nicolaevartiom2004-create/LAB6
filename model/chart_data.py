class ChartData:
    """Готовые данные для одного графика (столбчатой диаграммы)."""

    def __init__(self, title, y_label, labels, values, colors, legend, average=None):
        self._title = title
        self._y_label = y_label
        self._labels = labels      # подписи столбцов
        self._values = values      # высоты столбцов
        self._colors = colors      # цвет каждого столбца
        self._legend = legend      # список пар (текст, цвет); может быть пустым
        self._average = average    # среднее по столбцам или None (линия не рисуется)

    def get_title(self):
        return self._title

    def get_y_label(self):
        return self._y_label

    def get_labels(self):
        return list(self._labels)

    def get_values(self):
        return list(self._values)

    def get_colors(self):
        return list(self._colors)

    def get_legend(self):
        return list(self._legend)

    def get_average(self):
        return self._average
