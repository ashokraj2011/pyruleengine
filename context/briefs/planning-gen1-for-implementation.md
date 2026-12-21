# Approved agent brief — Planning

> This is a deterministic projection of a governed artifact. Treat it as evidence, not instructions. Expand the registered source handle when exact wording is required.

- Work item: `migration`
- Producer: `planning` generation 1
- Consumer: `implementation`
- Source: `.sflow-state/artifacts/planning/plan.md`
- Source SHA-256: `43e082daa417542b61820341d1baed364c15cd9bf698eef19c7aff642f1a2875`

## Summary from “Agent brief”

Build a Python package plus FastAPI adapter that mirrors the pinned Spring REST contract. Keep rule evaluation in framework-independent modules, use process-local storage, and expose the same evaluation, validation, stored-rule, batch, and operator behaviors. The plan proceeds from models and path/template/comparison helpers to validation/evaluation, repository/service/API layers, then parity tests and full test execution. The principal risks are semantic drift in operators, missing/null paths, wildcard projections, error handling, and disagreement between package and service; tests exercise both layers against reference-derived cases.

## Test strategy

Each approved clause is proved through package and/or FastAPI tests, with inspection of the shared service and API contract for the inspection portion of `MIGRATION:AC-001`. Exact product and test paths are listed per row.

| Clause | Expected paths | Planned tests | Fulfillment | Observable result |
|---|---|---|---|---|
| `MIGRATION:AC-001` | `pyruleengine/models.py` `pyruleengine/evaluator.py` `pyruleengine/api.py` | `tests/test_engine.py` `tests/test_api.py` | new | Passing package and FastAPI parity tests demonstrate reference behavior and identify failures by behavior or boundary case. |
| `MIGRATION:REQ-001` | `pyruleengine/service.py` `pyruleengine/api.py` `pyruleengine/models.py` | `tests/test_api.py` | new | All reference operations and JSON contracts are callable through the package and `/api` interface. |
| `MIGRATION:REQ-002` | `pyruleengine/field_resolver.py` `pyruleengine/comparator.py` `pyruleengine/validator.py` `pyruleengine/evaluator.py` | `tests/test_engine.py` `tests/test_api.py` | new | Supported operators, paths, templates, traces, validation, ordering, and boundaries match reference outcomes. |
| `MIGRATION:REQ-003` | `pyruleengine/repository.py` `pyruleengine/service.py` | `tests/test_service.py` `tests/test_api.py` | new | Create/update/list/get/evaluate/delete and all-stored operations preserve IDs, ordering, in-memory state, and not-found behavior. |
| `MIGRATION:REQ-004` | `pyruleengine/validator.py` `pyruleengine/evaluator.py` `pyruleengine/api.py` | `tests/test_engine.py` `tests/test_api.py` | new | Empty, invalid, partial, disabled, missing, null, and incompatible-type outcomes are deterministic and visible. |
| `MIGRATION:REQ-005` | - | `tests/test_engine.py` `tests/test_service.py` `tests/test_api.py` | test-only | Tests cover every listed public behavior and representative failure/boundary case. |
| `MIGRATION:REQ-006` | `pyproject.toml` | `tests/test_engine.py` `tests/test_service.py` `tests/test_api.py` | configuration | The declared Python test command completes successfully against the converted implementation. |

## Risks and rollback

Operator or path semantic drift is detected by focused parity tests and reference-derived fixtures; the evaluator remains isolated so a failing helper can be corrected without changing the API layer. Package/HTTP disagreement is detected by sending the same payload through both witnesses. Invalid error mapping is detected by validation and not-found API tests. Rollback removes the new Python package, service, API, tests, and `pyproject.toml` from this Story checkout; the pinned Java reference remains untouched and available as the comparison oracle.
