from app.domain.interfaces.review_extractor import ReviewExtractor
from app.domain.interfaces.sentiment_analyzer import SentimentAnalyzer
from app.domain.services.satisfaction_calculator import SatisfactionCalculator


class AnalyzeProductUseCase:

    def __init__(
        self,
        review_extractor: ReviewExtractor,
        sentiment_analyzer: SentimentAnalyzer
    ):
        self.review_extractor = review_extractor
        self.sentiment_analyzer = sentiment_analyzer

    def execute(self, url: str) -> dict:

        product, reviews = self.review_extractor.extract(url)

        if not reviews:
            raise ValueError("No reviews were found for this product.")

        sentiments = [
            self.sentiment_analyzer.analyze(review)
            for review in reviews
        ]

        metrics = SatisfactionCalculator.calculate(sentiments)

        return {
            "product": product,
            "total_reviews": len(reviews),
            "sentiments": sentiments,
            "metrics": metrics
        }
