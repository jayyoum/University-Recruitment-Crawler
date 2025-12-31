"""
Seoul City University (서울시립대학교) crawler
"""
import logging
from pathlib import Path
from typing import Dict, List, Any
from bs4 import BeautifulSoup
from selenium.webdriver.common.by import By

from src.base_crawler import BaseCrawler
from src.selenium_utils import safe_get

logger = logging.getLogger(__name__)


class SeoulCityCrawler(BaseCrawler):
    """Crawler for Seoul City University recruitment postings."""
    
    def __init__(self, output_dir: Path, **kwargs):
        super().__init__(
            university_name="서울시립대학교",
            base_url="https://www.uos.ac.kr/korNotice/list.do?list_id=FA34&menuid=2000005009004000000&epTicket=LOG",
            output_dir=output_dir,
            **kwargs
        )
        self.selectors = {
            "link": "#contents > ul > li > div > div > div.ti > a",
            "date": "#contents > ul > li > div > div > div.da > span:nth-child(2)",
            "title": "#contents > ul > li > div > div > div.ti > a"
        }
    
    def crawl(self) -> List[Dict[str, Any]]:
        """Crawl Seoul City University recruitment page."""
        if not self.driver:
            raise RuntimeError("WebDriver not initialized. Call setup() first.")
        
        # Navigate to page
        if not safe_get(self.driver, self.base_url, timeout=self.timeout):
            logger.error(f"Failed to load page: {self.base_url}")
            return []
        
        # Get page source and parse
        page_source = self.driver.page_source
        soup = BeautifulSoup(page_source, 'html.parser')
        
        # Extract elements
        link_elements = soup.select(self.selectors["link"])
        date_elements = soup.select(self.selectors["date"])
        title_elements = soup.select(self.selectors["title"])
        
        contents = []
        
        for i in range(len(link_elements)):
            link = "UNKNOWN"
            title = "UNKNOWN"
            status = "UNKNOWN"
            range_info = "UNKNOWN"
            from_date = "UNKNOWN"
            to_date = "UNKNOWN"
            write_date = "UNKNOWN"
            
            # Extract link
            a_href = link_elements[i].get('href', None)
            if a_href:
                if a_href.startswith('javascript:'):
                    # Handle JavaScript links
                    link = self.base_url + a_href
                elif a_href.startswith('http'):
                    link = a_href
                else:
                    link = self.base_url + a_href
            
            # Extract title
            if i < len(title_elements):
                title = title_elements[i].text.strip()
            
            # Extract date
            if i < len(date_elements):
                write_date = date_elements[i].get_text(strip=True)
            
            contents.append({
                "university": "서울시립대학교",
                "where": "서울",
                "subject": title,
                "link": link,
                "status": status,
                "range": range_info,
                "from": from_date,
                "to": to_date,
                "writeDate": write_date,
            })
        
        logger.info(f"Extracted {len(contents)} job postings")
        return contents

