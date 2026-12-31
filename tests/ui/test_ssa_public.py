import pytest
from playwright.sync_api import expect

pytestmark = [pytest.mark.ui, pytest.mark.regression]


@pytest.mark.smoke
@pytest.mark.tc_id("SSA-HOME-001")
@pytest.mark.critical
def test_homepage_availability_and_rendering(page, home) -> None:
    home.open()
    expect(home.home_heading()).to_be_visible()
    expect(home.search_box()).to_be_visible()
    expect(page).to_have_title("The United States Social Security Administration")


@pytest.mark.tc_id("SSA-NAV-001")
def test_main_navigation_and_online_services(home) -> None:
    home.open()
    expect(home.navigation_button("Benefits")).to_be_visible()
    expect(home.navigation_button("Medicare")).to_be_visible()
    expect(home.navigation_button("Card & record")).to_be_visible()
    expect(home.online_services_link("Check eligibility")).to_be_visible()


@pytest.mark.tc_id("SSA-RET-001")
def test_retirement_benefits_information(content) -> None:
    content.open("/retirement")
    expect(content.page_heading("Retirement benefits")).to_be_visible()
    expect(content.link("Plan for Retirement")).to_be_visible()
    expect(content.link("Learn how to apply")).to_be_visible()


@pytest.mark.tc_id("SSA-DIS-001")
def test_disability_benefits_information(content) -> None:
    content.open("/disability")
    expect(content.page_heading("Disability")).to_be_visible()
    expect(content.link("Who can get Disability")).to_be_visible()
    expect(content.link("Learn how to apply")).to_be_visible()


@pytest.mark.tc_id("SSA-MED-001")
def test_medicare_information(content) -> None:
    content.open("/medicare")
    expect(content.page_heading("Medicare")).to_be_visible()
    expect(content.main()).to_be_visible()


@pytest.mark.tc_id("SSA-CARD-001")
def test_social_security_card_and_record_services(content) -> None:
    content.open("/number-card")
    expect(content.page_heading("Social Security number & card")).to_be_visible()
    expect(content.main()).to_be_visible()


@pytest.mark.tc_id("SSA-FAQ-001")
def test_faq_navigation(page, content) -> None:
    content.open("/faqs/en")
    expect(content.page_heading("Frequently Asked Questions")).to_be_visible()
    expect(content.page.get_by_role("textbox", name="Search")).to_be_visible()


@pytest.mark.tc_id("SSA-OFFICE-001")
def test_find_social_security_office(content) -> None:
    content.open("/locator")
    expect(content.page_heading("Find an office")).to_be_visible()
    expect(content.main()).to_be_visible()


@pytest.mark.tc_id("SSA-PUB-001")
def test_publications_navigation(content) -> None:
    content.open("/pubs")
    expect(content.page_heading("Publications")).to_be_visible()
    expect(content.main()).to_be_visible()


@pytest.mark.accessibility
@pytest.mark.tc_id("SSA-RESP-001")
def test_responsive_navigation_and_accessibility(page, home) -> None:
    page.set_viewport_size({"width": 390, "height": 844})
    home.open()
    expect(home.home_heading()).to_be_visible()
    expect(page.get_by_role("button", name="Menu")).to_be_visible()
    expect(page.get_by_role("link", name="Skip to main content")).to_be_visible()
