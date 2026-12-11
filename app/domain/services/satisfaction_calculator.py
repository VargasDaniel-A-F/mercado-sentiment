
from app.domain.entities.sentiment import Sentiment, SentimentLabel


class SatisfactionCalculator:

    @staticmethod
    def calculate(sentiments: list[Sentiment]) -> dict[str, float]:

        total = len(sentiments)

        if total == 0:
            raise ValueError("Cannot calculate satisfaction without reviews.")

        positive = sum(
            sentiment.label == SentimentLabel.POSITIVE
            for sentiment in sentiments
        )

        neutral = sum(
            sentiment.label == SentimentLabel.NEUTRAL
            for sentiment in sentiments
        )

        negative = sum(
            sentiment.label == SentimentLabel.NEGATIVE
            for sentiment in sentiments
        )

        return {
            "positivo": (positive / total) * 100,
            "neutral": (neutral / total) * 100,
            "negativo": (negative / total) * 100
        }
