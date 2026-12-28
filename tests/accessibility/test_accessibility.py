from pathlib import Path

import allure
import pytest
from playwright.sync_api import expect

from ssa_qa_framework.pages.home_page import HomePage

pytestmark = [pytest.mark.accessibility, pytest.mark.ui]


@allure.id("SSA-A11Y-001")
def test_homepage_has_no_serious_or_critical_axe_violations(page) -> None:
    axe_path = Path("node_modules/axe-core/axe.min.js")
    assert axe_path.exists(), "Run npm install to install axe-core"

    home = HomePage(page)
    home.open()
    expect(home.home_heading()).to_be_visible()
    page.add_script_tag(path=str(axe_path))
    result = page.evaluate(
        """
        async () => {
          const result = await axe.run(document, {
            runOnly: { type: "tag", values: ["wcag2a", "wcag2aa", "wcag22aa"] }
          });
          return result.violations.map((violation) => ({
            id: violation.id,
            impact: violation.impact,
            help: violation.help,
            nodes: violation.nodes.map((node) => node.target)
          }));
        }
        """
    )
    violations = [
        violation
        for violation in result
        if violation["impact"] in {"serious", "critical"}
    ]
    assert not violations, f"Serious/critical accessibility violations: {violations}"
