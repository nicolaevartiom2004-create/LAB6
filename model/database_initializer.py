import os


class DatabaseInitializer:
    """При первом запуске создаёт таблицу и заполняет её данными из SQL-файлов.

    Если таблица уже есть, ничего не делает (удалённые записи не вернутся).
    """

    SQL_DIR = os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "database"
    )

    def __init__(self, database):
        self._database = database

    def run(self):
        row = self._database.fetch_one("SELECT to_regclass('public.smartphones')")
        if row[0] is not None:
            return   # таблица уже существует

        # схема и данные - одним запросом, чтобы создание было «всё или ничего»
        script = self._read("schema.sql") + "\n" + self._read("seed.sql")
        self._database.execute(script)

    def _read(self, file_name):
        with open(os.path.join(self.SQL_DIR, file_name), encoding="utf-8") as sql_file:
            return sql_file.read()
