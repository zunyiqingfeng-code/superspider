from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from pyspider.core.models import Request, Response
from pyspider.core.spider import Spider


def test_spider_start_processes_multiple_same_priority_urls():
    spider = Spider("queue-order")
    spider.set_start_urls("https://example.com/1", "https://example.com/2")
    spider.set_thread_count(1)

    processed = []

    def fake_download(req):
        return Response(
            url=req.url,
            status_code=200,
            headers={},
            content=b"",
            text=req.url,
            request=req,
            duration=0.01,
            error=None,
        )

    spider.downloader.download = fake_download
    spider.add_pipeline(lambda page: processed.append(page.response.url))

    spider.start()

    assert processed == [
        "https://example.com/1",
        "https://example.com/2",
    ]


def test_spider_add_request_deduplicates_urls():
    spider = Spider("dedupe")

    spider.add_request(Request(url="https://example.com"))
    spider.add_request(Request(url="https://example.com"))

    assert spider.request_queue.qsize() == 1


def test_spider_auto_follow_links_stays_within_allowed_domains():
    spider = Spider("auto-follow", thread_count=1, max_depth=1)
    spider.set_start_urls("https://example.com/start")
    spider.enable_auto_follow_links(max_links_per_page=5)

    processed = []
    bodies = {
        "https://example.com/start": b"""
            <html><body>
                <a href=\"/next#section\">Next</a>
                <a href=\"https://other.example.net/offsite\">Offsite</a>
            </body></html>
        """,
        "https://example.com/next": b"<html><title>Next</title></html>",
    }

    def fake_download(req):
        body = bodies[req.url]
        return Response(
            url=req.url,
            status_code=200,
            headers={"Content-Type": "text/html"},
            content=body,
            text=body.decode(),
            request=req,
            duration=0.01,
            error=None,
        )

    spider.downloader.download = fake_download
    spider.add_pipeline(lambda page: processed.append(page.response.url))

    spider.start()

    assert processed == ["https://example.com/start", "https://example.com/next"]
    assert "other.example.net" not in spider.get_runtime_stats()["allowed_domains"]


def test_spider_pipeline_and_middleware_decorators_register_callbacks():
    spider = Spider("decorators")

    @spider.middleware
    def mark_request(req):
        req.set_header("X-Test", "yes")
        return req

    @spider.pipeline
    def collect_page(page):
        page.set_data("seen", True)

    req = Request(url="https://example.com")
    for middleware in spider.middlewares:
        req = middleware(req)

    assert req.headers["X-Test"] == "yes"
    assert len(spider.pipelines) == 1
