<!-- singularity-flow:change-story {"summary":"8 files and 43 functions changed, 8 tests; SFlow's run: 8 passed. Flagged: 3 failures approved hands-free.","steps":["implementation@1"]} -->
# What this change does: conert-pyhton, "convert tp puthon"

> Written by SFlow from its records, with the code step's own plain-English notes where they passed its checks. SFlow writes it again when the code or its tests change.

Approval evidence: Build & review v1, published 2026-12-21 03:21 UTC.

## Flagged: approved hands-free with a failure

- Build & review version 1: Review this change against the approved behavior. Use a data parser for supplied values.
- Build & review version 1: Review this change against the approved behavior. Use a data parser for supplied values.
- Build & review version 1: Independent review reported 6 finding(s). Inspect the review before continuing.

## 1. What we had to do

Using the referance rep convert the java rule engine to puthon

Requirements:

- `CONERT-PYHTON:REQ-001` Convert the Java rule engine behavior represented by the pinned `src` source into the Python implementation in the current Story repository. *(S1)*
- `CONERT-PYHTON:REQ-002` Adapt Java dependencies and runtime conventions to Python rather than retaining Java-only runtime requirements. *(S1)*
- `CONERT-PYHTON:REQ-003` When a Java-specific construct has no direct Python equivalent, preserve the construct's observable rule-engine outcome and document the adaptation in implementation planning. *(S1)*
- `CONERT-PYHTON:IFC-001` Expose the converted rule-engine behavior through a FastAPI service while retaining an importable Python package interface. *(S1, S2)*
- `CONERT-PYHTON:BEH-001` The Python package and FastAPI service must produce functionally equivalent outcomes for the same representative rule inputs covered by the conversion. *(S1, S2)*
- `CONERT-PYHTON:CON-001` The conversion must remain in the current Story checkout; the pinned Java reference repository is read-only and is not delivered as application code. *(S1)*
- `CONERT-PYHTON:REQ-004` Functional parity is the governing non-functional result: the converted behavior must match the pinned Java behavior for covered cases. *(S1, S2)*

Acceptance criteria:

- `CONERT-PYHTON:AC-001` Java behavior evidence and corresponding Python test cases must both pass for a converted behavior, or the behavior remains incomplete rather than accepted. *(S1, S2)* [scope:SRI-e155647bff9b]
- `CONERT-PYHTON:AC-002` The converted Python package and FastAPI service must agree for all representative inputs used in the parity checks. *(S1, S2)*

## 2. How it works

Not described yet: the code step wrote no explanation SFlow could show.

## 3. Why we did it this way

- No reason is recorded: the approved plan and design list no decisions, and the code step gave none.

## 4. What we changed

**New** `app/__init__.py`

- No function was added, changed or removed; other lines changed.

**New** `app/main.py` (serves `CONERT-PYHTON:BEH-001`, `CONERT-PYHTON:IFC-001`)

- **New** `validation_exception_handler`: not described yet.
- **New** `not_found_exception_handler`: not described yet.
- **New** `evaluate`: not described yet.
- **New** `evaluate_batch`: not described yet.
- **New** `validate`: not described yet.
- **New** `create_rule`: not described yet.
- **New** `list_rules`: not described yet.
- **New** `get_rule`: not described yet.
- **New** `update_rule`: not described yet.
- **New** `delete_rule`: not described yet.
- **New** `evaluate_stored`: not described yet.
- **New** `evaluate_all_stored`: not described yet.
- **New** `operators`: not described yet.

**New** `pytest.ini`

- Functions not listed for INI files; see the file itself.

**New** `ruleengine/__init__.py`

- No function was added, changed or removed; other lines changed.

**New** `ruleengine/evaluator.py` (serves `CONERT-PYHTON:BEH-001`, `CONERT-PYHTON:REQ-001`, `CONERT-PYHTON:REQ-003`)

- **New** `ValueComparator.are_equal`: not described yet.
- **New** `ValueComparator.compare`: not described yet.
- **New** `ValueComparator.is_empty`: not described yet.
- **New** `ValueComparator.size_of`: not described yet.
- **New** `resolve_field`: not described yet.
- **New** `RuleValidator.validate`: not described yet.
- **New** `RuleValidator._validate_node`: not described yet.
- **New** `RuleEvaluator.__init__`: not described yet.
- **New** `RuleEvaluator.evaluate`: not described yet. Also adds a small helper, `resolve_template`, used only here.
- **New** `RuleEvaluator.evaluate_node`: not described yet.
- **New** `RuleEvaluator._evaluate_leaf`: not described yet.
- **New** `RuleEvaluator._evaluate_presence`: not described yet.

**New** `ruleengine/models.py` (serves `CONERT-PYHTON:REQ-001`)

- **New** `ConditionNode.is_logical`: not described yet.
- **New** `RuleValidationException.__init__`: not described yet.

**New** `ruleengine/repository.py` (serves `CONERT-PYHTON:REQ-001`)

- **New** `InMemoryRuleRepository.__init__`: not described yet.
- **New** `InMemoryRuleRepository.save`: not described yet.
- **New** `InMemoryRuleRepository.find_by_id`: not described yet.
- **New** `InMemoryRuleRepository.find_all_sorted`: not described yet.
- **New** `InMemoryRuleRepository.delete`: not described yet.

**New** `ruleengine/service.py` (serves `CONERT-PYHTON:REQ-001`, `CONERT-PYHTON:REQ-002`)

- **New** `RuleService.__init__`: not described yet.
- **New** `RuleService.evaluate_ad_hoc`: not described yet.
- **New** `RuleService.evaluate_batch`: not described yet.
- **New** `RuleService.validate_rule`: not described yet.
- **New** `RuleService.create_rule`: not described yet.
- **New** `RuleService.list_rules`: not described yet.
- **New** `RuleService.get_rule`: not described yet.
- **New** `RuleService.update_rule`: not described yet.
- **New** `RuleService.delete_rule`: not described yet.
- **New** `RuleService.evaluate_stored`: not described yet.
- **New** `RuleService.evaluate_all_stored`: not described yet.

Removed: nothing.

## 5. How it was tested

**New** `tests/test_api.py` (covers `CONERT-PYHTON:AC-002`)

- New test "test_matches_nested_rule_and_resolves_output"
- New test "test_invalid_rule_returns_400"
- New test "test_stored_rule_lifecycle"

**New** `tests/test_rule_evaluator.py` (covers `CONERT-PYHTON:AC-001`)

- New test "test_nested_rule_and_output"
- New test "test_no_match_output"
- New test "test_wildcard_and_contains"
- New test "test_invalid_rule"
- New test "test_comparator_property_200_runs"

SFlow ran them on the delivered code (Build & review version 1): 8 passed.

### Property-based tests

Build & review version 1: 0/2 planned properties verified. Not proven: P1 (no test SFlow counts as a property test covers it (no asserting test is tagged to its requirement); SFlow counts tests using a property-testing library and seeded loops passing 20 or more inputs to the function); P3 (its property test 'test_comparator_property_200_runs' ran and failed SFlow's check: it passes whatever the code does (Cannot fail — Property test passed against all 3 challenge(s) (planted bugs and/or pre-Story code) without failing)).

- Property test "test_comparator_property_200_runs" (`tests/test_rule_evaluator.py:63`) · deterministic-loop · covers `CONERT-PYHTON:REQ-004`
- Planned property `P1` (`CONERT-PYHTON:AC-002`): not proven: no test SFlow counts as a property test covers it (no asserting test is tagged to its requirement); SFlow counts tests using a property-testing library and seeded loops passing 20 or more inputs to the function — Package evaluation and FastAPI evaluation produce the same matched value and resolved output for the same input.
- Planned property `P3` (`CONERT-PYHTON:REQ-004`): not proven: its property test 'test_comparator_property_200_runs' ran and failed SFlow's check: it passes whatever the code does (Cannot fail — Property test passed against all 3 challenge(s) (planted bugs and/or pre-Story code) without failing) via deterministic-loop (`tests/test_rule_evaluator.py:63`) — The Java and Python reference outcomes agree for every pinned supported comparison input.

### Bugs caught during mutation testing

Build & review version 1: 2/7 valid synthetic bugs caught. Ran in part: The stress test finished 2 of 7 planted bugs (2 caught; 5 sat on lines no test reached, its independent check gave no result), so it is not passed. Way on: run it again (the planted bugs that finished are kept for the same code), or the approver weighs it on the code approval.

- Caught `M-002` at `app/main.py:35` — Return None instead of 'service.evaluate_ad_hoc(request)' (caught by `tests/test_api.py::test_matches_nested_rule_and_resolves_output`)
- Caught `M-005` at `app/main.py:56` — Return None instead of 'service.create_rule(rule)' (caught by `tests/test_api.py::test_stored_rule_lifecycle`)

### Independent check from the approved Specification

Build & review version 1: The independent check from the approved Specification did not run: The independent check did not run: the approved Specification has no rule SFlow can compute (its approval records it).

## 6. Outside the plan

- `app/__init__.py`: by you, as a supporting change
- `pytest.ini`: by Copilot, as a supporting change
- `ruleengine/__init__.py`: by you, as a supporting change
- `tests/__pycache__/test_api.cpython-312-pytest-9.0.3.pyc`: by Copilot, through a terminal command, as a supporting change
- `tests/__pycache__/test_rule_evaluator.cpython-312-pytest-9.0.3.pyc`: by Copilot, through a terminal command, as a supporting change

## Flags to review

- Build & review version 1: @ac:CONERT-PYHTON:AC-001 is not on a test: tests/test_rule_evaluator.py:1 (the tag is not directly above a test declaration). Put the tag in a comment on the line directly above the test that verifies CONERT-PYHTON:AC-001.
- Build & review version 1: @ac:CONERT-PYHTON:AC-002 is not on a test: tests/test_api.py:1 (the tag is not directly above a test declaration). Put the tag in a comment on the line directly above the test that verifies CONERT-PYHTON:AC-002.
- Build & review version 1: planned product source does not contain required clause comments: @clause:CONERT-PYHTON:AC-001 in ruleengine/evaluator.py or ruleengine/service.py; @clause:CONERT-PYHTON:AC-002 in app/main.py or ruleengine/evaluator.py or ruleengine/service.py. A tag goes in a # comment (standalone or trailing) or a docstring in .py files, one tag per clause, for example # @clause:CONERT-PYHTON:AC-001 how the code
- Build & review version 1: Planned delivery is incomplete: CONERT-PYHTON:AC-001 (test paths/bindings: tests/test_api.py); CONERT-PYHTON:AC-002 (test paths/bindings: tests/test_rule_evaluator.py). Flagged for review (Story gate mode: Flag & continue).
- Build & review version 1: CONERT-PYHTON:AC-001 has no test that proves it. Tag the test that verifies it with @ac:CONERT-PYHTON:AC-001.
- Build & review version 1: CONERT-PYHTON:AC-002 has no test that proves it. Tag the test that verifies it with @ac:CONERT-PYHTON:AC-002.
- Build & review version 1: Property P1 for CONERT-PYHTON:AC-002 is uncovered: Package evaluation and FastAPI evaluation produce the same matched value and resolved output for the same input..
- Build & review version 1: Property P3 for CONERT-PYHTON:REQ-004 is hollow: Cannot fail — Property test passed against all 3 challenge(s) (planted bugs and/or pre-Story code) without failing..
- Build & review version 1: The independent check from the approved Specification did not run: The independent check did not run: the approved Specification has no rule SFlow can compute (its approval records it).
- Build & review version 1: Planned property P1 (CONERT-PYHTON:AC-002) is uncovered: Package evaluation and FastAPI evaluation produce the same matched value and resolved output for the same input.
- Build & review version 1: Planned property P3 (CONERT-PYHTON:REQ-004) is hollow: The Java and Python reference outcomes agree for every pinned supported comparison input.
- Specification version 1: No independent source-grounded review report exists.
- Planning version 1: No independent source-grounded review report exists.
- Build & review version 1: No independent source-grounded review report exists.
