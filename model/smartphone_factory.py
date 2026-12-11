from model.budget_smartphone import BudgetSmartphone
from model.gaming_smartphone import GamingSmartphone
from model.flagship_smartphone import FlagshipSmartphone


class SmartphoneFactory:
    """Реестр типов смартфонов. Сами смартфоны хранятся в базе данных."""

    # Новый тип смартфона достаточно добавить в этот список
    TYPES = [BudgetSmartphone, GamingSmartphone, FlagshipSmartphone]

    @staticmethod
    def get_types():
        return list(SmartphoneFactory.TYPES)

    @staticmethod
    def get_type(category):
        for phone_type in SmartphoneFactory.TYPES:
            if phone_type.get_category() == category:
                return phone_type
        raise ValueError(f"Неизвестная категория: {category}")
