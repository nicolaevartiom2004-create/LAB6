import psycopg2

from model.database_error import DatabaseError


class Database:
    """Соединение с PostgreSQL. Все запросы идут через этот класс.

    Значения в запросы передаются отдельно (параметры %s), а не вставляются в
    строку, поэтому SQL-инъекции невозможны.
    """

    CONNECT_ERROR = (
        "Не удалось подключиться к PostgreSQL. Проверьте, что сервер запущен, "
        "а host, port, user и password в файле database.ini верны."
    )

    def __init__(self, config):
        self._config = config
        self._connection = None

    def execute(self, sql, params=None):
        """INSERT, UPDATE, DELETE, CREATE: выполняет запрос и сохраняет изменения."""
        self._run(sql, params, None)

    def fetch_all(self, sql, params=None):
        """SELECT: возвращает все строки."""
        return self._run(sql, params, "all")

    def fetch_one(self, sql, params=None):
        """SELECT или INSERT ... RETURNING: возвращает одну строку."""
        return self._run(sql, params, "one")

    def close(self):
        if self._connection is not None and not self._connection.closed:
            self._connection.close()

    def _run(self, sql, params, fetch):
        connection = self._get_connection()
        try:
            # "with connection": при успехе commit, при ошибке rollback
            with connection:
                with connection.cursor() as cursor:
                    cursor.execute(sql, params)
                    if fetch == "all":
                        return cursor.fetchall()
                    if fetch == "one":
                        return cursor.fetchone()
                    return None
        except (psycopg2.Error, UnicodeDecodeError) as error:
            raise DatabaseError(f"Ошибка базы данных. {self._first_line(error)}") from error

    def _get_connection(self):
        """Подключается при первом запросе и переподключается, если соединение закрыто."""
        if self._connection is None or self._connection.closed:
            try:
                self._connection = psycopg2.connect(
                    client_encoding="UTF8", connect_timeout=5,
                    **self._config.get_connection_params()
                )
            except (psycopg2.Error, UnicodeDecodeError) as error:
                raise DatabaseError(self.CONNECT_ERROR) from error
        return self._connection

    @staticmethod
    def _first_line(error):
        try:
            lines = str(error).strip().splitlines()
        except UnicodeError:
            return ""
        return lines[0] if lines else ""
