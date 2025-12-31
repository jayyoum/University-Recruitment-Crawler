# Ethical Web Crawling Guidelines

This document outlines the ethical principles and best practices for using this web crawler.

## Core Principles

### 1. Respect for Website Resources
- **Rate Limiting**: Always implement delays between requests (default: 2 seconds)
- **Server Load**: Avoid overwhelming servers with concurrent requests
- **Off-Peak Hours**: Consider running crawls during off-peak hours when possible

### 2. Legal Compliance
- **Terms of Service**: Review and comply with each website's Terms of Service
- **robots.txt**: Respect robots.txt directives
- **Copyright**: Respect copyright and intellectual property rights
- **Data Usage**: Only use data for permitted purposes

### 3. Transparency
- **User-Agent**: Use identifiable user-agent strings
- **Contact Information**: Provide contact information in user-agent or headers
- **Purpose**: Be transparent about the purpose of crawling

### 4. Data Responsibility
- **Privacy**: Do not collect personal information without consent
- **Public Data Only**: Only crawl publicly available information
- **Data Security**: Securely store and handle collected data
- **Data Retention**: Delete data when no longer needed

## Implementation in This Project

### Rate Limiting
- Default: 2 seconds between requests
- Configurable via `configs/settings.yaml`
- Exponential backoff on errors

### Robots.txt Checking
- Automatic checking before crawling
- Respects disallowed paths
- Logs warnings when blocked

### Error Handling
- Graceful handling of 429 (Too Many Requests) errors
- Automatic retry with exponential backoff
- Stops crawling if repeatedly blocked

### User-Agent
- Identifiable user-agent string
- Includes project information
- Can be customized in configuration

## Best Practices

1. **Start Small**: Test with a single page before full crawl
2. **Monitor Logs**: Watch for errors or warnings
3. **Respect Blocks**: If blocked, stop and investigate
4. **Contact Administrators**: For large-scale crawling, consider contacting website administrators
5. **Regular Updates**: Keep selectors and logic updated to avoid unnecessary requests

## When to Stop Crawling

Stop immediately if:
- Receiving 403 Forbidden errors repeatedly
- Receiving 429 Too Many Requests errors
- Website blocks your IP address
- Legal notice is received
- Website requests you to stop

## Resources

- [robots.txt Specification](https://www.robotstxt.org/)
- [Web Scraping Ethics](https://www.scrapehero.com/web-scraping-ethics/)
- [GDPR Considerations](https://gdpr.eu/)

## Reporting Issues

If you encounter ethical concerns or legal issues, please:
1. Stop crawling immediately
2. Document the issue
3. Report to project maintainers
4. Review and update practices

