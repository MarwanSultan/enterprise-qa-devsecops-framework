import pytest
from pydantic import ValidationError

from ssa_qa_framework.api_client import APIClient
from ssa_qa_framework.models import Item, ItemCreate

pytestmark = [pytest.mark.api, pytest.mark.integration]


@pytest.mark.tc_id("API-GET-001")
def test_get_health(api_client: APIClient) -> None:
    response = api_client.get("/health")
    assert response.ok
    assert response.json() == {"status": "ok"}
    assert response.headers["content-type"] == "application/json"


@pytest.mark.tc_id("API-GET-002")
def test_get_items_validates_contract(api_client: APIClient) -> None:
    response = api_client.get("/items")
    assert response.ok
    items = [Item.model_validate(item) for item in response.json()]
    assert [item.id for item in items] == [1, 2]


@pytest.mark.tc_id("API-POST-001")
def test_post_creates_item(api_client: APIClient) -> None:
    payload = ItemCreate(name="created", quantity=3)
    response = api_client.post("/items", data=payload.model_dump())
    assert response.status == 201
    assert Item.model_validate(response.json()).name == "created"


@pytest.mark.tc_id("API-PUT-001")
def test_put_replaces_item(api_client: APIClient) -> None:
    response = api_client.put(
        "/items/1",
        data={"name": "replaced", "quantity": 10},
    )
    assert response.ok
    assert response.json()["name"] == "replaced"


@pytest.mark.tc_id("API-PATCH-001")
def test_patch_updates_item(api_client: APIClient) -> None:
    response = api_client.patch("/items/2", data={"quantity": 20})
    assert response.ok
    assert response.json()["quantity"] == 20


@pytest.mark.tc_id("API-DELETE-001")
def test_delete_removes_item(api_client: APIClient) -> None:
    created = api_client.post(
        "/items",
        data={"name": "delete-me", "quantity": 1},
    )
    item_id = created.json()["id"]
    deleted = api_client.delete(f"/items/{item_id}")
    assert deleted.status == 204
    assert api_client.get(f"/items/{item_id}").status == 404


@pytest.mark.negative
@pytest.mark.tc_id("API-NEG-001")
def test_missing_resource_returns_not_found(api_client: APIClient) -> None:
    response = api_client.get("/items/999999")
    assert response.status == 404
    assert response.json() == {"detail": "not found"}


@pytest.mark.negative
@pytest.mark.tc_id("API-NEG-002")
def test_invalid_payload_returns_validation_error(api_client: APIClient) -> None:
    response = api_client.post(
        "/items",
        data={"name": "", "quantity": -1},
    )
    assert response.status == 422
    assert "detail" in response.json()


@pytest.mark.negative
@pytest.mark.tc_id("API-NEG-003")
def test_invalid_json_returns_safe_error(api_client: APIClient) -> None:
    response = api_client.post(
        "/items",
        data="{invalid",
        headers={"Content-Type": "application/json"},
    )
    assert response.status == 400
    assert response.json() == {"detail": "invalid JSON"}


@pytest.mark.boundary
@pytest.mark.tc_id("API-BND-001")
@pytest.mark.parametrize(
    ("name", "quantity"),
    [
        ("x", 0),
        ("x" * 100, 1000),
    ],
)
def test_boundary_values_are_accepted(
    api_client: APIClient,
    name: str,
    quantity: int,
) -> None:
    response = api_client.post(
        "/items",
        data={"name": name, "quantity": quantity},
    )
    assert response.status == 201


@pytest.mark.boundary
@pytest.mark.tc_id("API-BND-002")
@pytest.mark.parametrize(
    ("name", "quantity"),
    [
        ("", 1),
        ("x" * 101, 1),
        ("x", -1),
        ("x", 1001),
    ],
)
def test_out_of_range_values_are_rejected(
    api_client: APIClient,
    name: str,
    quantity: int,
) -> None:
    response = api_client.post(
        "/items",
        data={"name": name, "quantity": quantity},
    )
    assert response.status == 422


@pytest.mark.tc_id("API-PERF-001")
def test_health_response_time(api_client: APIClient) -> None:
    response, elapsed_ms = api_client.measured_get("/health")
    assert response.ok
    assert elapsed_ms < 1000


@pytest.mark.tc_id("API-CONTRACT-001")
def test_pydantic_contract_rejects_invalid_item() -> None:
    with pytest.raises(ValidationError):
        Item.model_validate({"id": 0, "name": "", "quantity": -1})
