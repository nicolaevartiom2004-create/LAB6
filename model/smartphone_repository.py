from model.database_error import DatabaseError
from model.database_initializer import DatabaseInitializer
from model.smartphone_factory import SmartphoneFactory


class SmartphoneRepository:
    """Хранилище смартфонов в PostgreSQL: читает, добавляет и удаляет записи."""

    COLUMNS = "id, category, brand, screen, battery, memory, color, unique_value"

    def __init__(self, database):
        self._database = database

    def initialize(self):
        DatabaseInitializer(self._database).run()

    def get_all(self):
        rows = self._database.fetch_all(
            f"SELECT {self.COLUMNS} FROM smartphones ORDER BY id"
        )
        return [self._row_to_phone(row) for row in rows]

    def get_by_category(self, category):
        rows = self._database.fetch_all(
            f"SELECT {self.COLUMNS} FROM smartphones WHERE category = %s ORDER BY id",
            (category,),
        )
        return [self._row_to_phone(row) for row in rows]

    def add(self, phone):
        """Сохраняет смартфон на сервере. id выдаёт база данных."""
        row = self._database.fetch_one(
            "INSERT INTO smartphones "
            "(category, brand, screen, battery, memory, color, unique_value) "
            "VALUES (%s, %s, %s, %s, %s, %s, %s) RETURNING id",
            (
                phone.get_category(), phone.get_brand(), phone.get_screen(),
                phone.get_battery(), phone.get_memory(), phone.get_color(),
                str(phone.get_unique_value()),
            ),
        )
        phone.set_id(row[0])

    def delete(self, phone_id):
        self._database.execute("DELETE FROM smartphones WHERE id = %s", (phone_id,))

    def _row_to_phone(self, row):
        """Превращает строку таблицы в объект нужного класса смартфона."""
        phone_id, category, brand, screen, battery, memory, color, unique_value = row
        try:
            phone_type = SmartphoneFactory.get_type(category)
            unique_field = phone_type.UNIQUE_FIELD
            phone = phone_type.from_values({
                "brand": brand,
                "screen": float(screen),
                "battery": int(battery),
                "memory": memory,
                "color": color,
                unique_field.get_key(): unique_field.parse(unique_value),
            })
        except ValueError as error:
            raise DatabaseError(f"Запись id={phone_id} в таблице некорректна: {error}") from error
        phone.set_id(phone_id)
        return phone
