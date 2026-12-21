# @clause:CONERT-PYHTON:REQ-001 Implements the Java rule behavior in Python
# @clause:CONERT-PYHTON:REQ-003 Adapts Java constructs to Python without losing observable outcomes
# @clause:CONERT-PYHTON:BEH-001 Provides the core package parity boundary
import re
import time
from collections.abc import Collection, Mapping
from decimal import Decimal, InvalidOperation
from typing import Any

from ruleengine.models import (
    BatchEvaluationResponse,
    ConditionNode,
    EvaluationResponse,
    RuleDefinition,
    RuleValidationException,
    ValidationResult,
)


class ValueComparator:
    @staticmethod
    def are_equal(actual: Any, expected: Any, case_sensitive: bool) -> bool:
        if isinstance(actual, str) and isinstance(expected, str) and not case_sensitive:
            return actual.lower() == expected.lower()
        return actual == expected

    @staticmethod
    def compare(actual: Any, expected: Any, case_sensitive: bool) -> int | None:
        if isinstance(actual, (int, float, Decimal)) and isinstance(expected, (int, float, Decimal)):
            try:
                left = Decimal(str(actual))
                right = Decimal(str(expected))
                return (left > right) - (left < right)
            except InvalidOperation:
                return None
        if isinstance(actual, str) and isinstance(expected, str):
            left = actual if case_sensitive else actual.lower()
            right = expected if case_sensitive else expected.lower()
            return (left > right) - (left < right)
        return None

    @staticmethod
    def is_empty(value: Any) -> bool:
        return value is None or value == "" or value == [] or value == {}

    @staticmethod
    def size_of(value: Any) -> int | None:
        if isinstance(value, (str, Collection)):
            return len(value)
        return None


def resolve_field(data: Mapping[str, Any], path: str) -> tuple[bool, Any]:
    if not path:
        return False, None
    current: Any = data
    parts = path.split(".")
    for index, part in enumerate(parts):
        wildcard = "[*]" in part
        key = part.replace("[*]", "")
        if wildcard:
            if not isinstance(current, Mapping) or key not in current:
                return False, None
            current = current[key]
            if not isinstance(current, Collection) or isinstance(current, (str, bytes)):
                return False, None
            remainder = ".".join(parts[index + 1:])
            values = []
            for item in current:
                found, value = resolve_field(item if isinstance(item, Mapping) else {}, remainder)
                if found:
                    values.append(value)
            return bool(values), values
        if not isinstance(current, Mapping) or key not in current:
            return False, None
        current = current[key]
    return True, current


def resolve_template(value: Any, data: Mapping[str, Any]) -> Any:
    if isinstance(value, str):
        pattern = r"\$\{([^}]+)\}"
        return re.sub(pattern, lambda match: str(resolve_field(data, match.group(1))[1]), value)
    if isinstance(value, Mapping):
        return {key: resolve_template(child, data) for key, child in value.items()}
    if isinstance(value, list):
        return [resolve_template(child, data) for child in value]
    return value


class RuleValidator:
    def validate(self, rule: RuleDefinition) -> ValidationResult:
        errors: list[str] = []
        if not rule.name:
            errors.append("Rule name is required")
        if rule.condition is None:
            errors.append("Rule condition is required")
        else:
            errors.extend(self._validate_node(rule.condition))
        return ValidationResult(valid=not errors, errors=errors)

    def _validate_node(self, node: ConditionNode) -> list[str]:
        if node.is_logical():
            logic = (node.logic or "").upper()
            if logic not in {"ALL", "ANY", "NOT"}:
                return [f"Unknown logic: {node.logic}"]
            if logic == "NOT" and node.condition is None and not node.conditions:
                return ["NOT requires one condition"]
            if logic != "NOT" and not node.conditions:
                return [f"{logic} requires conditions"]
            children = node.conditions if node.conditions else ([node.condition] if node.condition else [])
            result = []
            for child in children:
                result.extend(self._validate_node(child))
            return result
        if not node.field:
            return ["Condition field is required"]
        if not node.operator:
            return ["Condition operator is required"]
        if node.operator.upper() == "BETWEEN":
            if not isinstance(node.value, list) or len(node.value) != 2:
                return ["BETWEEN requires a 2-element list"]
        return []


class RuleEvaluator:
    def __init__(self) -> None:
        self.comparator = ValueComparator()
        self.validator = RuleValidator()

    def evaluate(self, rule: RuleDefinition, data: dict[str, Any] | None = None, include_trace: bool = False) -> EvaluationResponse:
        start = time.perf_counter()
        validation = self.validator.validate(rule)
        if not validation.valid:
            raise RuleValidationException(validation.errors)
        safe_data = data or {}
        if not rule.enabled:
            return EvaluationResponse(
                id=rule.id,
                ruleName=rule.name,
                priority=rule.priority,
                evaluated=False,
                matched=False,
                output=None,
                elapsedMs=(time.perf_counter() - start) * 1000,
                trace={"logic": None, "matched": False, "reason": "Rule is disabled; skipped evaluation"} if include_trace else None,
            )
        trace = self.evaluate_node(rule.condition, safe_data)
        matched = trace["matched"]
        template = rule.onMatch if matched else rule.onNoMatch
        output = resolve_template(template or {}, safe_data)
        return EvaluationResponse(
            id=rule.id,
            ruleName=rule.name,
            priority=rule.priority,
            evaluated=True,
            matched=matched,
            output=output,
            elapsedMs=(time.perf_counter() - start) * 1000,
            trace=trace if include_trace else None,
        )

    def evaluate_node(self, node: ConditionNode, data: dict[str, Any]) -> dict[str, Any]:
        if node.is_logical():
            logic = (node.logic or "").upper()
            if logic == "NOT":
                child = node.condition or (node.conditions[0] if node.conditions else None)
                if child is None:
                    return {"logic": "NOT", "matched": False, "reason": "NOT has no condition"}
                inner = self.evaluate_node(child, data)
                return {"logic": "NOT", "matched": not inner["matched"], "reason": "Negated inner condition", "children": [inner]}
            children = [self.evaluate_node(child, data) for child in node.conditions]
            matched = all(child["matched"] for child in children) if logic == "ALL" else any(child["matched"] for child in children)
            reason = "All conditions matched" if matched and logic == "ALL" else "Logical condition evaluated"
            return {"logic": logic, "matched": matched, "reason": reason, "children": children}
        return self._evaluate_leaf(node, data)

    def _evaluate_leaf(self, node: ConditionNode, data: dict[str, Any]) -> dict[str, Any]:
        exists, actual = resolve_field(data, node.field or "")
        operator = (node.operator or "").upper()
        expected = node.value
        if node.value_field:
            expected_exists, expected = resolve_field(data, node.value_field)
            if not expected_exists:
                expected = None
        case_sensitive = node.case_sensitive if node.case_sensitive is not None else True

        matched, reason = self._evaluate_operator(
            operator, exists, actual, expected, case_sensitive
        )
        return {
            "field": node.field,
            "operator": operator,
            "exists": exists,
            "actual": actual if exists else None,
            "matched": matched,
            "reason": reason,
        }

    def _evaluate_operator(
        self,
        operator: str,
        exists: bool,
        actual: Any,
        expected: Any,
        case_sensitive: bool,
    ) -> tuple[bool, str]:
        if operator in {"EXISTS", "NOT_EXISTS", "IS_NULL", "IS_NOT_NULL", "IS_EMPTY", "IS_NOT_EMPTY"}:
            return self._evaluate_presence(operator, exists, actual)
        if operator in {"EQUALS", "NOT_EQUALS"}:
            return self._evaluate_equality(operator, exists, actual, expected, case_sensitive)
        if operator in {"GT", "GTE", "GREATER_THAN", "GREATER_THAN_OR_EQUALS", "LT", "LTE", "LESS_THAN", "LESS_THAN_OR_EQUALS"}:
            return self._evaluate_ordered(operator, exists, actual, expected, case_sensitive)
        if operator == "BETWEEN":
            return self._evaluate_between(exists, actual, expected, case_sensitive)
        if operator in {"CONTAINS", "NOT_CONTAINS"}:
            return self._evaluate_contains(operator, actual, expected, case_sensitive)
        if operator in {"STARTS_WITH", "ENDS_WITH"}:
            return self._evaluate_affix(operator, actual, expected, case_sensitive)
        if operator == "MATCHES_REGEX":
            return self._evaluate_regex(exists, actual, expected, case_sensitive)
        if operator in {"IN", "NOT_IN"}:
            return self._evaluate_membership(operator, actual, expected, case_sensitive)
        if operator in {"CONTAINS_ALL", "CONTAINS_ANY"}:
            return self._evaluate_collection_overlap(operator, actual, expected, case_sensitive)
        if operator in {"SIZE_EQUALS", "SIZE_GREATER_THAN", "SIZE_LESS_THAN"}:
            return self._evaluate_size(operator, exists, actual, expected)
        return False, f"Unknown operator: {operator}"

    def _evaluate_presence(self, operator: str, exists: bool, actual: Any) -> tuple[bool, str]:
        if operator == "EXISTS":
            return exists, "Field exists" if exists else "Field does not exist"
        if operator == "NOT_EXISTS":
            return not exists, "Field does not exist" if not exists else "Field exists"
        if operator == "IS_NULL":
            matched = not exists or actual is None
            return matched, "Field is null or missing" if matched else "Field has non-null value"
        if operator == "IS_NOT_NULL":
            matched = exists and actual is not None
            return matched, "Field is non-null" if matched else "Field is null or missing"
        if operator == "IS_EMPTY":
            matched = not exists or self.comparator.is_empty(actual)
            return matched, "Field is empty" if matched else "Field is not empty"
        matched = exists and not self.comparator.is_empty(actual)
        return matched, "Field is not empty" if matched else "Field is empty or missing"

    def _evaluate_equality(
        self, operator: str, exists: bool, actual: Any, expected: Any, case_sensitive: bool
    ) -> tuple[bool, str]:
        equal = exists and self.comparator.are_equal(actual, expected, case_sensitive)
        matched = equal if operator == "EQUALS" else not exists or not equal
        return matched, "Values are equal" if equal else "Values are not equal"

    def _evaluate_ordered(
        self, operator: str, exists: bool, actual: Any, expected: Any, case_sensitive: bool
    ) -> tuple[bool, str]:
        comparison = self.comparator.compare(actual, expected, case_sensitive) if exists else None
        predicates = {
            "GT": lambda value: value > 0,
            "GREATER_THAN": lambda value: value > 0,
            "GTE": lambda value: value >= 0,
            "GREATER_THAN_OR_EQUALS": lambda value: value >= 0,
            "LT": lambda value: value < 0,
            "LESS_THAN": lambda value: value < 0,
            "LTE": lambda value: value <= 0,
            "LESS_THAN_OR_EQUALS": lambda value: value <= 0,
        }
        return comparison is not None and predicates[operator](comparison), "Ordered comparison evaluated"

    def _evaluate_between(
        self, exists: bool, actual: Any, expected: Any, case_sensitive: bool
    ) -> tuple[bool, str]:
        matched = False
        if exists and isinstance(expected, list) and len(expected) == 2:
            lower = self.comparator.compare(actual, expected[0], case_sensitive)
            upper = self.comparator.compare(actual, expected[1], case_sensitive)
            matched = lower is not None and upper is not None and lower >= 0 and upper <= 0
        return matched, "BETWEEN evaluated"

    def _evaluate_contains(
        self, operator: str, actual: Any, expected: Any, case_sensitive: bool
    ) -> tuple[bool, str]:
        if isinstance(actual, Collection) and not isinstance(actual, (str, bytes)):
            contains = any(self.comparator.are_equal(item, expected, case_sensitive) for item in actual)
        elif isinstance(actual, str) and expected is not None:
            left = actual if case_sensitive else actual.lower()
            right = str(expected) if case_sensitive else str(expected).lower()
            contains = right in left
        else:
            contains = False
        return (not contains if operator == "NOT_CONTAINS" else contains), "CONTAINS evaluated"

    def _evaluate_affix(
        self, operator: str, actual: Any, expected: Any, case_sensitive: bool
    ) -> tuple[bool, str]:
        matched = False
        if isinstance(actual, str) and expected is not None:
            left = actual if case_sensitive else actual.lower()
            right = str(expected) if case_sensitive else str(expected).lower()
            matched = left.startswith(right) if operator == "STARTS_WITH" else left.endswith(right)
        return matched, "String affix evaluated"

    def _evaluate_regex(
        self, exists: bool, actual: Any, expected: Any, case_sensitive: bool
    ) -> tuple[bool, str]:
        matched = False
        if exists and isinstance(actual, (str, int, float)) and isinstance(expected, str):
            flags = 0 if case_sensitive else re.IGNORECASE
            matched = re.fullmatch(expected, str(actual), flags) is not None
        return matched, "Regex evaluated"

    def _evaluate_membership(
        self, operator: str, actual: Any, expected: Any, case_sensitive: bool
    ) -> tuple[bool, str]:
        found = False
        if isinstance(expected, list):
            found = any(self.comparator.are_equal(actual, item, case_sensitive) for item in expected)
        return (not found if operator == "NOT_IN" else found), "Membership evaluated"

    def _evaluate_collection_overlap(
        self, operator: str, actual: Any, expected: Any, case_sensitive: bool
    ) -> tuple[bool, str]:
        matched = False
        if isinstance(actual, Collection) and not isinstance(actual, (str, bytes)) and isinstance(expected, list):
            checks = [any(self.comparator.are_equal(item, exp, case_sensitive) for item in actual) for exp in expected]
            matched = all(checks) if operator == "CONTAINS_ALL" else any(checks)
        return matched, "Collection overlap evaluated"

    def _evaluate_size(
        self, operator: str, exists: bool, actual: Any, expected: Any
    ) -> tuple[bool, str]:
        size = self.comparator.size_of(actual) if exists else None
        try:
            wanted = int(expected)
        except (TypeError, ValueError):
            return False, "Size evaluated"
        if operator == "SIZE_EQUALS":
            matched = size == wanted
        elif operator == "SIZE_GREATER_THAN":
            matched = size is not None and size > wanted
        else:
            matched = size is not None and size < wanted
        return matched, "Size evaluated"

    def evaluate_batch(
        self,
        rules: list[RuleDefinition],
        data: dict[str, Any] | None = None,
        stop_on_first_match: bool = False,
        include_trace: bool = False,
    ) -> BatchEvaluationResponse:
        start = time.perf_counter()
        sorted_rules = sorted(rules, key=lambda rule: rule.priority, reverse=True)
        results = []
        matched_names = []
        for rule in sorted_rules:
            result = self.evaluate(rule, data, include_trace)
            results.append(result)
            if result.matched:
                matched_names.append(result.ruleName)
                if stop_on_first_match:
                    break
        return BatchEvaluationResponse(
            count=len(results),
            matchedCount=len(matched_names),
            matchedRuleNames=matched_names,
            results=results,
            elapsedMs=(time.perf_counter() - start) * 1000,
        )
