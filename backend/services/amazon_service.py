import httpx
from models import Product
from typing import List
import random
import asyncio

class AmazonService:
    BASE_URL = "https://www.amazon.com/s"
    
    async def search(self, query: str) -> List[Product]:
        """
        Amazon scraper/service. 
        Note: Amazon heavily blocks scrapers. 
        This is a mock implementation for demonstration purposes.
        In a production environment, use Product Advertising API 5.0.
        """
        # Mock delay to simulate network request
        await asyncio.sleep(1)
        
        # Mock results
        mock_products = []
        for i in range(1, 4):
            price = random.uniform(50000, 300000)
            mock_products.append(Product(
                name=f"Amazon Product {query} - {i}",
                price=round(price, 2),
                currency="NGN",
                store_name="Amazon",
                product_url=f"https://www.amazon.com/s?k={query}",
                image_url=f"https://via.placeholder.com/200x200?text=Amazon+{i}",
                specifications={"Brand": "Generic", "Condition": "New"},
                rating=random.uniform(3.5, 5.0),
                review_count=random.randint(10, 5000)
            ))
            
        return mock_products
