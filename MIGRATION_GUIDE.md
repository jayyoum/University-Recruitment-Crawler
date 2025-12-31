# Migration Guide

This guide explains how to migrate from the old code structure to the new structure.

## Old Structure

```
Crawling/
├── 1_채용공고크롤링/
│   ├── {university}/
│   │   ├── CODE/
│   │   │   ├── code.py
│   │   │   └── result.json
│   │   └── LOGO/
├── combine.py
└── scheduler.py
```

## New Structure

```
Crawling/
├── src/                    # Core library
├── configs/               # Configuration files
├── scripts/               # CLI tools
├── crawlers/             # University crawlers
├── data/                 # Output (gitignored)
└── docs/                 # Documentation
```

## Key Changes

### 1. Crawler Implementation
**Old**: Each university had a standalone `code.py` file
**New**: University crawlers inherit from `BaseCrawler` class

**Example Migration**:

Old (`code.py`):
```python
from selenium import webdriver
driver = webdriver.Chrome()
driver.get(url)
# ... scraping logic ...
```

New (`crawlers/universities/university.py`):
```python
from src.base_crawler import BaseCrawler

class UniversityCrawler(BaseCrawler):
    def crawl(self):
        # Scraping logic here
        pass
```

### 2. Configuration
**Old**: Hardcoded URLs and selectors in code
**New**: YAML configuration files

**Example**:
```yaml
# configs/crawlers.yaml
universities:
  university_key:
    name: "University Name"
    base_url: "https://..."
    selectors:
      link: "#selector"
```

### 3. Running Crawlers
**Old**: Run individual `code.py` files
**New**: Use CLI tool

```bash
# Old
python 1_채용공고크롤링/1_서울시립대학교/CODE/code.py

# New
python -m scripts.crawl --university seoul_city
```

### 4. Combining Results
**Old**: Run `combine.py` directly
**New**: Use CLI tool

```bash
# Old
python combine.py

# New
python -m scripts.combine
```

## Migration Steps

### Step 1: Archive Old Code
```bash
python scripts/archive_old_code.py
```

This moves the old structure to `archive/legacy/`.

### Step 2: Create New Crawler
1. Copy scraping logic from old `code.py`
2. Create new class inheriting from `BaseCrawler`
3. Implement `crawl()` method
4. Add configuration to `configs/crawlers.yaml`
5. Register in `scripts/crawl.py`

### Step 3: Test
```bash
# Test single crawler
python -m scripts.crawl --university your_university_key

# Validate output
python -m scripts.validate --dir data/raw
```

### Step 4: Update Scheduler (if used)
Old scheduler used hardcoded paths. New scheduler should use CLI:

```python
# Old
os.system(f"python {code_file}")

# New
os.system("python -m scripts.crawl --all")
```

## Benefits of New Structure

1. **Code Reuse**: Common functionality in base class
2. **Maintainability**: Easier to update and fix bugs
3. **Configuration**: No code changes needed for URL/selector updates
4. **Error Handling**: Built-in retry logic and error handling
5. **Logging**: Structured logging with levels
6. **Testing**: Easier to write and run tests
7. **Documentation**: Clear structure and documentation

## Common Issues

### Import Errors
If you see import errors, ensure:
- Python path includes project root
- All `__init__.py` files are present
- Dependencies are installed: `pip install -r requirements.txt`

### Selector Changes
If selectors break:
1. Update `configs/crawlers.yaml`
2. No code changes needed

### Rate Limiting
If getting blocked:
1. Increase `rate_limit` in `configs/settings.yaml`
2. Check logs for specific errors

## Need Help?

- Check `docs/ARCHITECTURE.md` for architecture details
- Check `docs/ETHICS.md` for ethical guidelines
- Review example crawlers in `crawlers/universities/`

