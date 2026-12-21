<!-- singularity-flow:record-document sha256:2f5664b44d7e990d0881e2df8e4c8bfe62c2c3751d98ecf69af6e06f91bf10e3 -->
# Release verification evidence index — conert-pyhton

> Written by SFlow from its records. Leave it as it is: SFlow writes it again from those records when this step is published.

No approved verification step precedes this release; the evidence below is the code step's.

| Evidence | Path | SHA-256 |
|---|---|---|
| Test run TA-7834bf44f67b98f01fd8 (implementation) | `context/code-delivery/tests/attempts/implementation/TA-7834bf44f67b98f01fd8.json` | `01b7794372755b08c845256c20010c216c2d546566344cf5ba3432c12e2385e1` |

## Observed results

- `.-python-tests` (implementation): passed, 8 passed, 0 failed, 0 skipped.
- Independent check from the approved Specification: not run: The independent check did not run: the approved Specification has no rule SFlow can compute (its approval records it).

## Gaps

- `CONERT-PYHTON:AC-001` reads missing.
- `CONERT-PYHTON:AC-002` reads missing.
- Property checks failed for CONERT-PYHTON:AC-002, CONERT-PYHTON:REQ-004; went on: 0/2 planned properties verified. Not proven: P1 (no test SFlow counts as a property test covers it (no asserting test is tagged to its requirement); SFlow counts tests using a property-testing library and seeded loops passing 20 or more inputs to the function); P3 (its property test 'test_comparator_property_200_runs' ran and failed SFlow's check: it passes whatever the code does (Cannot fail — Property test passed against all 3 challenge(s) (planted bugs and/or pre-Story code) without failing)).
- Bug stress test ran in part: it did not finish every planted bug.
- Independent check not run: The independent check did not run: the approved Specification has no rule SFlow can compute (its approval records it).
- Edge cases and assertions ran in part: 79 changed edge cases have no matching test (error-path in validation_exception_handler at app/main.py:24; error-path in not_found_exception_handler at app/main.py:29; error-path in evaluate at app/main.py:36; and 76 more).
- Independent check not run: Planning published under warn without the input it needs (The sflow-holdout block cannot run: "pythonImport" must import RuleEvaluator, as `from module import RuleEvaluator`).
