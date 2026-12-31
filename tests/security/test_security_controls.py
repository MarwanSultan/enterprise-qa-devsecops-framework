import pytest

from ssa_qa_framework.api_client import APIClient

pytestmark = [pytest.mark.security, pytest.mark.integration]


@pytest.mark.tc_id("SEC-CTRL-001")
def test_controlled_api_does_not_expose_powered_by_header(
    api_client: APIClient,
) -> None:
    response = api_client.get("/health")
    assert response.ok
    assert "x-powered-by" not in response.headers


@pytest.mark.tc_id("SEC-CTRL-002")
def test_controlled_api_does_not_leak_stack_trace(api_client: APIClient) -> None:
    response = api_client.post(
        "/items",
        data="{invalid",
        headers={"Content-Type": "application/json"},
    )
    assert response.status == 400
    assert "traceback" not in response.text().lower()
