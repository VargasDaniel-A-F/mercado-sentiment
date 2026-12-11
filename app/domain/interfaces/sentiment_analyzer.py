from abc import ABC, abstractmethod

from app.domain.entities.review import Review
from app.domain.entities.sentiment import Sentiment


class SentimentAnalyzer(ABC):

    @abstractmethod
    def analyze(self, review: Review) -> Sentiment:
        pass
