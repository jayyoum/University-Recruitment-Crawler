"""
Tests for base crawler functionality
"""
import unittest
from pathlib import Path
from unittest.mock import Mock, patch
import sys

sys.path.insert(0, str(Path(__file__).parent.parent))

from src.base_crawler import BaseCrawler


class TestBaseCrawler(unittest.TestCase):
    """Test cases for BaseCrawler."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.output_dir = Path("/tmp/test_crawler_output")
        self.output_dir.mkdir(exist_ok=True)
    
    def tearDown(self):
        """Clean up test fixtures."""
        import shutil
        if self.output_dir.exists():
            shutil.rmtree(self.output_dir)
    
    def test_init(self):
        """Test crawler initialization."""
        crawler = BaseCrawler(
            university_name="Test University",
            base_url="https://example.com",
            output_dir=self.output_dir
        )
        self.assertEqual(crawler.university_name, "Test University")
        self.assertEqual(crawler.base_url, "https://example.com")
        self.assertEqual(crawler.rate_limit, 2.0)
    
    def test_validate_output(self):
        """Test output validation."""
        crawler = BaseCrawler(
            university_name="Test",
            base_url="https://example.com",
            output_dir=self.output_dir
        )
        
        # Valid data
        valid_data = [
            {
                "university": "Test",
                "subject": "Job Title",
                "link": "https://example.com/job",
                "writeDate": "2024-01-01"
            }
        ]
        self.assertTrue(crawler.validate_output(valid_data))
        
        # Invalid data (not a list)
        self.assertFalse(crawler.validate_output({}))
        
        # Invalid data (missing fields)
        invalid_data = [{"university": "Test"}]
        self.assertFalse(crawler.validate_output(invalid_data))


if __name__ == "__main__":
    unittest.main()

