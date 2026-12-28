from playwright.sync_api import Locator

from ssa_qa_framework.pages.base_page import BasePage


class ContentPage(BasePage):
    def open(self, path: str) -> None:
        self.goto(path)

    def page_heading(self, name: str) -> Locator:
        return self.heading(name)

    def link(self, name: str) -> Locator:
        return self.page.get_by_role("link", name=name)
