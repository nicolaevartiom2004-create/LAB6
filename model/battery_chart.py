from model.base_chart import BaseChart


class BatteryChart(BaseChart):
    NAME = "Емкость батареи по моделям"

    def build(self, phones, descending):
        bars = [(p.get_brand(), p.get_battery(), p.get_chart_color()) for p in phones]
        return self._make_data(
            "Емкость батареи по моделям", "мАч", bars, self._make_legend(), descending,
            show_average=True,
        )
