import allure
import pytest
from playwright.sync_api import expect

from ssa_qa_framework.pages.content_page import ContentPage
from ssa_qa_framework.pages.home_page import HomePage

pytestmark = [pytest.mark.ui, pytest.mark.regression]


@pytest.mark.smoke
@allure.id("SSA-HOME-001")
@allure.severity(allure.severity_level.CRITICAL)
def test_homepage_availability_and_rendering(page) -> None:
    home = HomePage(page)
    home.open()
    expect(home.home_heading()).to_be_visible()
    expect(home.search_box()).to_be_visible()
    expect(page).to_have_title("The United States Social Security Administration")


@allure.id("SSA-NAV-001")
def test_main_navigation_and_online_services(page) -> None:
    home = HomePage(page)
    home.open()
    expect(home.navigation_button("Benefits")).to_be_visible()
    expect(home.navigation_button("Medicare")).to_be_visible()
    expect(home.navigation_button("Card & record")).to_be_visible()
    expect(home.online_services_link("Check eligibility")).to_be_visible()


@allure.id("SSA-RET-001")
def test_retirement_benefits_information(page) -> None:
    content = ContentPage(page)
    content.open("/retirement")
    expect(content.page_heading("Retirement benefits")).to_be_visible()
    expect(content.link("Plan for Retirement")).to_be_visible()
    expect(content.link("Learn how to apply")).to_be_visible()


@allure.id("SSA-DIS-001")
def test_disability_benefits_information(page) -> None:
    content = ContentPage(page)
    content.open("/disability")
    expect(content.page_heading("Disability")).to_be_visible()
    expect(content.link("Who can get Disability")).to_be_visible()
    expect(content.link("Learn how to apply")).to_be_visible()


@allure.id("SSA-MED-001")
def test_medicare_information(page) -> None:
    content = ContentPage(page)
    content.open("/medicare")
    expect(content.page_heading("Medicare")).to_be_visible()
    expect(content.main()).to_be_visible()


@allure.id("SSA-CARD-001")
def test_social_security_card_and_record_services(page) -> None:
    content = ContentPage(page)
    content.open("/number-card")
    expect(content.page_heading("Social Security number & card")).to_be_visible()
    expect(content.main()).to_be_visible()


@allure.id("SSA-FAQ-001")
def test_faq_navigation(page) -> None:
    content = ContentPage(page)
    content.open("/faqs/en")
    expect(content.page_heading("Frequently Asked Questions")).to_be_visible()
    expect(content.page.get_by_role("textbox", name="Search")).to_be_visible()


@allure.id("SSA-OFFICE-001")
def test_find_social_security_office(page) -> None:
    content = ContentPage(page)
    content.open("/locator")
    expect(content.page_heading("Find an office")).to_be_visible()
    expect(content.main()).to_be_visible()


@allure.id("SSA-PUB-001")
def test_publications_navigation(page) -> None:
    content = ContentPage(page)
    content.open("/pubs")
    expect(content.page_heading("Publications")).to_be_visible()
    expect(content.main()).to_be_visible()


@pytest.mark.accessibility
@allure.id("SSA-RESP-001")
def test_responsive_navigation_and_accessibility(page) -> None:
    page.set_viewport_size({"width": 390, "height": 844})
    home = HomePage(page)
    home.open()
    expect(home.home_heading()).to_be_visible()
    expect(page.get_by_role("button", name="Menu")).to_be_visible()
    expect(page.get_by_role("link", name="Skip to main content")).to_be_visible()
