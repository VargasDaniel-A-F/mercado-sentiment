from dataclasses import dataclass
from enum import Enum

from app.domain.entities.review import Review


class SentimentLabel(Enum):
    POSITIVE = "positivo"
    NEUTRAL = "neutral"
    NEGATIVE = "negativo"


@dataclass
class Sentiment:
    label: SentimentLabel
    score: float
    review: Review
