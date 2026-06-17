from onentruder.collection import OneNtruderCollection
from onentruder.planning import OneNtruderPlans


def test_planning_to_dict():
    plan = OneNtruderPlans(
        targets=["https://example.org"],
        test_type="black_box",
        objective="Validar superfície exposta",
    )
    payload = plan.to_dict()
    assert payload["component"] == "1ntruderPlans"


def test_collection_add_host():
    c = OneNtruderCollection()
    c.add_host("10.0.0.10")
    assert c.discovered_hosts == ["10.0.0.10"]
