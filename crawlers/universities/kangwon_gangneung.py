"""
Kangwon National University Gangneung-Wonju (국립강릉원주대학교) crawler
"""
import logging
from pathlib import Path
from typing import Dict, List, Any
from bs4 import BeautifulSoup

from src.base_crawler import BaseCrawler
from src.selenium_utils import safe_get

logger = logging.getLogger(__name__)


class KangwonGangneungCrawler(BaseCrawler):
    """Crawler for Kangwon National University Gangneung-Wonju recruitment postings."""
    
    def __init__(self, output_dir: Path, **kwargs):
        super().__init__(
            university_name="국립강릉원주대학교",
            base_url="https://www.gwnu.ac.kr/kr/7924/subview.do",
            output_dir=output_dir,
            **kwargs
        )
        self.selectors = {
            "link": "#menu7924_obj173 > div._fnctWrap._articleTable > form:nth-child(2) > table > tbody > tr > td._artclTdTitle > a",
            "date": "#menu7924_obj173 > div._fnctWrap._articleTable > form:nth-child(2) > table > tbody > tr > td._artclTdRdate",
            "title": "#menu7924_obj173 > div._fnctWrap._articleTable > form:nth-child(2) > table > tbody > tr > td._artclTdTitle > a"
        }
    
    def crawl(self) -> List[Dict[str, Any]]:
        """Crawl Kangwon National University Gangneung-Wonju recruitment page."""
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
                link = "https://www.gwnu.ac.kr/kr/7924/subview.do" + a_href
            
            # Clean the title by removing newlines, tabs, and "새글"
            if i < len(title_elements):
                title = title_elements[i].text.replace('\n', '').replace('\t', '').replace('새글', '').strip()
            
            # Extract date
            if i < len(date_elements):
                write_date = date_elements[i].get_text(strip=True)
            
            contents.append({
                "university": "국립강릉원주대학교",
                "where": "강원도",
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

