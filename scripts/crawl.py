#!/usr/bin/env python3
"""
Main crawl CLI script
"""
import argparse
import logging
import sys
from pathlib import Path
import yaml

# Add parent directory to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

# Import crawlers
from crawlers.universities.seoul_city import SeoulCityCrawler
from crawlers.universities.kangwon_gangneung import KangwonGangneungCrawler


def setup_logging(log_level: str = "INFO", log_dir: Path = None):
    """Setup logging configuration."""
    if log_dir:
        log_dir.mkdir(parents=True, exist_ok=True)
        log_file = log_dir / "crawler.log"
        logging.basicConfig(
            level=getattr(logging, log_level.upper()),
            format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
            handlers=[
                logging.FileHandler(log_file, encoding='utf-8'),
                logging.StreamHandler()
            ]
        )
    else:
        logging.basicConfig(
            level=getattr(logging, log_level.upper()),
            format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
        )


def load_config(config_path: Path = None):
    """Load configuration from YAML file."""
    if config_path is None:
        config_path = Path(__file__).parent.parent / "configs" / "settings.yaml"
    
    with open(config_path, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f)


def get_crawler_class(university_key: str):
    """Get crawler class for a university."""
    crawlers = {
        "seoul_city": SeoulCityCrawler,
        "kangwon_gangneung": KangwonGangneungCrawler,
    }
    return crawlers.get(university_key)


def crawl_university(university_key: str, config: dict, output_dir: Path):
    """Crawl a single university."""
    logger = logging.getLogger(__name__)
    
    crawler_class = get_crawler_class(university_key)
    if not crawler_class:
        logger.error(f"Unknown university: {university_key}")
        return False
    
    logger.info(f"Starting crawl for {university_key}")
    
    crawler = crawler_class(
        output_dir=output_dir,
        rate_limit=config.get("rate_limit", 2.0),
        max_retries=config.get("max_retries", 3),
        timeout=config.get("page_load_timeout", 30),
        headless=config.get("headless", True),
        user_agent=config.get("user_agent")
    )
    
    success = crawler.run()
    
    if success:
        logger.info(f"Successfully crawled {university_key}")
    else:
        logger.error(f"Failed to crawl {university_key}")
    
    return success


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description="Crawl university recruitment postings"
    )
    parser.add_argument(
        "--university",
        type=str,
        help="University key to crawl (e.g., 'seoul_city', 'kangwon_gangneung')"
    )
    parser.add_argument(
        "--all",
        action="store_true",
        help="Crawl all enabled universities"
    )
    parser.add_argument(
        "--config",
        type=Path,
        help="Path to settings YAML file"
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        help="Output directory for results"
    )
    parser.add_argument(
        "--log-level",
        type=str,
        default="INFO",
        choices=["DEBUG", "INFO", "WARNING", "ERROR"],
        help="Logging level"
    )
    parser.add_argument(
        "--headless",
        action="store_true",
        help="Run browser in headless mode"
    )
    
    args = parser.parse_args()
    
    # Load configuration
    config = load_config(args.config)
    
    # Override config with CLI args
    if args.headless:
        config["headless"] = True
    
    # Setup logging
    log_dir = Path(config.get("log_dir", "data/logs"))
    setup_logging(args.log_level, log_dir)
    
    logger = logging.getLogger(__name__)
    
    # Determine output directory
    output_dir = args.output_dir or Path(config.get("output_dir", "data/raw"))
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Load crawler configs
    crawlers_config_path = Path(__file__).parent.parent / "configs" / "crawlers.yaml"
    with open(crawlers_config_path, 'r', encoding='utf-8') as f:
        crawlers_config = yaml.safe_load(f)
    
    # Determine which universities to crawl
    if args.all:
        universities = [
            key for key, value in crawlers_config["universities"].items()
            if value.get("enabled", True)
        ]
        logger.info(f"Crawling {len(universities)} universities")
    elif args.university:
        universities = [args.university]
    else:
        parser.error("Must specify --university or --all")
    
    # Crawl universities
    results = {}
    for university_key in universities:
        try:
            success = crawl_university(university_key, config, output_dir)
            results[university_key] = success
        except Exception as e:
            logger.exception(f"Error crawling {university_key}: {e}")
            results[university_key] = False
    
    # Summary
    successful = sum(1 for v in results.values() if v)
    total = len(results)
    logger.info(f"Crawl complete: {successful}/{total} successful")
    
    return 0 if successful == total else 1


if __name__ == "__main__":
    sys.exit(main())

