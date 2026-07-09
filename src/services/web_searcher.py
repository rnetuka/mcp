from ddgs import DDGS


def search_urls(query: str, max_results=3) -> list[str]:
    results = DDGS().text(query, max_results=max_results)
    return [page['href'] for page in results if page['href'] is not None]
