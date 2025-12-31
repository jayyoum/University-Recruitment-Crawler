"""
Base crawler class with common functionality
"""
import json
import logging
import time
from pathlib import Path
from typing import Dict, List, Optional, Any
from selenium import webdriver
from selenium.common.exceptions import WebDriverException, TimeoutException
from urllib.robotparser import RobotFileParser

from .selenium_utils import create_driver, safe_get


logger = logging.getLogger(__name__)


class BaseCrawler:
    """
    Base crawler class providing common functionality:
    - Rate limiting
    - Retry logic with exponential backoff
    - Error handling
    - Logging
    - Output validation
    """
    
    def __init__(
        self,
        university_name: str,
        base_url: str,
        output_dir: Path,
        rate_limit: float = 2.0,
        max_retries: int = 3,
        timeout: int = 30,
        headless: bool = True,
        user_agent: Optional[str] = None
    ):
        """
        Initialize base crawler.
        
        Args:
            university_name: Name of the university
            base_url: Base URL for the university's recruitment page
            output_dir: Directory to save output files
            rate_limit: Minimum seconds between requests
            max_retries: Maximum number of retries on failure
            timeout: Page load timeout in seconds
            headless: Run browser in headless mode
            user_agent: Custom user agent string
        """
        self.university_name = university_name
        self.base_url = base_url
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.rate_limit = rate_limit
        self.max_retries = max_retries
        self.timeout = timeout
        self.headless = headless
        self.user_agent = user_agent
        
        self.driver: Optional[webdriver.Chrome] = None
        self.last_request_time = 0.0
        
        logger.info(f"Initialized crawler for {university_name}")
    
    def _check_rate_limit(self):
        """Enforce rate limiting between requests."""
        elapsed = time.time() - self.last_request_time
        if elapsed < self.rate_limit:
            sleep_time = self.rate_limit - elapsed
            logger.debug(f"Rate limiting: sleeping for {sleep_time:.2f}s")
            time.sleep(sleep_time)
        self.last_request_time = time.time()
    
    def _check_robots_txt(self, url: str) -> bool:
        """
        Check if URL is allowed by robots.txt.
        
        Args:
            url: URL to check
        
        Returns:
            True if allowed, False otherwise
        """
        try:
            from urllib.parse import urlparse
            parsed = urlparse(url)
            robots_url = f"{parsed.scheme}://{parsed.netloc}/robots.txt"
            
            rp = RobotFileParser()
            rp.set_url(robots_url)
            rp.read()
            
            allowed = rp.can_fetch(self.user_agent or "*", url)
            if not allowed:
                logger.warning(f"URL blocked by robots.txt: {url}")
            return allowed
        except Exception as e:
            logger.debug(f"Could not check robots.txt: {e}")
            # If we can't check, assume allowed (but log it)
            return True
    
    def _retry_with_backoff(self, func, *args, **kwargs):
        """
        Execute a function with exponential backoff retry logic.
        
        Args:
            func: Function to execute
            *args: Positional arguments for func
            **kwargs: Keyword arguments for func
        
        Returns:
            Function result
        
        Raises:
            Exception: If all retries fail
        """
        for attempt in range(self.max_retries):
            try:
                return func(*args, **kwargs)
            except (TimeoutException, WebDriverException) as e:
                if attempt == self.max_retries - 1:
                    logger.error(f"Max retries reached for {func.__name__}")
                    raise
                
                backoff_time = 2 ** attempt
                logger.warning(
                    f"Attempt {attempt + 1} failed for {func.__name__}: {e}. "
                    f"Retrying in {backoff_time}s..."
                )
                time.sleep(backoff_time)
            except Exception as e:
                logger.error(f"Unexpected error in {func.__name__}: {e}")
                raise
    
    def setup(self):
        """Initialize the WebDriver."""
        try:
            self.driver = create_driver(
                headless=self.headless,
                user_agent=self.user_agent,
                implicit_wait=10
            )
            logger.info(f"WebDriver setup complete for {self.university_name}")
        except Exception as e:
            logger.error(f"Failed to setup WebDriver: {e}")
            raise
    
    def teardown(self):
        """Clean up resources."""
        if self.driver:
            try:
                self.driver.quit()
                logger.info(f"WebDriver closed for {self.university_name}")
            except Exception as e:
                logger.warning(f"Error closing WebDriver: {e}")
    
    def crawl(self) -> List[Dict[str, Any]]:
        """
        Main crawl method. Must be implemented by subclasses.
        
        Returns:
            List of job posting dictionaries
        """
        raise NotImplementedError("Subclasses must implement crawl() method")
    
    def validate_output(self, data: List[Dict[str, Any]]) -> bool:
        """
        Validate output data structure.
        
        Args:
            data: List of job posting dictionaries
        
        Returns:
            True if valid, False otherwise
        """
        if not isinstance(data, list):
            logger.error("Output must be a list")
            return False
        
        required_fields = ["university", "subject", "link", "writeDate"]
        
        for i, item in enumerate(data):
            if not isinstance(item, dict):
                logger.error(f"Item {i} is not a dictionary")
                return False
            
            for field in required_fields:
                if field not in item:
                    logger.warning(f"Item {i} missing required field: {field}")
            
            # Validate link format
            if "link" in item and not item["link"].startswith(("http://", "https://")):
                logger.warning(f"Item {i} has invalid link format: {item['link']}")
        
        logger.info(f"Validated {len(data)} items")
        return True
    
    def save_results(self, data: List[Dict[str, Any]], filename: Optional[str] = None):
        """
        Save crawl results to JSON file.
        
        Args:
            data: List of job posting dictionaries
            filename: Optional custom filename (defaults to university name)
        """
        if filename is None:
            filename = f"{self.university_name.replace(' ', '_')}.json"
        
        output_path = self.output_dir / filename
        
        try:
            with open(output_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            logger.info(f"Saved {len(data)} results to {output_path}")
        except Exception as e:
            logger.error(f"Failed to save results: {e}")
            raise
    
    def run(self) -> bool:
        """
        Run the crawler end-to-end.
        
        Returns:
            True if successful, False otherwise
        """
        try:
            self.setup()
            
            # Check robots.txt
            if not self._check_robots_txt(self.base_url):
                logger.warning(f"Skipping {self.university_name} - blocked by robots.txt")
                return False
            
            self._check_rate_limit()
            
            # Run crawl
            results = self._retry_with_backoff(self.crawl)
            
            # Validate and save
            if self.validate_output(results):
                self.save_results(results)
                return True
            else:
                logger.error("Output validation failed")
                return False
                
        except Exception as e:
            logger.error(f"Crawl failed for {self.university_name}: {e}")
            return False
        finally:
            self.teardown()
    
    def __enter__(self):
        """Context manager entry."""
        self.setup()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit."""
        self.teardown()

