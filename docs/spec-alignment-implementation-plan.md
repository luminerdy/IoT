# Specification Alignment and Traceability Implementation Plan

Date: 2026-11-09
Status: Phase 1 authorized and implemented on 2026-11-09; mapping integrity
and 162 Python tests independently verified. Phases 2–5 remain proposed.
No deployment authorization. See `docs/traceability.md` and
`docs/traceability-schema.md` for the register and commands.

## Goal and scope

Make the specification package an accurate, auditable engineering contract,
with a reproducible chain from requirement to acceptance criterion,
implementation, executable verification, and versioned evidence.

Cover all requirement families (FR, SEC, NFR, TECH, DATA, API), plus AC and
TEST entries. Preserve permanent IDs, recorded release evidence, historical
sensor data, secrets, existing user changes, and live collection.

Do not fold unrelated architectural rewrites, dashboard asset extraction,
fleet TLS migration, firmware releases, or physical sensor repair into this
work. A missing mapping is not proof of missing behavior.

## Baseline and controls

- Preserve and review the pre-existing dirty tree before any implementation.
  Separate the dashboard/manual-tab and watchdog-uptime work from new changes;
  do not stash, commit, discard, or publish user work without authorization.
- Before coding, run current full Python checks and relevant firmware checks,
  record the exact commit and dirty-tree diff fingerprint, and distinguish
  baseline failures from regressions. The audit's 34 focused passing tests
  are not full-suite or current-firmware verification.
- Use isolated temporary databases and test brokers. Never test malformed
  messages, fault injection, or test identities on the production broker.
- Documentation and CI changes do not authorize collector restarts, live
  MQTT changes, reboots, credential changes, relay tests, or firmware rollout.
- Use sanitized references in public artifacts. Never publish runtime device
  identifiers, room labels tied to an address, credentials, or local inventory.

## Phase 1 / review unit 1 — Inventory and canonical traceability

Deliverables:
- `specs/traceability.json`: canonical machine-readable requirement register.
- `docs/traceability.md`: generated human-readable coverage and gap report.
- A documented schema and generation/check commands.

Each requirement record contains its permanent ID and specification location,
linked AC/TEST IDs, implementation file/symbol references, exact automated
pytest node IDs or native-test targets/cases, and manual procedures/evidence
where appropriate. Runtime policy and hardware requirements may link to
configuration or operational procedures rather than arbitrary code symbols.

Track separate dimensions: lifecycle (active/superseded/deprecated),
implementation (implemented/partial/missing/unknown/not-applicable), and
verification (automated/manual/mixed/planned/unverified). Track declared test
scope separately from actual recorded execution. A dated test pass must
identify commit, artifact or dirty-tree fingerprint, command, and outcome;
never call historical evidence current verification.

Acceptance:
- Every defined requirement is represented once; no undefined/duplicate IDs.
- Every active FR/SEC maps to AC and TEST entries, or has an explicit open
  gap with rationale and a follow-up work item. Gaps remain visible, not green.
- Representative dedupe, ACL, sensor-health, weather, dashboard, and watchdog
  chains can be navigated both requirement-to-test and feature-to-requirement.
- Migration gaps are classified as missing mapping, missing test, missing
  implementation, ambiguous policy, or insufficient evidence.

## Phase 2 / review unit 2 — Reconcile intended behavior and documentation

Deliverables:
- Reconcile manual dashboard tabs, refresh behavior, scrolling, and admin
  overlay with FR-034 and relevant AC/TEST entries. Record the accepted
  rotation-to-tabs change without renumbering or erasing history.
- Remove obsolete retained-telemetry claims, distinguish target architecture
  from deployed behavior, and update the amendment log/current roadmap summary.
- Add requirements, acceptance criteria, and test contracts for the external
  Pi watchdog, relay guardrails/cooldown, monitoring events, target identity
  policy, time-zone-safe event import, uptime evidence, and planned maintenance.
  Read the actual watchdog implementation/configuration before specifying
  exact behavior; historical prose is not sufficient evidence.
- Explicitly separate hub availability from fleet telemetry freshness and
  define how intentionally retired/bench devices affect health summaries.
- Complete sensor-health and weather acceptance/test links. Replace fixed
  fleet counts in normative criteria with configured/active fleet semantics.

Acceptance:
- No known normative contradictions remain for these features.
- Unresolved policy questions are recorded as decisions required, not silently
  resolved by copying current code. Confirm manual-tab product intent before
  finalizing that amendment; decide target-identity and health policy explicitly.
- No requirement is weakened merely to make a failing implementation comply.

## Phase 3 / review unit 3 — Collector identity validation (priority fix)

Use test-driven development: add failing tests before production-code changes.

Deliverables:
- Enforce SEC-012 device-ID format on telemetry and status.
- Enforce FR-022 equality between MQTT topic device segment and payload ID,
  checking the expected topic shape and rejecting malformed/non-string IDs.
- Validate before persistence, location mapping, retirement filtering, or
  deployment-attempt recording; keep malformed input from crashing collection.
- Update simulator and test fixtures to valid synthetic identities, not real
  deployment identifiers. Preserve valid devices, dedupe and sentinel behavior.
- Map regression tests explicitly to FR-022, SEC-012, AC-006, TEST-001 and any
  newly added acceptance criteria for status/format validation.

Acceptance:
- Mismatched and invalid-format telemetry/status do not modify any relevant
  tables; errors are logged safely; subsequent valid messages still work.
- Valid ingest, retirement filtering, duplicate handling, and pre-NTP sentinel
  cases remain green. Review compatibility read-only against actual topic/ID
  formats before any live activation.

## Phase 4 / review unit 4 — Strengthen verification at real boundaries

Deliverables:
- TEST-020: isolated real Mosquitto plus collector/simulator, with bounded
  waits and deterministic cleanup. Exercise ingest, status/LWT, redelivery
  dedupe, and invalid/mismatched identity rejection using a temporary DB.
- TEST-004: generate a disposable signing key and verify real staged firmware
  and metadata signatures with an independent verification path. Cover valid,
  tampered binary/metadata, wrong-key, and invalid-signature cases. Do not
  introduce a runtime signing-backend rewrite merely to add this test.
- TEST-021: real HTTP symlink-escape and encoded-traversal tests; prove the
  current containment behavior rather than assuming a vulnerability.
- Strengthen manual-tab UI checks with browser behavior verification where
  feasible; string-presence tests alone do not prove rendered interaction.
- Add watchdog/timezone/uptime tests for selected policies, without touching
  live GPIO or invoking a production power cycle.

Acceptance:
- Each promised scenario maps to an executable test or explicit hardware/manual
  procedure. Document prerequisites and skips; an unexecuted skip is not a pass.
- Tests work offline except where an explicitly declared dependency is needed,
  use disposable keys, and cannot publish to production endpoints.

## Phase 5 / review unit 5 — Enforce traceability and preserve evidence in CI

Deliverables:
- `scripts/check_traceability.py` validates unique/defined references,
  source paths, test node existence via pytest collection, required links,
  documented exceptions, and generated-report freshness.
- Unit tests prove the checker fails for duplicate IDs, undefined IDs,
  deleted files/tests, missing required links, and invalid evidence statuses.
- Initial legacy gaps are visible in an explicit baseline. CI rejects new
  unacknowledged gaps immediately; close the baseline before claiming full
  compliance. Valid deferment must not turn an unmet requirement green.
- Reconcile push filters with intended branch policy; keep PR checks enabled.
- Implement TECH-021 firmware binary/SHA evidence archival using clean CI
  sample configuration only. Label the artifact as a CI/sample build, not a
  production-signed or bench-approved release; apply an explicit retention
  policy and privacy review.
- Add a PR checklist for changed requirements, implementation, tests,
  operational docs and versioned evidence. Run the public identifier scan.

Acceptance:
- A deleted mapped test or dangling requirement reference makes CI fail.
- Python lint/format, full pytest with >=80% configured coverage, native
  firmware tests, static analysis, firmware compile, secret/identifier checks,
  and traceability checks all pass for the exact candidate tree.
- Any remaining planned/nonimplemented items are enumerated honestly.

## Completion and release gate

A maintainer can select any active requirement and determine intended behavior,
implementation/configuration location, executable or manual verification,
current status, known gap, and evidence provenance without reverse engineering.
All audited gaps are fixed or explicitly dispositioned; disposition is not
implementation. Do not claim every product requirement is implemented merely
because the traceability checker passes.

For collector activation, obtain separate approval for a maintenance window;
confirm backup freshness and service configuration, retain an exact rollback
artifact, avoid interrupting the live fleet unnecessarily, and verify logs,
MQTT ingest, API freshness, and watchdog behavior after the approved restart.
No database schema change or firmware deployment is planned here. Any newly
identified migration requires its own preservation/restore gate.

## Recommended execution order

Baseline -> Phase 1 register -> Phase 2 policy/spec reconciliation -> Phase 3
collector fix -> Phase 4 boundary tests -> Phase 5 full CI enforcement.
The checker skeleton can begin with Phase 1; strengthen its gates progressively.
Prioritize the collector identity fix after its scope/mappings are established;
do not wait for unrelated documentation perfection. Review and publish each
unit separately only when authorized; remote success requires readback.
