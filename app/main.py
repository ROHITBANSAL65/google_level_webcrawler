
from fastapi import FastAPI
from pydantic import BaseModel
from app.crawler import crawl_website

app = FastAPI(title="Distributed Async Web Crawler")

class CrawlRequest(BaseModel):
    url: str

@app.post("/crawl")
async def start_crawl(request: CrawlRequest):
    result = await crawl_website(request.url)
    return {
        "status": "success",
        "pages_processed": len(result),
        "data": result
    }
