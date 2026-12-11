from dataclasses import dataclass
from datetime import datetime


@dataclass
class Review:
    text: str
    rating: float | None = None
    date: datetime | None = None
    user: str | None = None