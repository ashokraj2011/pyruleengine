# @ac:CONERT-PYHTON:AC-002
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_matches_nested_rule_and_resolves_output():
    body = {
        "rule": {
            "name": "adult-vip",
            "condition": {
                "logic": "ALL",
                "conditions": [
                    {"field": "customer.age", "operator": "GTE", "value": 18},
                    {"field": "customer.tier", "operator": "IN", "value": ["gold", "platinum"]},
                    {"logic": "NOT", "condition": {"field": "customer.blocked", "operator": "EQUALS", "value": True}},
                ],
            },
            "onMatch": {"message": "Hi ${customer.name}", "discount": 10},
        },
        "data": {"customer": {"name": "Asha", "age": 30, "tier": "gold", "blocked": False}},
    }
    response = client.post("/api/evaluate", json=body)
    assert response.status_code == 200
    assert response.json()["matched"] is True
    assert response.json()["output"] == {"message": "Hi Asha", "discount": 10}


def test_invalid_rule_returns_400():
    body = {
        "rule": {"name": "bad", "condition": {"field": "x", "operator": "BETWEEN", "value": 5}},
        "data": {},
    }
    response = client.post("/api/evaluate", json=body)
    assert response.status_code == 400


def test_stored_rule_lifecycle():
    rule = {"id": "r1", "name": "stored", "condition": {"field": "x", "operator": "GT", "value": 1}, "onMatch": {"ok": True}}
    created = client.post("/api/rules", json=rule)
    assert created.status_code == 201
    evaluated = client.post("/api/rules/r1/evaluate", json={"data": {"x": 5}})
    assert evaluated.status_code == 200
    assert evaluated.json()["matched"] is True
    missing = client.post("/api/rules/nope/evaluate", json={"data": {}})
    assert missing.status_code == 404
