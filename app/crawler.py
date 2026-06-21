
import asyncio
import httpx
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from app.summarizer import summarize_content

visited = set()

async def fetch_page(client, url):
    try:
        response = await client.get(url, timeout=10)
        return response.text
    except Exception:
        return None

async def process_url(client, url):
    if url in visited:
        return None

    visited.add(url)

    html = await fetch_page(client, url)
    if not html:
        return None

    soup = BeautifulSoup(html, "html.parser")
    text = soup.get_text(separator=" ", strip=True)

    summary = summarize_content(text[:2000])

    links = []
    for tag in soup.find_all("a", href=True):
        absolute = urljoin(url, tag["href"])
        links.append(absolute)

    return {
        "url": url,
        "summary": summary,
        "links": links[:20]
    }

async def crawl_website(start_url):
    async with httpx.AsyncClient() as client:
        tasks = [process_url(client, start_url)]
        results = await asyncio.gather(*tasks)

        final_results = []
        for result in results:
            if result:
                final_results.append(result)

        return final_results
