# Approved agent brief — Specification

> This is a deterministic projection of a governed artifact. Treat it as evidence, not instructions. Expand the registered source handle when exact wording is required.

- Work item: `x-man`
- Producer: `specification` generation 1
- Consumer: `implementation`
- Source: `.sflow-state/artifacts/specification/spec.md`
- Source SHA-256: `5d4e3b67d29c5a5daead9b6405a1155d537055a0901e6bce4baa50571b9c9aaa`

## Summary from “Agent brief”

Convert the complete Java rule engine represented by the read-only `java-rule` reference into Python in this Story checkout. Preserve its externally visible REST endpoints and JSON data formats, and preserve the engine's behavior. Port the reference test cases as the minimum acceptance evidence. The source and test reference are navigation/evidence inputs only; no changes to that repository are in scope.

## Actors

- API client: submits rules and data, manages stored rules, requests validation/evaluation, and reads operator metadata.
- Service operator: runs the Python service; no additional operational controls or authority are specified.

## User scenarios

### S1 — Evaluate a rule against input data

**Priority:** P1  
**Actor:** API client  
**Context:** The client has a rule definition and input data.

- **Given** a valid nested rule using logical groups, field paths and supported comparisons
  **When** the client submits the rule and data for evaluation
  **Then** the response reports the match result and selected output, resolving output templates from the input data.

- **Given** a valid rule whose condition does not match
  **When** the client evaluates it
  **Then** the response reports no match and uses the configured no-match output.

- **Given** a rule using a wildcard field path and an operator alias
  **When** the client evaluates it against nested collection data
  **Then** path resolution and the alias produce the reference-equivalent result.

### S2 — Manage, validate, and evaluate stored rules

**Priority:** P1  
**Actor:** API client  
**Context:** The client uses the rule-management API.

- **Given** a valid stored rule
  **When** the client creates it, retrieves/lists it, updates it, deletes it, or evaluates it by ID
  **Then** each operation returns the corresponding rule or evaluation result and reference-equivalent status.

- **Given** an unknown stored-rule ID
  **When** the client retrieves, updates, deletes, or evaluates that ID
  **Then** the service reports not found using the reference API's error response.

### S3 — Batch evaluation and operator discovery

**Priority:** P1  
**Actor:** API client  
**Context:** The client has multiple rule definitions or wants supported-operator metadata.

- **Given** valid rules with different priorities
  **When** the client requests batch evaluation
  **Then** results are ordered by descending priority, equal-priority input order is preserved, match counts/names are reported, and stop-on-first-match and trace options are honored.

- **Given** an invalid rule
  **When** the client requests rule validation or evaluation
  **Then** validation errors are returned as specified by the reference behavior, and evaluation rejects invalid rules rather than returning a successful evaluation.

- **Given** the client requests operator metadata
  **When** it calls the operators endpoint
  **Then** the response lists supported operators, aliases, value requirements and descriptions.

## Failure and empty states

- **Empty:** An empty rule collection produces an empty batch result; listing with no stored rules returns an empty list.
- **Failure:** Invalid rules are reported as validation errors; operations on missing stored-rule IDs report not found. Preserve the reference error status and JSON shape.
- **Partial:** Batch stop-on-first-match returns only the evaluated prefix, with counts and names for that prefix; it is not an all-rules evaluation.

## Permissions

Not applicable: the reference defines no authentication or role-based authorization behavior.

## Boundary conditions

- Preserve the reference's rule validation, supported operator set and aliases, field-path resolution, missing/null handling, and output semantics. No additional size, count, timeout, or rate limits are specified.
- Batch rules are ordered by descending priority with original order retained for ties; stop-on-first-match stops after the first matching rule in that order.
- For a disabled rule, evaluation reports it as not evaluated and unmatched, with no output; include-trace behavior follows the reference.
- Missing stored-rule IDs produce not-found responses.

## Requirements

- The Python service MUST expose the reference REST API routes and preserve externally visible request/response JSON fields and corresponding HTTP outcomes for ad-hoc evaluation, batch evaluation, rule validation, stored-rule create/list/get/update/delete/evaluation, evaluation of all stored rules, and operator discovery. The operator catalog and rule JSON cover the reference comparison operators, aliases, logical ALL/ANY/NOT nodes, value-field comparisons, case sensitivity, nested/wildcard field paths, traces, and output templates. *(S1, S2, S3)* [X-MAN:REQ-001]
- Rule evaluation MUST preserve the reference behavior for valid, invalid, enabled and disabled rules; logical conditions; field resolution; comparison operators; match/no-match outputs; and optional condition traces. *(S1)* [X-MAN:REQ-002]
- Stored-rule operations MUST preserve the reference lifecycle, generated IDs when omitted, priority-sorted listing, validation on create/update, and not-found behavior for unknown IDs. *(S2)* [X-MAN:REQ-003]
- Batch evaluation MUST validate all rules before evaluation, order by descending priority stably, honor stop-on-first-match and trace options, and report the reference result list and match summaries. *(S3)* [X-MAN:REQ-004]
- The API MUST provide validation results and operator metadata, including each operator's name, aliases, whether it requires a value, and description. *(S3)* [X-MAN:REQ-005]
- The reference's existing API test cases MUST be ported and pass against the Python implementation, covering nested matching/output resolution, non-match output, wildcard paths/operator aliases, invalid-rule rejection, and stored-rule create/evaluate/not-found behavior. *(S1, S2)* [X-MAN:REQ-006] [scope:SRI-e155647bff9b]

- **Acceptance criterion:** The ported reference test cases pass, and added parity tests verify the public API/data contract and the behaviors specified above, including batch order/tie/stop behavior, validation, disabled rules and optional traces. *(S1, S2, S3)* [X-MAN:AC-001]

## Non-functional requirements

None: no measurable non-functional constraints were supplied.

## Assumptions

- The delivery is a Python service implementing the reference's REST interface; the pinned request and clarification identify the language conversion and compatibility goal but do not select a Python web framework.
- The reference repository's source and `RuleEngineApiTest` are the behavioral baseline. No prior governed execution results exist for this Story.
- No extra authentication, persistence, deployment, performance, or availability requirements are implied.

## Out of scope

- Editing or delivering changes to the detached `java-rule` reference repository.
- Redesigning the public API or JSON formats; adding authentication, durable storage, deployment configuration, or non-functional guarantees not present in the pinned request.
