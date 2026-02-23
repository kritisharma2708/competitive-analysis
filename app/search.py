import asyncio
from functools import partial
from typing import Dict, List, Set, Tuple

from ddgs import DDGS

from app.config import settings


INITIAL_QUERIES = [
    "{product} competitors alternatives",
    "{product} vs comparison pricing",
    "{product} market share reviews pros cons",
]

DEEP_QUERIES = [
    "{product} competitor funding raised 2024 2025",
    "{product} competitor growth revenue users",
    "{product} competitor new features launches 2025",
    "{product} alternatives what's better features",
    "{product} alternatives customer complaints problems",
    "{product} competitor reviews what users love hate",
    "{product} competitor partnerships acquisitions 2025",
    "{product} market gaps unmet needs missing features",
    "{product} industry trends predictions 2025",
]


def _run_search(query: str, max_results: int) -> List[Dict]:
    ddgs = DDGS()
    return list(ddgs.text(query, max_results=max_results))


def _format_results(results: List[Dict]) -> str:
    text_parts: List[str] = []
    for item in results:
        title = item.get("title", "")
        body = item.get("body", "")
        href = item.get("href", "")
        text_parts.append(f"Title: {title}\nURL: {href}\nSnippet: {body}\n")
    return "\n---\n".join(text_parts) if text_parts else ""


async def _run_queries(
    product_name: str,
    templates: List[str],
    seen_urls: Set[str],
) -> Tuple[str, Set[str]]:
    loop = asyncio.get_event_loop()
    all_results: List[Dict] = []

    tasks = [
        loop.run_in_executor(
            None,
            partial(
                _run_search,
                template.format(product=product_name),
                settings.max_search_results,
            ),
        )
        for template in templates
    ]

    results = await asyncio.gather(*tasks, return_exceptions=True)

    for result in results:
        if isinstance(result, Exception):
            continue
        for item in result:
            url = item.get("href", "")
            if url not in seen_urls:
                seen_urls.add(url)
                all_results.append(item)

    return _format_results(all_results), seen_urls


async def search_product_initial(product_name: str) -> Tuple[str, Set[str]]:
    seen_urls: Set[str] = set()
    text, seen_urls = await _run_queries(product_name, INITIAL_QUERIES, seen_urls)
    return text, seen_urls


async def search_product_deep(
    product_name: str, seen_urls: Set[str]
) -> str:
    text, _ = await _run_queries(product_name, DEEP_QUERIES, seen_urls)
    return text
