from pydantic import BaseModel, HttpUrl
from typing import Optional, Dict, List

class Product(BaseModel):
    name: str
    price: float
    currency: str = "NGN"
    store_name: str
    product_url: str
    image_url: Optional[str] = None
    specifications: Dict[str, str] = {}
    rating: Optional[float] = None
    review_count: Optional[int] = 0

class SearchResponse(BaseModel):
    query: str
    total_results: int
    results: List[Product]
    failed_sources: List[str] = []
    failed_sources: List[str] = []
