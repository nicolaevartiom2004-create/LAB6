from model.base_chart import BaseChart
from model.smartphone_factory import SmartphoneFactory


class CategoryCountChart(BaseChart):
    NAME = "Количество смартфонов по категориям"

    def build(self, phones, descending):
        bars = []
        for phone_type in SmartphoneFactory.get_types():
            count = len([p for p in phones if p.get_category() == phone_type.get_category()])
            bars.append((phone_type.get_category(), count, phone_type.get_chart_color()))
        # подписи столбцов и так совпадают с категориями, легенда не нужна
        return self._make_data(
            "Количество смартфонов по категориям", "шт.", bars, [], descending
        )
