# University Recruitment Crawler

A professional web crawling pipeline for collecting university recruitment/job postings from Korean universities. This project provides a clean, maintainable, and ethical approach to web scraping with proper rate limiting, error handling, and output validation.

## 🎯 Project Purpose

This crawler collects publicly available job posting information from university websites. The data is used for research purposes to analyze recruitment trends and patterns across Korean universities.

**Note**: This tool respects website terms of service and implements polite crawling practices including rate limiting and robots.txt checking.

## 📋 Features

- **Modular Architecture**: Base crawler class with university-specific implementations
- **Polite Crawling**: Rate limiting, retry logic with exponential backoff, robots.txt checking
- **Robust Error Handling**: Graceful handling of timeouts, 429/403 errors, and malformed HTML
- **Comprehensive Logging**: Structured logging with timestamps and log levels
- **Output Validation**: Schema validation for consistent data structure
- **CLI Interface**: Easy-to-use command-line tools
- **Configuration-Driven**: YAML-based configuration for easy customization

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- Chrome browser (for Selenium)
- ChromeDriver (automatically managed by webdriver-manager)

### Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd Crawling
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

### Basic Usage

1. **Crawl a single university**:
```bash
python -m scripts.crawl --university seoul_city
```

2. **Crawl all enabled universities**:
```bash
python -m scripts.crawl --all
```

3. **Combine results into Excel**:
```bash
python -m scripts.combine
```

4. **Validate output files**:
```bash
python -m scripts.validate --dir data/raw
```

## 📁 Project Structure

```
Crawling/
├── src/                    # Core crawler library
│   ├── base_crawler.py    # Base crawler class
│   └── selenium_utils.py  # Selenium utilities
├── configs/               # Configuration files
│   ├── settings.yaml      # Global settings
│   ├── crawlers.yaml      # University configurations
│   └── output_schema.json # Output schema
├── scripts/               # CLI entrypoints
│   ├── crawl.py          # Main crawl command
│   ├── combine.py        # Combine results
│   └── validate.py       # Validate outputs
├── crawlers/             # University-specific crawlers
│   └── universities/    # Individual implementations
├── data/                 # Output directory (gitignored)
│   ├── raw/             # Individual JSON files
│   └── combined/        # Combined Excel files
└── docs/                # Documentation
```

## ⚙️ Configuration

### Global Settings (`configs/settings.yaml`)

Configure rate limits, timeouts, and other global settings:

```yaml
rate_limit: 2.0          # Seconds between requests
max_retries: 3           # Maximum retry attempts
page_load_timeout: 30    # Page load timeout
headless: true           # Run browser in headless mode
```

### University Configurations (`configs/crawlers.yaml`)

Add or modify university crawler configurations:

```yaml
universities:
  seoul_city:
    name: "서울시립대학교"
    base_url: "https://..."
    selectors:
      link: "#selector"
      date: "#selector"
    enabled: true
```

## 📊 Output Format

Results are saved as JSON files with the following structure:

```json
[
  {
    "university": "서울시립대학교",
    "where": "서울",
    "subject": "Job Title",
    "link": "https://...",
    "status": "OPEN",
    "range": "Position Level",
    "from": "2024-01-01",
    "to": "2024-01-31",
    "writeDate": "2024-01-01"
  }
]
```

## 🛡️ Ethical Usage Guidelines

This crawler implements ethical web scraping practices:

1. **Rate Limiting**: Default 2-second delay between requests
2. **Robots.txt**: Checks and respects robots.txt files
3. **User-Agent**: Uses identifiable user-agent string
4. **Error Handling**: Graceful handling of errors without overwhelming servers
5. **Terms of Service**: Users should review and comply with each website's ToS

**Important**: 
- Only crawl publicly available information
- Respect website terms of service
- Do not use for commercial purposes without permission
- Consider contacting website administrators for large-scale crawling

## 🧪 Testing

Run validation on output files:

```bash
python -m scripts.validate --dir data/raw
```

## 📝 Adding a New University Crawler

1. Create a new crawler class in `crawlers/universities/`:

```python
from src.base_crawler import BaseCrawler

class NewUniversityCrawler(BaseCrawler):
    def __init__(self, output_dir, **kwargs):
        super().__init__(
            university_name="University Name",
            base_url="https://...",
            output_dir=output_dir,
            **kwargs
        )
    
    def crawl(self):
        # Implementation here
        pass
```

2. Add configuration to `configs/crawlers.yaml`
3. Register in `scripts/crawl.py` `get_crawler_class()` function

## 🐛 Troubleshooting

### ChromeDriver Issues
If you encounter ChromeDriver errors, ensure Chrome is up to date. The `webdriver-manager` package should handle this automatically.

### Timeout Errors
Increase timeout in `configs/settings.yaml`:
```yaml
page_load_timeout: 60
```

### Rate Limiting
If you're being blocked, increase the rate limit:
```yaml
rate_limit: 5.0
```

## 📄 License

[Specify your license here]

## 🤝 Contributing

Contributions are welcome! Please ensure:
- Code follows existing style conventions
- New crawlers include proper error handling
- Tests are added for new features
- Documentation is updated

## ⚠️ Disclaimer

This tool is for research and educational purposes only. Users are responsible for:
- Complying with website terms of service
- Respecting robots.txt files
- Not overloading servers with requests
- Using data responsibly and ethically

## 📧 Contact

[Your contact information]

