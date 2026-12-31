import json
from pathlib import Path

import pytest
from playwright.sync_api import expect

pytestmark = [pytest.mark.accessibility, pytest.mark.ui]

KNOWN_EXTERNAL_VIOLATIONS = {
    "aria-hidden-focus": {
        "owner": "SSA.gov",
        "scope": "Slick carousel",
        "rationale": (
            "The public SSA.gov carousel renders focusable descendants inside "
            "aria-hidden carousel clones."
        ),
    }
}


def is_known_external_violation(violation: dict) -> bool:
    if violation["id"] not in KNOWN_EXTERNAL_VIOLATIONS:
        return False

    return all(
        isinstance(node, list) and len(node) == 1 and "data-slick-index=" in node[0]
        for node in violation["nodes"]
    )


@pytest.mark.tc_id("SSA-A11Y-001")
def test_homepage_has_no_serious_or_critical_axe_violations(
    page, home, rp_logger
) -> None:
    """Report unexpected serious axe findings and identify known SSA issues."""
    axe_path = Path("node_modules/axe-core/axe.min.js")
    assert axe_path.exists(), "Run npm install to install axe-core"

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
    unexpected = [
        violation
        for violation in violations
        if not is_known_external_violation(violation)
    ]
    known = [
        violation for violation in violations if is_known_external_violation(violation)
    ]

    if known:
        rp_logger.info(
            "Documented external accessibility findings",
            attachment={
                "name": "Documented external accessibility findings",
                "data": json.dumps(
                    [
                        {
                            **violation,
                            "classification": "documented-external",
                            **KNOWN_EXTERNAL_VIOLATIONS[violation["id"]],
                        }
                        for violation in known
                    ],
                    indent=2,
                ).encode(),
                "mime": "application/json",
            },
        )

    assert not unexpected, (
        f"Unexpected serious/critical accessibility violations: {unexpected}"
    )
