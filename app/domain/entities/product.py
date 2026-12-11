from dataclasses import dataclass
from decimal import Decimal
from enum import Enum


class Marketplace(Enum):
    MERCADOLIBRE = "mercadolibre"
    AMAZON = "amazon"
    EBAY = "ebay"


@dataclass
class Product:
    url: str
    title: str
    marketplace: Marketplace
    price: Decimal | None = None
