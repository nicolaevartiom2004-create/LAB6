from model.database_config import DatabaseConfig
from model.database import Database
from model.smartphone_repository import SmartphoneRepository
from model.smartphone_model import SmartphoneModel
from view.main_window import MainWindow
from presenter.smartphone_presenter import SmartphonePresenter


class Application:
    """Точка входа: собирает базу данных, Model, View и Presenter вместе."""

    def run(self):
        database = Database(DatabaseConfig())
        model = SmartphoneModel(SmartphoneRepository(database))
        view = MainWindow()
        presenter = SmartphonePresenter(model, view)
        try:
            presenter.start()
        finally:
            database.close()   # закрываем соединение при выходе из программы


if __name__ == "__main__":
    Application().run()
