# Approved agent brief — Planning

> This is a deterministic projection of a governed artifact. Treat it as evidence, not instructions. Expand the registered source handle when exact wording is required.

- Work item: `x-man`
- Producer: `planning` generation 1
- Consumer: `implementation`
- Source: `.sflow-state/artifacts/planning/plan.md`
- Source SHA-256: `c550f900168a3e35e06987a4737ec0ae8b824e2c28f70dd65f0c6f1f40f571bc`

## Summary from “Agent brief”

The checkout contains no application code, dependency manifest, or test harness. Build a new Python service using the human-selected FastAPI framework, a `src/rule_engine` package, Pydantic JSON models, reference-compatible `/api` routes, and an in-memory repository. Preserve API contracts and evaluator semantics from the approved specification and read-only `java-rule` source. Port all existing Java API cases and add focused parity tests for every approved behavior. No implementation or test results exist yet; this is a proposed plan, not delivery evidence.

## Test strategy

Use pytest and FastAPI's HTTPX test client to verify route/status/JSON compatibility and evaluator semantics. Port each existing reference API case. Add focused tests for routes, stored-rule operations, operator metadata, validation, batch priority/ties/early-stop, disabled rules, traces, missing/null values, incompatible types, nested/wildcard paths, and output resolution. Do not assert exact elapsed-time values. All approved clauses use `test`; no visual or inspection evidence is required.

| Clause | Expected paths | Planned tests | Fulfillment | Observable result |
|---|---|---|---|---|
| `X-MAN:AC-001` | `src/rule_engine/app.py`, `src/rule_engine/evaluator.py`, `src/rule_engine/validator.py`, `src/rule_engine/repository.py` | `tests/test_api.py`, `tests/test_evaluator.py`, `tests/test_batch.py`, `tests/test_stored_rules.py`, `tests/test_operators.py`, `tests/test_reference_api.py` | new | Ported reference cases and added public-contract/behavior parity tests pass. |
| `X-MAN:REQ-001` | `src/rule_engine/app.py`, `src/rule_engine/models.py`, `src/rule_engine/service.py` | `tests/test_api.py` | new | Every reference route returns expected status and JSON contract. |
| `X-MAN:REQ-002` | `src/rule_engine/evaluator.py`, `src/rule_engine/field_resolver.py`, `src/rule_engine/value_comparator.py`, `src/rule_engine/output_template_resolver.py`, `src/rule_engine/validator.py` | `tests/test_evaluator.py`, `tests/test_field_resolution.py`, `tests/test_validation.py`, `tests/test_property_evaluator.py` | new | Logical/operator/path/output/trace and missing/null semantics match the reference. |
| `X-MAN:REQ-003` | `src/rule_engine/repository.py`, `src/rule_engine/service.py`, `src/rule_engine/app.py` | `tests/test_stored_rules.py` | new | Create/list/get/update/delete/evaluate preserve IDs, validation, ordering and not-found outcomes. |
| `X-MAN:REQ-004` | `src/rule_engine/evaluator.py`, `src/rule_engine/service.py` | `tests/test_batch.py` | new | Upfront validation, stable priority, summaries, traces and early stop match the contract. |
| `X-MAN:REQ-005` | `src/rule_engine/app.py`, `src/rule_engine/validator.py`, `src/rule_engine/value_comparator.py` | `tests/test_operators.py`, `tests/test_validation.py` | new | Validation and operator metadata match the reference, including aliases and value requirements. |
| `X-MAN:REQ-006` | - | `tests/test_reference_api.py` | test-only | Five existing API cases are ported and pass with their expected outcomes. |

## Risks and rollback

Risks: Java JSON binding and evaluator edge cases may not map directly to Pydantic/Python behavior; detect differences with ported and parity suites before acceptance. FastAPI and its dependencies are new because the checkout has no existing stack; declare dependencies and test in that environment. In-memory storage loses rules on restart, matching the reference boundary; durable storage is out of scope. Rollback is to revert Story changes as a unit; no data migration or external service is involved.
