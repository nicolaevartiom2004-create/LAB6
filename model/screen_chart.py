from model.base_chart import BaseChart


class ScreenChart(BaseChart):
    NAME = "Диагональ экрана по моделям"

    def build(self, phones, descending):
        bars = [(p.get_brand(), p.get_screen(), p.get_chart_color()) for p in phones]
        return self._make_data(
            "Диагональ экрана по моделям", "дюймы", bars, self._make_legend(), descending,
            show_average=True,
        )
