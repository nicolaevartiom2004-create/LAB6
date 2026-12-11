-- Таблица смартфонов. Уникальный параметр категории хранится в unique_value как текст
CREATE TABLE smartphones (
    id           SERIAL PRIMARY KEY,
    category     TEXT NOT NULL,
    brand        TEXT NOT NULL,
    screen       DOUBLE PRECISION NOT NULL,
    battery      INTEGER NOT NULL,
    memory       TEXT NOT NULL,
    color        TEXT NOT NULL,
    unique_value TEXT NOT NULL
);
