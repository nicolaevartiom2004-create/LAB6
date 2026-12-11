import configparser
import os
import sys


class DatabaseConfig:
    """Параметры подключения к PostgreSQL. Читаются из файла database.ini."""

    FILE_NAME = "database.ini"
    SECTION = "postgresql"
    DEFAULTS = {
        "host": "localhost",
        "port": "5432",
        "dbname": "postgres",
        "user": "postgres",
        "password": "",
    }

    def __init__(self, file_path=None):
        if file_path is None:
            if getattr(sys, "frozen", False):
                root = os.path.dirname(sys.executable)
            else:
                root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            file_path = os.path.join(root, self.FILE_NAME)

        parser = configparser.ConfigParser(interpolation=None)  # '%' в пароле не ломает чтение
        parser.read(file_path, encoding="utf-8")

        self._params = dict(self.DEFAULTS)
        if parser.has_section(self.SECTION):
            self._params.update(parser[self.SECTION])

    def get_connection_params(self):
        return dict(self._params)
