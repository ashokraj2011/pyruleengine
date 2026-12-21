# @clause:CONERT-PYHTON:REQ-001 Coordinates Python rule behavior
# @clause:CONERT-PYHTON:REQ-002 Adapts Java rule service behavior to Python
import uuid
from typing import Any

from ruleengine.evaluator import RuleEvaluator, RuleValidator
from ruleengine.models import (
    BatchEvaluationRequest,
    BatchEvaluationResponse,
    EvaluationRequest,
    EvaluationResponse,
    RuleDefinition,
    RuleNotFoundException,
    RuleValidationException,
    SavedRuleEvaluationRequest,
    ValidationResult,
)
from ruleengine.repository import InMemoryRuleRepository


class RuleService:
    def __init__(self) -> None:
        self.repository = InMemoryRuleRepository()
        self.evaluator = RuleEvaluator()
        self.validator = RuleValidator()

    def evaluate_ad_hoc(self, request: EvaluationRequest) -> EvaluationResponse:
        return self.evaluator.evaluate(request.rule, request.data, request.includeTrace)

    def evaluate_batch(self, request: BatchEvaluationRequest) -> BatchEvaluationResponse:
        for rule in request.rules:
            validation = self.validator.validate(rule)
            if not validation.valid:
                raise RuleValidationException(validation.errors)
        return self.evaluator.evaluate_batch(
            request.rules,
            request.data,
            request.stopOnFirstMatch,
            request.includeTrace,
        )

    def validate_rule(self, rule: RuleDefinition) -> ValidationResult:
        return self.validator.validate(rule)

    def create_rule(self, rule: RuleDefinition) -> RuleDefinition:
        validation = self.validator.validate(rule)
        if not validation.valid:
            raise RuleValidationException(validation.errors)
        if not rule.id:
            rule.id = str(uuid.uuid4())
        return self.repository.save(rule)

    def list_rules(self) -> list[RuleDefinition]:
        return self.repository.find_all_sorted()

    def get_rule(self, rule_id: str) -> RuleDefinition:
        rule = self.repository.find_by_id(rule_id)
        if rule is None:
            raise RuleNotFoundException(rule_id)
        return rule

    def update_rule(self, rule_id: str, rule: RuleDefinition) -> RuleDefinition:
        if self.repository.find_by_id(rule_id) is None:
            raise RuleNotFoundException(rule_id)
        validation = self.validator.validate(rule)
        if not validation.valid:
            raise RuleValidationException(validation.errors)
        rule.id = rule_id
        return self.repository.save(rule)

    def delete_rule(self, rule_id: str) -> None:
        if not self.repository.delete(rule_id):
            raise RuleNotFoundException(rule_id)

    def evaluate_stored(self, rule_id: str, request: SavedRuleEvaluationRequest) -> EvaluationResponse:
        rule = self.get_rule(rule_id)
        return self.evaluator.evaluate(rule, request.data, request.includeTrace)

    def evaluate_all_stored(self, request: SavedRuleEvaluationRequest) -> BatchEvaluationResponse:
        rules = self.repository.find_all_sorted()
        return self.evaluator.evaluate_batch(rules, request.data, False, request.includeTrace)
