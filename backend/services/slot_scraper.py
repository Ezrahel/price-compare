import httpx
from bs4 import BeautifulSoup
from models import Product
from typing import List
import urllib.parse
from fake_useragent import UserAgent

class SlotScraper:
    BASE_URL = "https://slot.ng"
    
    async def search(self, query: str) -> List[Product]:
        encoded_query = urllib.parse.quote(query)
        search_url = f"{self.BASE_URL}/catalogsearch/result/?q={encoded_query}"
        
        ua = UserAgent()
        headers = {
            "User-Agent": ua.random
        }
        
        try:
            async with httpx.AsyncClient(timeout=15.0) as client:
                response = await client.get(search_url, headers=headers, follow_redirects=True)
                
            if response.status_code != 200:
                return []
                
            soup = BeautifulSoup(response.text, "lxml")
            products = []
            
            # Slot selector
            items = soup.select("li.product-item")
            
            for item in items[:5]:
                try:
                    name_tag = item.select_one("a.product-item-link")
                    price_tag = item.select_one("span.price")
                    img_tag = item.select_one("img.product-image-photo")
                    
                    if not (name_tag and price_tag):
                        continue
                        
                    name = name_tag.text.strip()
                    price_str = price_tag.text.strip().replace("₦", "").replace(",", "").strip()
                    price = float(price_str)
                    
                    link = name_tag.get("href")
                    
                    image_url = img_tag.get("src") if img_tag else None
                    
                    products.append(Product(
                        name=name,
                        price=price,
                        currency="NGN",
                        store_name="Slot",
                        product_url=link,
                        image_url=image_url,
                        specifications={},
                    ))
                except Exception as e:
                    # print(f"Error parsing Slot item: {e}")
                    continue
                    
            return products
            
        except Exception as e:
            print(f"Slot scraper error: {e}")
            return []
