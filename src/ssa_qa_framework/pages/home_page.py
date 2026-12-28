from playwright.sync_api import Locator

from ssa_qa_framework.pages.base_page import BasePage


class HomePage(BasePage):
    def open(self) -> None:
        self.goto("/")

    def home_heading(self) -> Locator:
        return self.page.get_by_role(
            "heading",
            name="Your most-needed services, online",
            level=2,
        )

    def search_box(self) -> Locator:
        return self.page.get_by_role("searchbox", name="Search")

    def navigation_button(self, name: str) -> Locator:
        return self.page.get_by_role("button", name=name)

    def online_services_link(self, name: str) -> Locator:
        return self.page.get_by_role("link", name=name)
