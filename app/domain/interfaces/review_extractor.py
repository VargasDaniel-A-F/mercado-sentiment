from abc import ABC, abstractmethod

from app.domain.entities.product import Product
from app.domain.entities.review import Review


class ReviewExtractor(ABC):

    @abstractmethod
    def extract(self, url: str) -> tuple[Product, list[Review]]:
        pass
