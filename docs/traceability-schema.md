# Traceability schema and commands (Phase 1)

`specs/traceability.json` is the canonical, hand-maintained register.
`docs/traceability.md` is its deterministic generated view. Neither is a
product compliance certificate. No CI gate, runtime change, deployment,
credential operation, database migration, or hardware action is added here.

## Commands

Run from the repository root with the project interpreter:

```bash
.venv/bin/python scripts/check_traceability.py generate
.venv/bin/python scripts/check_traceability.py check
.venv/bin/python -m pytest -o addopts= -q tests/test_traceability.py
.venv/bin/ruff check scripts/check_traceability.py tests/test_traceability.py
.venv/bin/ruff format --check scripts/check_traceability.py tests/test_traceability.py
.venv/bin/python -m pytest -q
```

Both commands validate before succeeding; `generate` writes only the generated
report, while `check` also rejects report drift. An integrity error exits 1
with reference-specific diagnostics; success exits 0 and explicitly says
"not compliance". Bad command-line arguments use argparse's exit 2.
`--root PATH` selects another repository (primarily for synthetic tests).
`--skip-collection` is an explicit structural-only escape hatch, not the normal
acceptance command; its output says pytest references were **not** checked.

Normal collection runs this same Python interpreter with
`-m pytest -o addopts= --collect-only -q` and a 120-second subprocess timeout.
This suppresses configured coverage gates/artifact writes and does not run test
bodies. Pytest still imports test modules/conftest/plugins: use trusted tests.
Generation/check never runs native firmware cases or a hardware/manual procedure.
They never contact a production broker or invoke GPIO. A collected node is not
a test pass; a skipped prerequisite-dependent test is not a pass either.

## Version 1 object

The root contains:

| Field | Meaning |
| --- | --- |
| `schema_version` | Integer `1`; other versions rejected. |
| `requirements` | Array of requirement records, exactly one per definition. |
| `features` | Non-normative navigation records; feature IDs are not requirement IDs. |
| `evidence` | Versioned, explicitly scoped execution/narrative records. |
| `provenance` | Mapping-review base commit, pre-phase tracked diff SHA-256, scope description, and `files_sha256` snapshots of referenced files. Optional for synthetic fixtures; present in the real register. |

The executable schema/type checks and semantic rules live in
`scripts/check_traceability.py` (`schema_errors`, `validate`). The schema is
intentionally stdlib-only; no additional runtime dependency is introduced.
Extra metadata fields are allowed. This is a foundational validator, not a
complete general-purpose JSON Schema engine.

### Requirement record

All these fields are required (empty arrays are meaningful):

```json
{
  "id": "FR-030a",
  "spec": {"path": "specs/02-functional-requirements.md", "line": 186},
  "heading": "exact definition heading from the spec",
  "lifecycle": "active",
  "implementation": "unknown",
  "verification": "automated",
  "ac": [],
  "tests": [],
  "source": [{"path": "app/iot_home/dashboard.py", "symbol": "sensor_health_status"}],
  "pytest": [{"node": "tests/test_dashboard.py::test_sensor_health_classification_uses_counter_deltas", "scope": "classification assertions only; no pass implied"}],
  "native": [],
  "manual": [],
  "evidence": [],
  "notes": "Example shape, not a standalone valid register.",
  "gaps": [{"kind": "missing-mapping", "rationale": "No dedicated normative AC/TEST contract established.", "follow_up": "Phase 2: establish sensor-health AC/TEST contract."}]
}
```

The example line number is illustrative; canonical records carry the actual
current line and heading. Exact IDs preserve suffix case (`FR-030a`,
`API-024B`, `AC-019A`); do not renumber or normalize them.

**Discovery:** only definition headings at the start of a line, currently the
spec package's `**FAMILY-000[suffix] ...` format, count. Ordinary mentions,
references, feature-table IDs, and fenced examples do not. Supported families:
FR, SEC, NFR, TECH, DATA, API, AC, TEST. The inventory is discovered rather than
hardcoded to a total. A duplicate definition, undefined/duplicate register ID,
missing definition, or changed source definition line/heading fails validation.
After intentional spec edits, review/update locations and mappings rather than
regenerating the register from arbitrary mentions.

### Independent dimensions

- `lifecycle`: `active`, `superseded`, `deprecated`. A superseded draft sentence
  does not automatically supersede its permanent requirement ID. Existing IDs
  remain active unless the definition itself is retired.
- `implementation`: `implemented`, `partial`, `missing`, `unknown`,
  `not-applicable`. These are source-review assessments, not execution outcomes.
  `implemented` means the specified implementation was located/reviewed, not
  accepted or deployed. `partial` identifies a known incomplete portion or
  discrepancy. `unknown` means the whole contract was not investigated deeply
  enough to assess, even when useful code/test references were found. For AC
  records, unknown generally means the whole criterion's realization has not
  been assessed; it does not erase the available assertions.
- `verification`: `automated`, `manual`, `mixed`, `planned`, `unverified`.
  This describes **available methods**, not passing status, completeness,
  coverage percentage, current firmware, or live deployment.
- `pytest[].scope` and record `notes` qualify what the mapped assertions actually
  cover. Complete normative contracts can remain open despite available tests.
- `evidence` alone references recorded outcomes. Empty means no such record is
  attached. A suite-wide green result does not establish every mapped contract.

Every active FR/SEC needs both an `ac` and `tests` link, **or** an explicit
`missing-mapping` gap with rationale and a phase/task follow-up. Deferment is
visible, not green. Links must name defined IDs from the correct AC/TEST family.
Current missing links stay explicit: do not manufacture IDs or attach unrelated
criteria merely to satisfy the checker.

### References

- `source`: `{path, symbol?}`. Paths must be existing repository-relative files,
  not absolute, parent-traversing, or symlinks escaping the root. Python symbols
  are AST definitions with qualified nesting, e.g. `Handler.do_GET` or
  `main.on_message`, not textual mentions. C++ function/class definitions use a
  conservative regex appropriate to the current code, not a compiler index.
  File-only references are appropriate for configuration, SQL, shell scripts,
  or operational policy. A source reference may be an inspected *missing*
  enforcement site; notes must make that distinction explicit.
- `pytest`: `{node, scope}` with exact collected node ID, including all
  parametrization suffixes. Removed/uncollected mapped nodes fail the normal
  check. Current-tree collection does not assert historical node existence at
  an old evidence commit. Test contents/semantic adequacy still require review.
- `native`: `{path, case, target}`. `target` is `native`; `case` must both be
  defined in that file and appear in a `RUN_TEST(case)` registration. Run with
  `.venv/bin/pio test -d firmware -e native` separately. Registration checks are
  not compilation or execution. Fake signature/download adapters remain fakes.
- `manual`: `{path, heading}` references an existing exact procedure/contract
  heading. A procedure's existence is not evidence it was executed. Checklists
  can depend on hardware/operator approval and cannot be substituted with a
  convenient unit test.

### Gaps and feature navigation

Each gap has a string `kind`, nonempty `rationale`, and nonempty `follow_up`:

| Kind | Meaning |
| --- | --- |
| `missing-mapping` | Traceability link/source/procedure not established; not proof behavior is absent. |
| `missing-test` | A promised executable scenario/contract portion is absent. |
| `missing-implementation` | A specified implementation portion is known absent/incomplete. |
| `policy-ambiguity` | Contradictory/unclear intended contract needs a decision; do not silently amend it to fit code. |
| `insufficient-evidence` | Available references or historical outcomes do not establish candidate acceptance. |
| `specification-gap` | A feature lacks the normative contract needed to assess it. |

Follow-ups identify Phase 2 (contract/policy), Phase 3 (collector identity),
Phase 4 (boundary verification/evidence), or Phase 5 (future CI enforcement).
These labels record deferred work; they do not authorize its execution.
Repeated evidence gaps on different requirements are deliberate: one requirement
can have multiple distinct gap kinds. Report counts are **gap records**, not
unique defects or failures.

Feature records have unique descriptive `id`, `requirements` IDs, the same
source/pytest/native/manual/evidence reference arrays, `gaps`, and optional
`notes`. They provide dedupe, ACL, sensor-health, weather, dashboard, and external
watchdog navigation. The external watchdog links API-024A only for its existing
monitoring-response contract; it has an explicit **feature-level specification
gap** for relay recovery, identity, maintenance, cooldown, timezone and uptime
policy. No FR/AC/TEST IDs have been invented. FR-014 is ESP32 recovery and must
not be reused as an external-Pi relay specification.

### Versioned evidence

An evidence item has `id`, `scope` (`historical` or `candidate`), ISO date,
40-character lowercase `commit`, `command` (or exact named manual procedure),
`outcome`, `notes`, `source` references, and an `artifact` identifier and/or
`dirty_tree_sha256`. Outcomes: `pass`, `fail`, `qualified`, `reported-pass`,
`not-run`. Duplicate IDs, unknown outcomes/scopes, missing version/command,
and dangling evidence links fail validation. Provenance syntax is a minimum
check, not authentication of an artifact or proof an outcome is truthful.

Use `reported-pass` for a versioned historical narrative without a registered
raw transcript, `qualified` for limitations/warnings, and `not-run` for an
unexecuted procedure. The historical build-2026080703 record identifies its
release commit and binary digest and explicitly limits what was reported.
Its unchanged recovery path reused earlier evidence; it is not represented as
a newly executed full bench checklist. No historical outcome verifies this
dirty tree. The pre-phase static-analysis observation is limited: PlatformIO
reported success/exit 0 but cppcheck emitted a HIGH ArduinoJson preprocessing
error; never describe it as clean static analysis.

`provenance.files_sha256` snapshots the reviewed reference contents, including
existing dirty files, without storing their local identifiers/contents. These
hashes are preserved review provenance, **not a freshness gate**: later edits
do not silently rewrite history during report generation. A maintainer must
review changed mappings and deliberately update/add snapshots. No private
runtime config, databases, signing keys, environment files, host inventory, or
absolute host paths belong in the register/evidence. No live state was read
for this inventory.

## Phase-1 boundaries and maintenance

The check establishes inventory/link/reference/report integrity, not test
adequacy or current product verification. It does not enforce a closed gap
baseline, reject new product gaps in CI, change CI branch filters, archive
firmware artifacts, run browser/hardware tests, verify evidence against Git
objects, compare snapshot hashes to current files, or cryptographically
verify signatures. Those stronger gates remain later review units.

Known gaps remain visible, including collector ID/topic checking, obsolete
retained-telemetry wording, manual tabs versus rotation, incomplete real ingest,
mocked staging signatures, missing symlink corpus, deployment/static-asset
architecture discrepancies, API build-number/route/CLI discrepancies, and the
external watchdog specification gap. No such gap is repaired by this phase.

Maintain the JSON by reviewing a definition, locating genuine implementation
and verification references, recording independent assessments, and documenting
any missing link without guessing. Regenerate the Markdown and run `check`.
Record exact candidate fingerprints and actual outcomes separately when checks
are executed; never upgrade status merely because a node collects.

The single small stdlib tool intentionally keeps inventory, validation and
rendering together for this foundational review unit (slightly over the
approximate 400-line maintainability target). Its separately tested functions
have no application/runtime import dependency; split only when future checker
policy makes that boundary useful rather than restructuring application code
in Phase 1.
