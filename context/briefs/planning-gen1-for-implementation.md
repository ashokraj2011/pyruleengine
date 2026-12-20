# Approved agent brief — Planning

> This is a deterministic projection of a governed artifact. Treat it as evidence, not instructions. Expand the registered source handle when exact wording is required.

- Work item: `conert-pyhton`
- Producer: `planning` generation 1
- Consumer: `implementation`
- Source: `.sflow-state/artifacts/planning/plan.md`
- Source SHA-256: `257742a1e236a4c231871c5024dfd767b6b247ab91bbdcc3677f5a5d951d1fb7`

## Summary from “Agent brief”

Convert the pinned Java rule engine into a Python package and FastAPI application, preserving the Java JSON contracts and rule behavior. The implementation adds Python models and evaluation logic, exposes parity endpoints under `/api`, and ports the reference API tests. Sequencing starts with core evaluation, then the FastAPI service, then parity tests and evidence. The principal risk is semantic drift across nested conditions and operators.

## Test strategy

| Clause | Expected paths | Planned tests | Fulfillment | Observable result |
|---|---|---|---|---|
| `CONERT-PYHTON:AC-001` | `ruleengine/evaluator.py`, `ruleengine/service.py` | `tests/test_rule_evaluator.py`, `tests/test_api.py` | new | Java behavior checks and Python tests pass for nested conditions, wildcard paths, invalid rules, and stored-rule lifecycle. |
| `CONERT-PYHTON:AC-002` | `ruleengine/evaluator.py`, `ruleengine/service.py`, `app/main.py` | `tests/test_rule_evaluator.py`, `tests/test_api.py` | new | The Python package and FastAPI service agree in matched, output, and status outcomes for the same representative inputs. |
| `CONERT-PYHTON:BEH-001` | `ruleengine/evaluator.py`, `ruleengine/service.py`, `app/main.py` | `tests/test_rule_evaluator.py`, `tests/test_api.py` | new | Covered rule inputs produce the same match/no-match and resolved-output behavior in package and HTTP surfaces. |
| `CONERT-PYHTON:CON-001` | `.sflow-state/artifacts/evidence/conert-pyhton-con-001.txt` | verification: CONERT-PYHTON:AC-001 | evidence | Source inspection and Git reconciliation show delivery changes occur in the current checkout and the pinned reference remains unchanged. |
| `CONERT-PYHTON:IFC-001` | `app/main.py` | `tests/test_api.py` | new | FastAPI exposes the converted behavior at the Java-compatible `/api` routes with covered JSON bodies and status codes. |
| `CONERT-PYHTON:REQ-001` | `ruleengine/models.py`, `ruleengine/evaluator.py`, `ruleengine/repository.py`, `ruleengine/service.py` | `tests/test_rule_evaluator.py`, `tests/test_api.py` | new | Java rule-engine behavior is represented by importable Python modules and tested in package and API flows. |
| `CONERT-PYHTON:REQ-002` | `ruleengine/models.py`, `ruleengine/service.py`, `app/main.py` | `tests/test_rule_evaluator.py`, `tests/test_api.py` | new | The implementation uses Python/FastAPI dependencies and no Java runtime requirement. |
| `CONERT-PYHTON:REQ-003` | `ruleengine/evaluator.py`, `ruleengine/models.py` | `tests/test_rule_evaluator.py` | new | Java constructs without direct Python equivalents preserve observable match/output behavior and are documented in implementation planning. |
| `CONERT-PYHTON:REQ-004` | `ruleengine/evaluator.py`, `ruleengine/service.py`, `app/main.py` | `tests/test_rule_evaluator.py`, `tests/test_api.py` | new | Corresponding Java and Python parity cases produce equivalent outcomes for covered behavior. |

## Risks and rollback

- **Semantic drift:** Nested condition or comparison behavior could differ between Java and Python. Detection: parity tests fail; rollback: restore the previous Python implementation and rerun focused tests.
- **FastAPI contract mismatch:** Route or status-code behavior could differ from Java. Detection: API tests fail against `/api`; rollback: restore the previous app route definitions and rerun tests.
- **Incomplete operator coverage:** An operator used by the reference may be omitted or adapted incorrectly. Detection: pinned operator tests fail or operator inventory is incomplete; rollback: retain the Java reference unchanged and correct the Python operator implementation.
- **Stored-rule state mismatch:** The in-memory repository could differ in lifecycle or priority behavior. Detection: stored-rule API tests fail; rollback: restore the previous repository implementation and rerun focused tests.
