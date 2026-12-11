from abc import ABC, abstractmethod

from model.chart_data import ChartData
from model.smartphone_factory import SmartphoneFactory


class BaseChart(ABC):
    """Базовый класс графика. Каждый дочерний класс строит свой график."""

    NAME = None   # название графика в выпадающем списке

    def get_name(self):
        return self.NAME

    @abstractmethod
    def build(self, phones, descending):
        """Строит ChartData по списку смартфонов.

        descending = True - столбцы сортируются по убыванию значения.
        """
        pass

    def _make_data(self, title, y_label, bars, legend, descending, show_average=False):
        """bars - список троек (подпись, значение, цвет).

        show_average = True - дополнительно считается среднее значение столбцов.
        """
        average = None
        if show_average and bars:
            average = round(sum(bar[1] for bar in bars) / len(bars), 2)
        if descending:
            bars = sorted(bars, key=lambda bar: bar[1], reverse=True)
        return ChartData(
            title, y_label,
            [bar[0] for bar in bars],
            [bar[1] for bar in bars],
            [bar[2] for bar in bars],
            legend,
            average,
        )

    def _make_legend(self):
        """Легенда: категория -> цвет, по реестру типов."""
        return [
            (t.get_category(), t.get_chart_color())
            for t in SmartphoneFactory.get_types()
        ]
