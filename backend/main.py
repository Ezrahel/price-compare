from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from typing import List
from models import SearchResponse, Product
import asyncio

app = FastAPI(title="Price Compare API", description="Backend for aggregating product prices.")

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # Next.js frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/search", response_model=SearchResponse)
async def search(query: str = Query(..., min_length=1)):
    from services.amazon_service import AmazonService
    from services.jumia_scraper import JumiaScraper
    from services.jiji_scraper import JijiScraper
    from services.slot_scraper import SlotScraper

    amazon_service = AmazonService()
    jumia_scraper = JumiaScraper()
    jiji_scraper = JijiScraper()
    slot_scraper = SlotScraper()

    # Define sources with their names
    sources = [
        ("Amazon", amazon_service.search(query)),
        ("Jumia", jumia_scraper.search(query)),
        ("Jiji", jiji_scraper.search(query)),
        ("Slot", slot_scraper.search(query))
    ]

    # Run searches in parallel
    results_list = await asyncio.gather(
        *[src[1] for src in sources],
        return_exceptions=True
    )

    all_products = []
    failed_sources = []

    for i, res in enumerate(results_list):
        source_name = sources[i][0]
        if isinstance(res, list):
            all_products.extend(res)
        else:
            print(f"Error in search for {source_name}: {res}")
            failed_sources.append(source_name)

    # Sort by price (lowest first)
    all_products.sort(key=lambda x: x.price)

    return SearchResponse(
        query=query,
        total_results=len(all_products),
        results=all_products,
        failed_sources=failed_sources
    )
