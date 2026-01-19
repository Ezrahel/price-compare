import httpx
from bs4 import BeautifulSoup
from models import Product
from typing import List
import urllib.parse
from fake_useragent import UserAgent

class JijiScraper:
    BASE_URL = "https://jiji.ng"
    
    async def search(self, query: str) -> List[Product]:
        """
        Jiji uses dynamic loading/API often, so simple BS4 might miss data.
        Better to check if they have an internal API we can hit or strict HTML parsing.
        """
        encoded_query = urllib.parse.quote(query)
        search_url = f"{self.BASE_URL}/search?query={encoded_query}"
        
        ua = UserAgent()
        headers = {
            "User-Agent": ua.random
        }
        
        try:
            async with httpx.AsyncClient(timeout=15.0) as client:
                response = await client.get(search_url, headers=headers, follow_redirects=True)
                
            if response.status_code != 200:
                print(f"Jiji returned status {response.status_code}")
                return []
                
            soup = BeautifulSoup(response.text, "lxml")
            products = []
            
            # Selectors based on general Jiji structure (may change)
            items = soup.select("div.b-list-advert__gallery__item")
            
            for item in items[:5]:
                try:
                    name_tag = item.select_one("div.b-list-advert-base__data__title")
                    price_tag = item.select_one("div.qa-advert-price")
                    img_tag = item.select_one("img")
                    link_tag = item.select_one("a.b-list-advert-base__link")
                    
                    if not (name_tag and link_tag):
                        continue
                        
                    name = name_tag.text.strip()
                    
                    price = 0.0
                    if price_tag:
                         price_str = price_tag.text.strip().replace("₦", "").replace(",", "").strip()
                         try:
                             price = float(price_str)
                         except:
                             price = 0.0
                    
                    link = link_tag.get("href")
                    if not link.startswith("http"):
                        link = f"{self.BASE_URL}{link}"
                        
                    image_url = img_tag.get("src") if img_tag else None
                    
                    products.append(Product(
                        name=name,
                        price=price,
                        currency="NGN",
                        store_name="Jiji",
                        product_url=link,
                        image_url=image_url,
                        specifications={},
                        rating=None
                    ))
                except Exception as e:
                    print(f"Error parsing Jiji item: {e}")
                    continue
            
            return products
            
        except Exception as e:
            print(f"Jiji scraper error: {e}")
            return []
