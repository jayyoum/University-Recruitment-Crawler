# Reorganization Plan

## Current State Analysis
- **Project Type**: Web crawler for Korean university recruitment/job postings
- **Structure**: Each university has its own crawler script in numbered folders
- **Technology**: Selenium + BeautifulSoup
- **Output**: JSON files per university, combined into Excel
- **Scheduling**: APScheduler for periodic runs

## Proposed Folder Structure

```
Crawling/
├── README.md                    # Main documentation
├── requirements.txt             # Python dependencies
├── .gitignore                  # Ignore data, logs, caches
├── LICENSE                      # License file (if applicable)
│
├── src/                        # Core crawler library
│   ├── __init__.py
│   ├── base_crawler.py         # Base crawler class with common functionality
│   ├── selenium_utils.py       # Selenium setup and utilities
│   ├── parsers.py              # HTML parsing utilities
│   └── validators.py           # Output validation
│
├── configs/                    # Configuration files
│   ├── crawlers.yaml           # University crawler configurations
│   ├── settings.yaml           # Global settings (rate limits, timeouts, etc.)
│   └── output_schema.json      # Expected output schema
│
├── scripts/                    # CLI entrypoints
│   ├── __init__.py
│   ├── crawl.py                # Main crawl command
│   ├── combine.py              # Combine results
│   └── validate.py             # Validate outputs
│
├── crawlers/                   # University-specific crawlers
│   ├── __init__.py
│   ├── base.py                 # Base crawler implementation
│   └── universities/           # Individual university crawlers
│       ├── __init__.py
│       ├── seoul_city.py
│       ├── kangwon.py
│       └── ... (one per university)
│
├── data/                       # Output directory (gitignored)
│   ├── raw/                    # Individual university JSON files
│   ├── combined/               # Combined outputs
│   └── logs/                   # Crawler logs
│
├── tests/                      # Test suite
│   ├── __init__.py
│   ├── test_base_crawler.py
│   └── test_parsers.py
│
├── docs/                       # Documentation
│   ├── ARCHITECTURE.md
│   ├── ETHICS.md               # Ethical crawling guidelines
│   └── CONTRIBUTING.md
│
└── archive/                    # Old/exploratory code
    ├── notebooks/              # Jupyter notebooks
    └── legacy/                 # Old folder structure
```

## Implementation Steps

### Phase 1: Core Infrastructure
1. Create new folder structure
2. Create base crawler class with:
   - Rate limiting
   - Retry logic with exponential backoff
   - User-agent rotation
   - Error handling (timeouts, 429, 403)
   - Logging
3. Extract common Selenium utilities
4. Create configuration system (YAML)

### Phase 2: Migrate Crawlers
1. Convert university-specific crawlers to use base class
2. Move crawler configs to YAML
3. Standardize output format
4. Remove hardcoded paths

### Phase 3: CLI & Utilities
1. Create CLI interface (using argparse or click)
2. Refactor combine.py to use new structure
3. Add validation script
4. Update scheduler to use new structure

### Phase 4: Documentation & Cleanup
1. Write comprehensive README
2. Add .gitignore
3. Create requirements.txt
4. Move old code to archive/
5. Add ethical guidelines

### Phase 5: Testing & Verification
1. Test with one university crawler
2. Verify end-to-end flow
3. Check output format consistency

## Key Design Decisions

1. **Base Crawler Class**: All university crawlers inherit from a base class that handles:
   - Selenium setup/teardown
   - Rate limiting
   - Error handling
   - Logging
   - Output validation

2. **Configuration-Driven**: University-specific settings (URLs, selectors) moved to YAML configs

3. **No Hardcoded Credentials**: All sensitive data removed or made configurable via environment variables

4. **Polite Crawling Defaults**:
   - Default delay: 2-5 seconds between requests
   - Respect robots.txt (if applicable)
   - Configurable user-agent
   - Exponential backoff on errors

5. **Output Standardization**: All crawlers produce consistent JSON schema

6. **CLI Interface**: Simple commands like:
   - `python -m scripts.crawl --all`
   - `python -m scripts.crawl --university seoul_city`
   - `python -m scripts.combine`
   - `python -m scripts.validate`

## Files to Create/Modify

### New Files:
- `src/base_crawler.py` - Base crawler class
- `src/selenium_utils.py` - Selenium helpers
- `configs/crawlers.yaml` - University configurations
- `configs/settings.yaml` - Global settings
- `scripts/crawl.py` - Main CLI
- `scripts/combine.py` - Refactored combiner
- `scripts/validate.py` - Validator
- `README.md` - Main documentation
- `.gitignore` - Git ignore rules
- `requirements.txt` - Dependencies

### Files to Archive:
- All existing `code.py` files → `archive/legacy/`
- All existing `code.ipynb` files → `archive/notebooks/`
- Old `scheduler.py` → `archive/legacy/` (will create new one)

### Files to Remove:
- Hardcoded paths
- Private credentials (if any)
- Raw data files (move to data/ which is gitignored)

