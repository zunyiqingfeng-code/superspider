# PySpider

PySpider is SuperSpider's Python runtime for people who want to go from **URL → clean dataset** quickly, then scale the same crawler into AI extraction, browser automation, media parsing, and distributed jobs.

## Why People Pick PySpider

- **Fast first win** — write a crawler in a few lines with decorator-based pipelines and middleware.
- **Real crawl ergonomics** — optional same-site link discovery, domain allow-lists, retries, rate limits, content deduplication, and runtime stats.
- **AI-ready output** — pipe pages into smart parsers, LLM extraction, entity extraction, summarization, and dataset writers.
- **Production path** — add proxies, robots.txt handling, checkpoints, Redis-style distributed scheduling, observability artifacts, and browser rendering only when needed.

## 60-Second Example

```python
from pyspider.core.spider import Spider

spider = (
    Spider("docs-demo", thread_count=4, rate_limit=2, max_depth=1)
    .set_start_urls("https://example.com")
    .enable_auto_follow_links(max_links_per_page=25)
)

@spider.middleware
def add_headers(request):
    request.set_header("User-Agent", "SuperSpiderBot/1.0")
    return request

@spider.pipeline
def collect(page):
    print(page.response.status_code, page.response.url)

spider.start()
print(spider.get_runtime_stats())
```

## Core Functions

- Python-native CLI: `python -m pyspider`
- Scrapy-style project runtime plus small-script friendly APIs
- Decorator-based request middleware and page pipelines
- Same-site auto-follow crawling with domain allow-lists
- AI extraction and research workflows
- Browser + HTTP hybrid crawling
- Anti-bot, captcha, node-reverse, media handling, and dataset output

## Concrete Media Coverage

- HLS / DASH parsing and download
- FFmpeg-assisted media processing
- DRM inspection
- Platform parsing for YouTube, Bilibili, IQIYI, Tencent Video, and Youku

## Capability Range

- From quick crawler experiments to full project scaffolding
- From web-page extraction to AI-assisted extraction pipelines
- From browser-driven crawling to structured result output
- From a laptop proof-of-concept to distributed workers with checkpoints and observability

## Install Packages

- Windows: `..\scripts\windows\install-pyspider.bat`
- Linux: `../scripts/linux/install-pyspider.sh`
- macOS: `../scripts/macos/install-pyspider.sh`

## Install Output

- `.venv-pyspider`
- Editable Python install
- Runnable `python -m pyspider version`

## Best Fit

- Rapid project starts
- AI-assisted extraction and orchestration
- Teams that want Python-side flexibility for analysis and automation
- Contributors who want approachable crawler code with a clear path to advanced features
