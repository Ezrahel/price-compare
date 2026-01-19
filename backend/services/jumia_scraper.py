import httpx
from bs4 import BeautifulSoup
from models import Product
from typing import List
import urllib.parse
from fake_useragent import UserAgent

class JumiaScraper:
    BASE_URL = "https://www.jumia.com.ng"
    
    async def search(self, query: str) -> List[Product]:
        encoded_query = urllib.parse.quote(query)
        search_url = f"{self.BASE_URL}/catalog/?q={encoded_query}"
        
        ua = UserAgent()
        headers = {
            "User-Agent": ua.random
        }
        
        try:
            async with httpx.AsyncClient(timeout=15.0) as client:
                response = await client.get(search_url, headers=headers)
                
            if response.status_code != 200:
                print(f"Jumia returned status {response.status_code}")
                return []
                
            soup = BeautifulSoup(response.text, "lxml")
            products = []
            
            # This selector needs to be verified against live site structure
            # Jumia usually uses 'article.prd' or similar
            items = soup.select("article.prd")
            
            for item in items[:5]: # Limit to 5 for speed
                try:
                    name_tag = item.select_one("h3.name")
                    price_tag = item.select_one("div.prc")
                    img_tag = item.select_one("img.img")
                    link_tag = item.select_one("a.core")
                    
                    if not (name_tag and price_tag and link_tag):
                        continue
                        
                    name = name_tag.text.strip()
                    price_str = price_tag.text.strip().replace("₦", "").replace(",", "").strip()
                    # Handle price ranges or weird formatting
                    if "-" in price_str:
                        price_str = price_str.split("-")[0].strip()
                        
                    price = float(price_str)
                    
                    link = link_tag.get("href")
                    if not link.startswith("http"):
                        link = f"{self.BASE_URL}{link}"
                        
                    image_url = img_tag.get("data-src") or img_tag.get("src") if img_tag else None
                    
                    products.append(Product(
                        name=name,
                        price=price,
                        currency="NGN",
                        store_name="Jumia",
                        product_url=link,
                        image_url=image_url,
                        specifications={},
                        rating=None # Jumia ratings are handled intricately
                    ))
                except Exception as e:
                    print(f"Error parsing Jumia item: {e}")
                    continue
                    
            return products
            
        except Exception as e:
            print(f"Jumia scraper error: {e}")
            return []
