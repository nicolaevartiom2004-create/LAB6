import customtkinter
from matplotlib.figure import Figure
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
from matplotlib.ticker import MaxNLocator
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


class ChartFrame(customtkinter.CTkFrame):
    """Кадр с графиком Matplotlib. Умеет только рисовать полученные данные."""

    # цвета графика под тёмную и светлую тему приложения
    PALETTES = {
        "Dark": {"background": "#2B2B2B", "text": "#DCE4EE", "grid": "#474747"},
        "Light": {"background": "#FFFFFF", "text": "#1A1A1A", "grid": "#D5D5D5"},
    }

    def __init__(self, master):
        palette = self.PALETTES.get(
            customtkinter.get_appearance_mode(), self.PALETTES["Dark"]
        )
        super().__init__(master, fg_color=palette["background"])
        self._palette = palette

        self._figure = Figure(figsize=(8, 4.5), dpi=100, facecolor=palette["background"])
        self._axes = self._figure.add_subplot(111)

        # встраиваем холст Matplotlib в Tkinter
        self._canvas = FigureCanvasTkAgg(self._figure, master=self)
        self._canvas.get_tk_widget().pack(fill="both", expand=True, padx=10, pady=10)

    def draw(self, chart_data):
        """chart_data - объект ChartData, который пришёл через Presenter."""
        palette = self._palette
        axes = self._axes
        axes.clear()
        axes.set_facecolor(palette["background"])

        labels = chart_data.get_labels()
        positions = list(range(len(labels)))   # позиции, а не строки: бренды могут повторяться

        if positions:
            bars = axes.bar(positions, chart_data.get_values(),
                            color=chart_data.get_colors(), width=0.65)
            value_labels = axes.bar_label(bars, padding=3, color=palette["text"])   # значение над столбцом
            for value_label in value_labels:      # фон подписи, чтобы линия среднего её не пересекала
                value_label.set_bbox(dict(facecolor=palette["background"], edgecolor="none", pad=1.5))
            axes.set_xticks(positions)
            axes.set_xticklabels(labels, rotation=30, ha="right")
            axes.margins(y=0.15)               # место над столбцами под подписи
        else:
            axes.set_xticks([])
            axes.text(0.5, 0.5, "Нет данных", transform=axes.transAxes, ha="center",
                      va="center", fontsize=14, color=palette["text"])

        average = chart_data.get_average()
        if average is not None:
            axes.axhline(average, color=palette["text"], linestyle="--", linewidth=1)

        axes.yaxis.set_major_locator(MaxNLocator(integer=True, steps=[1, 2, 5, 10]))   # целые «круглые» деления
        axes.set_title(chart_data.get_title(), color=palette["text"], fontsize=13, pad=12)
        axes.set_ylabel(chart_data.get_y_label(), color=palette["text"])

        self._style_axes()
        self._draw_legend(chart_data)
        self._figure.tight_layout()
        self._canvas.draw()

    def save(self, path):
        """Сохраняет график в файл (PNG)."""
        self._figure.savefig(path, dpi=150, bbox_inches="tight")

    def _style_axes(self):
        palette = self._palette
        axes = self._axes
        axes.tick_params(colors=palette["text"])
        axes.set_axisbelow(True)                       # сетка под столбцами
        axes.grid(axis="y", color=palette["grid"], linewidth=0.8)
        for side in ("top", "right"):
            axes.spines[side].set_visible(False)
        for side in ("left", "bottom"):
            axes.spines[side].set_color(palette["grid"])

    def _draw_legend(self, chart_data):
        palette = self._palette
        handles = [Patch(facecolor=color, label=text) for text, color in chart_data.get_legend()]

        average = chart_data.get_average()
        if average is not None:
            handles.append(Line2D([], [], color=palette["text"], linestyle="--",
                                  linewidth=1, label=f"Среднее: {average:g}"))
        if not handles:
            return

        # легенда справа от графика, чтобы не закрывать столбцы
        legend = self._axes.legend(handles=handles, loc="upper left",
                                   bbox_to_anchor=(1.01, 1.0), frameon=False)
        for text in legend.get_texts():
            text.set_color(palette["text"])
