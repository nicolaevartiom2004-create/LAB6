from model.base_chart import BaseChart
from model.smartphone_factory import SmartphoneFactory


class AverageBatteryChart(BaseChart):
    NAME = "Средняя емкость батареи по категориям"

    def build(self, phones, descending):
        bars = []
        for phone_type in SmartphoneFactory.get_types():
            batteries = [
                p.get_battery() for p in phones
                if p.get_category() == phone_type.get_category()
            ]
            average = round(sum(batteries) / len(batteries), 1) if batteries else 0
            bars.append((phone_type.get_category(), average, phone_type.get_chart_color()))
        return self._make_data(
            "Средняя емкость батареи по категориям", "мАч", bars, [], descending
        )
