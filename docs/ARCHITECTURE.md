# Architecture Documentation

## Overview

This project follows a modular architecture designed for maintainability and extensibility.

## Components

### 1. Core Library (`src/`)

#### `base_crawler.py`
- **Purpose**: Base class providing common crawling functionality
- **Features**:
  - Rate limiting
  - Retry logic with exponential backoff
  - Error handling (timeouts, 429/403)
  - Output validation
  - Logging
  - robots.txt checking

#### `selenium_utils.py`
- **Purpose**: Selenium WebDriver utilities
- **Features**:
  - WebDriver creation and configuration
  - Safe page navigation
  - Element waiting utilities

### 2. Configuration (`configs/`)

#### `settings.yaml`
Global settings including:
- Rate limits
- Timeouts
- Browser settings
- Output paths
- Logging configuration

#### `crawlers.yaml`
University-specific configurations:
- URLs
- CSS selectors
- University metadata
- Enable/disable flags

#### `output_schema.json`
JSON schema for output validation

### 3. Crawlers (`crawlers/`)

#### Structure
- Base crawler implementations
- University-specific crawlers in `universities/` subdirectory

#### Adding a New Crawler
1. Create a new class inheriting from `BaseCrawler`
2. Implement the `crawl()` method
3. Add configuration to `crawlers.yaml`
4. Register in `scripts/crawl.py`

### 4. Scripts (`scripts/`)

#### `crawl.py`
Main CLI for running crawlers:
- Single university crawl
- Batch crawl (all universities)
- Configuration management
- Logging setup

#### `combine.py`
Combine individual JSON results into Excel:
- Reads all JSON files from output directory
- Merges into single DataFrame
- Exports to Excel

#### `validate.py`
Validate output files:
- Schema validation
- Field presence checking
- Link format validation

### 5. Data (`data/`)

Directory structure:
- `raw/`: Individual university JSON files
- `combined/`: Combined Excel outputs
- `logs/`: Crawler logs

**Note**: This directory is gitignored to avoid committing scraped data.

## Data Flow

```
1. Configuration Load
   └─> configs/settings.yaml
   └─> configs/crawlers.yaml

2. Crawler Initialization
   └─> BaseCrawler setup
   └─> WebDriver creation

3. Crawling Process
   └─> robots.txt check
   └─> Rate limiting
   └─> Page navigation
   └─> HTML parsing
   └─> Data extraction

4. Output Processing
   └─> Validation
   └─> JSON export
   └─> (Optional) Combine to Excel
```

## Error Handling

### Retry Logic
- Exponential backoff: 2^attempt seconds
- Maximum retries: 3 (configurable)
- Specific handling for:
  - TimeoutException
  - WebDriverException
  - HTTP errors (429, 403)

### Logging
- Structured logging with levels
- File and console output
- Timestamps and context

## Extension Points

### Adding New Features
1. **New Crawler**: Inherit from `BaseCrawler`
2. **New Output Format**: Extend `combine.py`
3. **New Validation**: Extend `validate.py`
4. **New Configuration**: Add to YAML files

### Customization
- Rate limits: `configs/settings.yaml`
- Selectors: `configs/crawlers.yaml`
- Output format: Modify crawler `crawl()` method
- Validation rules: Modify `validate_output()` method

## Dependencies

### Core
- `selenium`: Web automation
- `beautifulsoup4`: HTML parsing
- `pandas`: Data processing
- `pyyaml`: Configuration

### Optional
- `apscheduler`: Scheduled crawling
- `webdriver-manager`: Automatic driver management

## Testing

Test structure:
- `tests/test_base_crawler.py`: Base crawler tests
- Unit tests for core functionality
- Integration tests for end-to-end flows

## Future Improvements

1. **Database Integration**: Store results in database
2. **API**: REST API for accessing results
3. **Dashboard**: Web interface for monitoring
4. **Notifications**: Alert on new postings
5. **Distributed Crawling**: Multi-machine support

