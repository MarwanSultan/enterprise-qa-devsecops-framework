from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path

from playwright.sync_api import (
    Browser,
    BrowserContext,
    Page,
    Playwright,
    sync_playwright,
)

from ssa_qa_framework.config import Settings


@contextmanager
def playwright_browser(settings: Settings) -> Iterator[tuple[Browser, Playwright]]:
    with sync_playwright() as playwright:
        browser_type = getattr(playwright, settings.browser)
        browser = browser_type.launch(
            headless=settings.headless,
            slow_mo=settings.slow_mo_ms,
        )
        try:
            yield browser, playwright
        finally:
            browser.close()


def new_context(browser: Browser, settings: Settings) -> BrowserContext:
    context = browser.new_context(
        base_url=str(settings.base_url),
        viewport={"width": 1440, "height": 900},
        locale="en-US",
        record_video_dir=(
            str(settings.output_dir / "videos") if settings.video_on_failure else None
        ),
    )
    context.set_default_timeout(settings.timeout_ms)
    context.set_default_navigation_timeout(settings.timeout_ms)
    return context


def capture_failure_evidence(
    page: Page,
    *,
    output_dir: Path,
    test_name: str,
) -> None:
    evidence_dir = output_dir / "failures" / test_name
    evidence_dir.mkdir(parents=True, exist_ok=True)
    page.screenshot(path=str(evidence_dir / "screenshot.png"), full_page=True)
    page.context.tracing.stop(path=str(evidence_dir / "trace.zip"))
