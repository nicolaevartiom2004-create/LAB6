from abc import ABC, abstractmethod


class PhoneInterface(ABC):
    """Интерфейс смартфона: установка и получение параметров (лаба 1)."""

    @abstractmethod
    def set_parameters(self, screen, battery, memory):
        pass

    @abstractmethod
    def get_parameters(self):
        pass
