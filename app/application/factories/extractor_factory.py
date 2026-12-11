from urllib.parse import urlsplit

from app.domain.interfaces.review_extractor import ReviewExtractor


class ExtractorFactory:

    def __init__(self):
        self._extractors: dict[str, ReviewExtractor] = {}

    def register(
        self,
        domains: tuple[str, ...],
        extractor: ReviewExtractor
    ) -> None:

        for domain in domains:
            normalized_domain = domain.lower().strip().lstrip(".")

            if not normalized_domain:
                raise ValueError("Domain cannot be empty.")

            self._extractors[normalized_domain] = extractor

    def get_extractor(self, url: str) -> ReviewExtractor:

        parsed_url = urlsplit(url)

        if parsed_url.scheme not in ("http", "https") or not parsed_url.hostname:
            raise ValueError("Invalid product URL.")

        hostname = parsed_url.hostname.lower()

        for domain, extractor in self._extractors.items():

            if hostname == domain or hostname.endswith("." + domain):
                return extractor

        raise ValueError("Unsupported marketplace.")
