# @clause:CONERT-PYHTON:REQ-001 Stores converted rules in memory
from ruleengine.models import RuleDefinition


class InMemoryRuleRepository:
    def __init__(self) -> None:
        self._rules: dict[str, RuleDefinition] = {}

    def save(self, rule: RuleDefinition) -> RuleDefinition:
        if rule.id is None:
            raise ValueError("Rule id is required")
        self._rules[rule.id] = rule
        return rule

    def find_by_id(self, rule_id: str) -> RuleDefinition | None:
        return self._rules.get(rule_id)

    def find_all_sorted(self) -> list[RuleDefinition]:
        return sorted(self._rules.values(), key=lambda rule: rule.priority, reverse=True)

    def delete(self, rule_id: str) -> bool:
        return self._rules.pop(rule_id, None) is not None
