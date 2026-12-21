# @clause:CONERT-PYHTON:IFC-001 Exposes the converted engine through FastAPI
# @clause:CONERT-PYHTON:BEH-001 Preserves Java-compatible API behavior
from fastapi import FastAPI, HTTPException, Response, status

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
from ruleengine.service import RuleService

app = FastAPI(title="Python Rule Engine", version="0.1.0")
service = RuleService()


@app.exception_handler(RuleValidationException)
async def validation_exception_handler(_, exc: RuleValidationException):
    raise HTTPException(status_code=400, detail={"errors": exc.errors})


@app.exception_handler(RuleNotFoundException)
async def not_found_exception_handler(_, exc: RuleNotFoundException):
    raise HTTPException(status_code=404, detail=str(exc))


@app.post("/api/evaluate", response_model=EvaluationResponse)
def evaluate(request: EvaluationRequest):
    try:
        return service.evaluate_ad_hoc(request)
    except RuleValidationException as exc:
        raise HTTPException(status_code=400, detail={"errors": exc.errors})


@app.post("/api/evaluate/batch", response_model=BatchEvaluationResponse)
def evaluate_batch(request: BatchEvaluationRequest):
    try:
        return service.evaluate_batch(request)
    except RuleValidationException as exc:
        raise HTTPException(status_code=400, detail={"errors": exc.errors})


@app.post("/api/rules/validate", response_model=ValidationResult)
def validate(rule: RuleDefinition):
    return service.validate_rule(rule)


@app.post("/api/rules", response_model=RuleDefinition, status_code=status.HTTP_201_CREATED)
def create_rule(rule: RuleDefinition):
    try:
        return service.create_rule(rule)
    except RuleValidationException as exc:
        raise HTTPException(status_code=400, detail={"errors": exc.errors})


@app.get("/api/rules", response_model=list[RuleDefinition])
def list_rules():
    return service.list_rules()


@app.get("/api/rules/{rule_id}", response_model=RuleDefinition)
def get_rule(rule_id: str):
    try:
        return service.get_rule(rule_id)
    except RuleNotFoundException as exc:
        raise HTTPException(status_code=404, detail=str(exc))


@app.put("/api/rules/{rule_id}", response_model=RuleDefinition)
def update_rule(rule_id: str, rule: RuleDefinition):
    try:
        return service.update_rule(rule_id, rule)
    except RuleNotFoundException as exc:
        raise HTTPException(status_code=404, detail=str(exc))
    except RuleValidationException as exc:
        raise HTTPException(status_code=400, detail={"errors": exc.errors})


@app.delete("/api/rules/{rule_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_rule(rule_id: str):
    try:
        service.delete_rule(rule_id)
    except RuleNotFoundException as exc:
        raise HTTPException(status_code=404, detail=str(exc))
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@app.post("/api/rules/{rule_id}/evaluate", response_model=EvaluationResponse)
def evaluate_stored(rule_id: str, request: SavedRuleEvaluationRequest):
    try:
        return service.evaluate_stored(rule_id, request)
    except RuleNotFoundException as exc:
        raise HTTPException(status_code=404, detail=str(exc))


@app.post("/api/rules/evaluate", response_model=BatchEvaluationResponse)
def evaluate_all_stored(request: SavedRuleEvaluationRequest):
    return service.evaluate_all_stored(request)


@app.get("/api/operators")
def operators():
    return [
        {"name": "EQUALS", "aliases": ["EQ"], "requiresValue": True},
        {"name": "GTE", "aliases": ["GREATER_THAN_OR_EQUALS"], "requiresValue": True},
        {"name": "BETWEEN", "aliases": [], "requiresValue": True},
        {"name": "IN", "aliases": [], "requiresValue": True},
        {"name": "CONTAINS", "aliases": [], "requiresValue": True},
    ]
