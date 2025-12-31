"""
Selenium utilities for web crawling
"""
import logging
import time
from typing import Optional
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException, WebDriverException

logger = logging.getLogger(__name__)


def create_driver(
    headless: bool = True,
    detach: bool = False,
    user_agent: Optional[str] = None,
    implicit_wait: int = 10
) -> webdriver.Chrome:
    """
    Create and configure a Chrome WebDriver instance.
    
    Args:
        headless: Run browser in headless mode
        detach: Keep browser open after script ends
        user_agent: Custom user agent string
        implicit_wait: Implicit wait time in seconds
    
    Returns:
        Configured Chrome WebDriver instance
    """
    chrome_options = Options()
    
    if headless:
        chrome_options.add_argument("--headless")
    
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
    chrome_options.add_experimental_option('useAutomationExtension', False)
    
    if user_agent:
        chrome_options.add_argument(f"--user-agent={user_agent}")
    else:
        # Default user agent
        chrome_options.add_argument(
            "--user-agent=Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
            "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        )
    
    if detach:
        chrome_options.add_experimental_option("detach", True)
    
    try:
        driver = webdriver.Chrome(options=chrome_options)
        driver.implicitly_wait(implicit_wait)
        logger.info("Chrome WebDriver created successfully")
        return driver
    except WebDriverException as e:
        logger.error(f"Failed to create WebDriver: {e}")
        raise


def safe_get(driver: webdriver.Chrome, url: str, timeout: int = 30) -> bool:
    """
    Safely navigate to a URL with timeout handling.
    
    Args:
        driver: WebDriver instance
        url: URL to navigate to
        timeout: Maximum wait time in seconds
    
    Returns:
        True if successful, False otherwise
    """
    try:
        logger.info(f"Navigating to: {url}")
        driver.set_page_load_timeout(timeout)
        driver.get(url)
        return True
    except TimeoutException:
        logger.warning(f"Timeout loading {url}")
        return False
    except Exception as e:
        logger.error(f"Error loading {url}: {e}")
        return False


def wait_for_element(driver: webdriver.Chrome, selector: str, timeout: int = 10):
    """
    Wait for an element to be present on the page.
    
    Args:
        driver: WebDriver instance
        selector: CSS selector
        timeout: Maximum wait time in seconds
    
    Returns:
        WebElement if found, None otherwise
    """
    try:
        wait = WebDriverWait(driver, timeout)
        from selenium.webdriver.common.by import By
        element = wait.until(
            lambda d: d.find_element(By.CSS_SELECTOR, selector)
        )
        return element
    except TimeoutException:
        logger.warning(f"Element not found: {selector}")
        return None
    except Exception as e:
        logger.error(f"Error waiting for element {selector}: {e}")
        return None

