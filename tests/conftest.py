import json
import logging
from collections.abc import Generator
from pathlib import Path

import pytest
from playwright.sync_api import Browser, BrowserContext, Page, Playwright
from reportportal_client import RPLogger

from ssa_qa_framework.api_client import APIClient
from ssa_qa_framework.browser import (
    capture_failure_evidence,
    new_context,
    playwright_browser,
)
from ssa_qa_framework.config import Settings, get_settings
from ssa_qa_framework.mocks.mock_api import MockApiServer
from ssa_qa_framework.pages.content_page import ContentPage
from ssa_qa_framework.pages.home_page import HomePage

logging.setLoggerClass(RPLogger)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(
    item: pytest.Item,
    call: pytest.CallInfo[None],
) -> Generator:
    outcome = yield
    report = outcome.get_result()
    setattr(item, f"rep_{report.when}", report)


@pytest.fixture(scope="session")
def settings() -> Settings:
    return get_settings()


@pytest.fixture(scope="session")
def playwright_and_browser(
    settings: Settings,
) -> Generator[tuple[Browser, Playwright], None, None]:
    with playwright_browser(settings) as result:
        yield result


@pytest.fixture
def browser_context(
    playwright_and_browser: tuple[Browser, Playwright],
    settings: Settings,
) -> Generator[BrowserContext, None, None]:
    browser, _ = playwright_and_browser
    context = new_context(browser, settings)
    context.tracing.start(screenshots=True, snapshots=True, sources=True)
    try:
        yield context
    finally:
        context.close()


@pytest.fixture
def page(
    browser_context: BrowserContext,
    request: pytest.FixtureRequest,
    rp_logger: logging.Logger,
    settings: Settings,
) -> Generator[Page, None, None]:
    page = browser_context.new_page()
    console_errors: list[str] = []
    failed_requests: list[str] = []

    def capture_console(message) -> None:
        if message.type == "error":
            console_errors.append(message.text)

    def capture_request_failure(request) -> None:
        url = request.url
        if "?" in url:
            url = url.split("?", 1)[0]
        failed_requests.append(f"{request.method} {url}")

    page.on("console", capture_console)
    page.on("requestfailed", capture_request_failure)
    yield page
    test_name = request.node.name
    report = getattr(request.node, "rep_call", None)
    if report is not None and report.failed and settings.screenshot_on_failure:
        capture_failure_evidence(
            page,
            output_dir=Path(settings.output_dir),
            test_name=test_name,
        )
        evidence_dir = Path(settings.output_dir) / "failures" / test_name
        screenshot = evidence_dir / "screenshot.png"
        trace = evidence_dir / "trace.zip"
        if screenshot.exists():
            rp_logger.info(
                "Failure screenshot",
                attachment={
                    "name": "Failure screenshot",
                    "data": screenshot.read_bytes(),
                    "mime": "image/png",
                },
            )
        if trace.exists():
            rp_logger.info(
                "Playwright trace",
                attachment={
                    "name": "Playwright trace",
                    "data": trace.read_bytes(),
                    "mime": "application/zip",
                },
            )
    if console_errors:
        rp_logger.info(
            "Browser console errors",
            attachment={
                "name": "Browser console errors",
                "data": json.dumps(console_errors, indent=2).encode(),
                "mime": "application/json",
            },
        )
    if failed_requests:
        rp_logger.info(
            "Failed browser requests",
            attachment={
                "name": "Failed browser requests",
                "data": json.dumps(failed_requests, indent=2).encode(),
                "mime": "application/json",
            },
        )


@pytest.fixture(scope="session")
def rp_logger() -> logging.Logger:
    logger = logging.getLogger("ssa_qa_framework.reportportal")
    logger.setLevel(logging.INFO)
    return logger


@pytest.fixture
def home(page: Page) -> HomePage:
    return HomePage(page)


@pytest.fixture
def content(page: Page) -> ContentPage:
    return ContentPage(page)


@pytest.fixture(scope="session")
def mock_api() -> Generator[MockApiServer, None, None]:
    with MockApiServer() as server:
        yield server


@pytest.fixture
def api_client(
    playwright_and_browser: tuple[Browser, Playwright],
    mock_api: MockApiServer,
) -> Generator[APIClient, None, None]:
    from ssa_qa_framework.mocks.mock_api import _Handler

    _Handler.reset()
    _, playwright = playwright_and_browser
    context = playwright.request.new_context(base_url=mock_api.base_url)
    try:
        yield APIClient(context)
    finally:
        context.dispose()
