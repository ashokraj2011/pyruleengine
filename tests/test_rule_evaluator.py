# @ac:CONERT-PYHTON:AC-001
from ruleengine.evaluator import RuleEvaluator, ValueComparator
from ruleengine.models import ConditionNode, RuleDefinition


def test_nested_rule_and_output():
    rule = RuleDefinition(
        name="adult-vip",
        condition=ConditionNode(
            logic="ALL",
            conditions=[
                ConditionNode(field="customer.age", operator="GTE", value=18),
                ConditionNode(field="customer.tier", operator="IN", value=["gold", "platinum"]),
                ConditionNode(
                    logic="NOT",
                    condition=ConditionNode(field="customer.blocked", operator="EQUALS", value=True),
                ),
            ],
        ),
        onMatch={"message": "Hi ${customer.name}", "discount": 10},
    )
    response = RuleEvaluator().evaluate(rule, {"customer": {"name": "Asha", "age": 30, "tier": "gold", "blocked": False}})
    assert response.matched is True
    assert response.output == {"message": "Hi Asha", "discount": 10}


def test_no_match_output():
    rule = RuleDefinition(
        name="r",
        condition=ConditionNode(field="amount", operator="BETWEEN", value=[10, 20]),
        onNoMatch={"result": "rejected"},
    )
    response = RuleEvaluator().evaluate(rule, {"amount": 99})
    assert response.matched is False
    assert response.output == {"result": "rejected"}


def test_wildcard_and_contains():
    rule = RuleDefinition(
        name="r",
        condition=ConditionNode(field="order.items[*].sku", operator="CONTAINS", value="B2"),
    )
    response = RuleEvaluator().evaluate(rule, {"order": {"items": [{"sku": "A1"}, {"sku": "B2"}]}})
    assert response.matched is True


def test_invalid_rule():
    from ruleengine.models import RuleValidationException

    rule = RuleDefinition(
        name="bad",
        condition=ConditionNode(field="x", operator="BETWEEN", value=5),
    )
    try:
        RuleEvaluator().evaluate(rule, {})
    except RuleValidationException as exc:
        assert "BETWEEN requires a 2-element list" in exc.errors
    else:
        raise AssertionError("Invalid rule was accepted")


# @ac:CONERT-PYHTON:REQ-004
def test_comparator_property_200_runs():
    comparator = ValueComparator()
    samples = [0, -0, 1, -1, 2, -2, 100, -100, 10000, -10000, "", "å"]
    for index in range(200):
        left = samples[index % len(samples)]
        right = samples[(index * 7) % len(samples)]
        result = comparator.compare(left, right, True)
        if result is not None:
            assert result in (-1, 0, 1)
