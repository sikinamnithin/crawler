# Web Scraper Suite

A comprehensive Python-based web scraping toolkit with advanced bot detection bypass capabilities. Includes three progressively sophisticated scrapers for different levels of website protection.

## Features

- **Multiple Scraper Types** - From basic to advanced anti-detection
- **Bot Detection Bypass** - Handles strict sites like WSJ, Amazon, etc.
- **TLS/JA3 Fingerprinting** - Correct browser fingerprints
- **CDP Detection Hiding** - Patched Chrome to hide automation
- **Human Behavior Simulation** - Mouse movements, scrolling, delays
- **Stealth Mode** - Undetected-chromedriver integration

## Scrapers Overview

### 1. Basic Scraper (`scraper.py`)
**Best for:** Static HTML websites

- Uses requests + BeautifulSoup
- Fast and lightweight
- No JavaScript rendering
- Good for simple sites

**Usage:**
```bash
python scraper.py https://example.com
```

### 2. Advanced Scraper (`advanced_scraper.py`)
**Best for:** JavaScript-heavy sites with medium protection

- Uses Playwright with stealth plugins
- Full JavaScript rendering
- Anti-detection measures
- Works with sites like Amazon

**Features:**
- Playwright with real Chrome
- Stealth plugin integration
- Human-like mouse movements
- Random delays and scrolling

**Usage:**
```bash
python advanced_scraper.py https://example.com [wait_time]
```

### 3. Stealth Scraper (`stealth_scraper.py`)
**Best for:** Strict bot detection (WSJ, LinkedIn, etc.)

- Uses undetected-chromedriver
- Patched Chrome binary (removes CDP signatures)
- Correct TLS/JA3 fingerprint
- Passes advanced bot detection tests

**Features:**
- Binary-level Chrome patching
- Hides all automation markers
- Realistic browser fingerprint
- Human behavior simulation

**Usage:**
```bash
python stealth_scraper.py https://wsj.com [wait_time]
```

## Installation

### Prerequisites
- Python 3.13+
- Chrome/Chromium browser
- uv (Python package manager)

### Setup

1. **Install uv (if not installed):**
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
source $HOME/.local/bin/env
```

2. **Create virtual environment:**
```bash
uv venv
source .venv/bin/activate
```

3. **Install dependencies:**
```bash
uv pip install -r requirements.txt
```

4. **Install Playwright browsers (for advanced scraper):**
```bash
playwright install chromium
```

## Testing

### Test Browser Fingerprint
Check if your scraper passes bot detection tests:
```bash
python test_fingerprint.py
```

This will test:
- TLS/JA3 fingerprint
- CDP detection
- Browser properties
- Automation markers

## How It Works

### Bot Detection Bypass Techniques

#### 1. TLS/JA3 Fingerprinting
- Uses real Chrome (not Chromium) for correct TLS handshake
- Matches genuine browser fingerprints
- Bypasses TLS-based bot detection

#### 2. CDP (Chrome DevTools Protocol) Hiding
- Patches Chrome binary to remove automation markers
- Hides `cdc_` variables
- Removes `navigator.webdriver` flag
- Makes Chrome look like normal user browser

#### 3. Browser Property Spoofing
- Realistic plugins (PDF viewer, etc.)
- Proper touch points
- Correct hardware concurrency
- Matching language preferences

#### 4. Human Behavior Simulation
- Bezier curve mouse movements
- Random scrolling patterns
- Natural delays (1-5 seconds)
- Viewport interactions

## Architecture

```
┌─────────────────────────────────────────┐
│         scraper.py                      │
│  (requests + BeautifulSoup)             │
│  Fast, simple, static HTML              │
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│      advanced_scraper.py                │
│  (Playwright + playwright-stealth)      │
│  JS rendering, medium protection        │
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│      stealth_scraper.py                 │
│  (undetected-chromedriver)              │
│  Patched Chrome, strict sites           │
│  ✅ Bypasses WSJ, LinkedIn, etc.        │
└─────────────────────────────────────────┘
```

## What Gets Extracted

All scrapers extract:
- Page title
- All links (href + text)
- Headings (H1-H6)
- Full page text
- Screenshots
- Raw HTML

Output saved to:
- `screenshot.png` / `screenshot_stealth.png`
- `page_content.html` / `page_content_stealth.html`

## Production Considerations

### For Large-Scale Scraping:

1. **Rate Limiting**
   - Respect robots.txt
   - 1-2 requests per second per domain
   - Use delays between requests

2. **Batching**
   - Group URLs by domain
   - Process 20-50 URLs per batch
   - Reuse browser sessions

3. **Queueing**
   - Use Redis/RabbitMQ for task queue
   - Distribute across multiple workers
   - Handle retries with exponential backoff

4. **Retry Logic**
   - 3-5 retries with exponential backoff
   - Circuit breaker for failing domains
   - Dead letter queue for permanent failures

5. **Storage**
   - Metadata in PostgreSQL
   - Raw HTML in S3
   - Hot cache in Redis

## Performance

### Basic Scraper
- Speed: ~10-50 pages/second
- Memory: ~50MB
- Good for: 100K+ pages/day

### Advanced Scraper
- Speed: ~2-5 pages/second
- Memory: ~200MB per browser
- Good for: 10K+ pages/day

### Stealth Scraper
- Speed: ~1-3 pages/second
- Memory: ~300MB per browser
- Good for: Strict sites, lower volume

## Troubleshooting

### Chrome version mismatch
```bash
# Check your Chrome version
google-chrome --version

# Update version_main in code to match
driver = uc.Chrome(options=options, version_main=140)
```

### ImportError: distutils
```bash
uv pip install setuptools
```

### Playwright timeout
Change `wait_until` parameter:
```python
# From:
page.goto(url, wait_until='networkidle')

# To:
page.goto(url, wait_until='load')
```

## Legal & Ethical Considerations

⚠️ **Important:**
- Always check `robots.txt`
- Respect website Terms of Service
- Use appropriate rate limiting
- Don't overwhelm servers
- Only scrape public data
- Consider using official APIs when available

## Dependencies

- `requests` - HTTP library
- `beautifulsoup4` - HTML parsing
- `playwright` - Browser automation
- `playwright-stealth` - Anti-detection
- `undetected-chromedriver` - Patched Chrome
- `selenium` - WebDriver

## Project Structure

```
crawler/
├── scraper.py              # Basic scraper
├── advanced_scraper.py     # Playwright scraper
├── stealth_scraper.py      # Undetected scraper
├── test_fingerprint.py     # Test bot detection
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## Future Enhancements

- [ ] CAPTCHA solver integration
- [ ] Proxy rotation support
- [ ] Distributed worker pool
- [ ] API for job submission
- [ ] Web UI dashboard
- [ ] Metrics and monitoring
- [ ] Docker containerization

## License

MIT

## Contributing

Contributions welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

---

**Built with Python** 🐍 | **Powered by real Chrome** 🚀
