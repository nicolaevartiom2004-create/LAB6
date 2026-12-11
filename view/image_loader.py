import os

import customtkinter
from PIL import Image


class ImageLoader:
    """Загружает картинки для интерфейса. Каждая картинка читается один раз."""

    # папка проекта (на уровень выше папки view)
    ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    _cache = {}

    @classmethod
    def load(cls, relative_path, size=(90, 90)):
        """Возвращает CTkImage или None, если файла нет (программа не падает)."""
        if not relative_path:
            return None

        key = (relative_path, size)
        if key not in cls._cache:
            full_path = os.path.join(cls.ROOT, relative_path)
            if os.path.exists(full_path):
                picture = Image.open(full_path)
                cls._cache[key] = customtkinter.CTkImage(
                    light_image=picture, dark_image=picture, size=size
                )
            else:
                cls._cache[key] = None
        return cls._cache[key]
