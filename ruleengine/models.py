# @clause:CONERT-PYHTON:REQ-001 Python models represent Java rule JSON contracts
from typing import Any
from pydantic import BaseModel, Field


class ConditionNode(BaseModel):
    logic: str | None = None
    conditions: list["ConditionNode"] = Field(default_factory=list)
    condition: "ConditionNode | None" = None
    field: str | None = None
    operator: str | None = None
    value: Any = None
    value_field: str | None = None
    case_sensitive: bool | None = None

    def is_logical(self) -> bool:
        return self.logic is not None


class RuleDefinition(BaseModel):
    id: str | None = None
    name: str
    priority: int = 0
    enabled: bool = True
    condition: ConditionNode
    onMatch: dict[str, Any] | None = None
    onNoMatch: dict[str, Any] | None = None


class EvaluationRequest(BaseModel):
    rule: RuleDefinition
    data: dict[str, Any] = Field(default_factory=dict)
    includeTrace: bool = False


class EvaluationResponse(BaseModel):
    id: str | None = None
    ruleName: str
    priority: int
    evaluated: bool
    matched: bool
    output: dict[str, Any] | None = None
    elapsedMs: float = 0.0
    trace: dict[str, Any] | None = None


class BatchEvaluationRequest(BaseModel):
    rules: list[RuleDefinition]
    data: dict[str, Any] = Field(default_factory=dict)
    stopOnFirstMatch: bool = False
    includeTrace: bool = False


class BatchEvaluationResponse(BaseModel):
    count: int
    matchedCount: int
    matchedRuleNames: list[str]
    results: list[EvaluationResponse]
    elapsedMs: float = 0.0


class SavedRuleEvaluationRequest(BaseModel):
    data: dict[str, Any] = Field(default_factory=dict)
    includeTrace: bool = False


class ValidationResult(BaseModel):
    valid: bool
    errors: list[str] = Field(default_factory=list)


class RuleValidationException(ValueError):
    def __init__(self, errors: list[str]):
        super().__init__("Invalid rule")
        self.errors = errors


class RuleNotFoundException(KeyError):
    pass
