# Traceability register

Generated from `specs/traceability.json`; do not edit.

Integrity of mappings is not product compliance. Available verification methods
are not recorded passes. Unknown is not missing. Historical evidence is not current.

Requirements: 176

- family: AC=37, API=22, DATA=11, FR=39, NFR=14, SEC=16, TECH=14, TEST=23
- lifecycle: active=176
- implementation: implemented=30, missing=3, partial=51, unknown=92
- verification: automated=80, manual=35, mixed=33, unverified=28
- Open gap records: insufficient-evidence=211, missing-implementation=22, missing-mapping=22, missing-test=13, policy-ambiguity=5, specification-gap=1

## Features

### Feature: acl

Requirements: [AC-033](#ac-033), [AC-034](#ac-034), [FR-042](#fr-042), [SEC-001](#sec-001), [SEC-002](#sec-002), [SEC-003](#sec-003), [SEC-004](#sec-004), [TEST-013](#test-013), [TEST-023](#test-023), [TEST-033](#test-033)

Navigate to requirement records for precise mapped portions and open gaps; this feature index is not a compliance aggregate.

- Recorded evidence: none

### Feature: dashboard

Requirements: [AC-010](#ac-010), [AC-011](#ac-011), [AC-018](#ac-018), [API-020](#api-020), [API-021](#api-021), [API-022](#api-022), [FR-030](#fr-030), [FR-031](#fr-031), [FR-032](#fr-032), [FR-034](#fr-034), [TEST-007](#test-007), [TEST-021](#test-021), [TEST-022](#test-022)

Navigate to requirement records for precise mapped portions and open gaps; this feature index is not a compliance aggregate.

- Recorded evidence: none

### Feature: dedupe

Requirements: [AC-005](#ac-005), [AC-008](#ac-008), [DATA-001](#data-001), [FR-015](#fr-015), [FR-024](#fr-024), [TEST-002](#test-002), [TEST-020](#test-020)

Navigate to requirement records for precise mapped portions and open gaps; this feature index is not a compliance aggregate.

- Recorded evidence: none

### Feature: external-watchdog

Requirements: [API-024A](#api-024a)

API-024A defines monitoring response fields only. It does not define relay recovery, target identity, cooldown, maintenance inhibition, timezone import or uptime policy. FR-014 is ESP32 recovery, not the separate Pi watchdog. Available tests cover only cooldown and imported event annotations; no live GPIO/relay operation performed.

- Source: `app/iot_home/db.py` :: `record_monitoring_event`
- Source: `app/iot_home/post_reboot_check.py` :: `annotate_watchdog_event`
- Source: `app/iot_home/post_reboot_check.py` :: `import_watchdog_events`
- Source: `tools/pi_watchdog.py` :: `dashboard_health`
- Source: `tools/pi_watchdog.py` :: `main`
- Source: `tools/pi_watchdog.py` :: `recovery_cooldown_elapsed`
- Available pytest: `tests/test_pi_watchdog.py::test_first_recovery_is_not_blocked_by_startup_uptime` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_pi_watchdog.py::test_repeated_recovery_waits_for_cooldown` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_post_reboot_check.py::test_import_watchdog_event_records_target_uptime` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Manual procedure/contract: `docs/operations-runbook.md` / ## Pi3 External Watchdog
- Recorded evidence: none
- OPEN **insufficient-evidence**: Historical relay narrative and current unit mappings do not establish safe complete relay behavior for this dirty candidate. Follow-up: Phase 4: add isolated selected-policy tests; hardware relay exercise needs separate explicit approval.
- OPEN **specification-gap**: External Pi relay watchdog recovery and monitoring-event semantics lack dedicated normative FR/AC/TEST IDs. API-024A alone is not a relay safety contract. Follow-up: Phase 2: specify watchdog relay guardrails/cooldown, target identity, maintenance, timezone/uptime evidence and acceptance/test contracts without inventing IDs here.

### Feature: sensor-health

Requirements: [API-021](#api-021), [DATA-001](#data-001), [DATA-002](#data-002), [FR-030](#fr-030), [FR-030a](#fr-030a)

Navigate to requirement records for precise mapped portions and open gaps; this feature index is not a compliance aggregate.

- Recorded evidence: none

### Feature: weather

Requirements: [AC-019A](#ac-019a), [API-024B](#api-024b), [DATA-011](#data-011), [FR-032](#fr-032)

Navigate to requirement records for precise mapped portions and open gaps; this feature index is not a compliance aggregate.

- Recorded evidence: none
- OPEN **missing-mapping**: Weather has API-024B/AC-019A and exact Python tests, but no dedicated normative TEST heading/link. Follow-up: Phase 2: establish weather acceptance/test contract without inventing an ID in this register.

## Requirements

### AC-001

**AC-001** (FR-002…FR-006)

Definition: `specs/08-acceptance-criteria.md:9`

lifecycle: **active** | implementation: **unknown** | verification: **manual**

AC: none
TEST: TEST-030
Incoming links: FR-002, FR-003, FR-004, FR-005, FR-006
Features: none

Sampling cadence and radio/sensor behavior require the exact physical candidate; native filter tests do not prove cadence.

- Source: `firmware/src/main.cpp` :: `acceptSensorReading`
- Source: `firmware/src/main.cpp` :: `loop`
- Manual procedure/contract: `docs/operations-runbook.md` / ## OTA Rollout
- Recorded evidence: release-2026080703-reported-bench
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### AC-002

**AC-002** (FR-004)

Definition: `specs/08-acceptance-criteria.md:27`

lifecycle: **active** | implementation: **unknown** | verification: **automated**

AC: none
TEST: TEST-010
Incoming links: FR-004
Features: none

Native state-machine tests cover candidate confirmation, not physical DHT22 behavior.

- Source: `firmware/lib/sensor_core/sensor_core.cpp` :: `SensorFilter::accept`
- Available native: `native` / `firmware/test/test_sensor_core/test_main.cpp` :: `test_filter_requires_three_consistent_outliers`
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### AC-003

**AC-003** (FR-007, API-001)

Definition: `specs/08-acceptance-criteria.md:32`

lifecycle: **active** | implementation: **unknown** | verification: **manual**

AC: none
TEST: TEST-020
Incoming links: API-001, FR-007
Features: none

Firmware publish path is mapped; retain=false inspection is not a new broker observation. FR-007 parenthetical still incorrectly describes current retained behavior.

- Source: `app/iot_home/mqtt_schema.py`
- Source: `firmware/src/main.cpp` :: `publishTelemetry`
- Manual procedure/contract: `docs/operations-runbook.md` / ## OTA Rollout
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### AC-004

**AC-004** (FR-020, FR-021, FR-023)

Definition: `specs/08-acceptance-criteria.md:37`

lifecycle: **active** | implementation: **unknown** | verification: **automated**

AC: none
TEST: TEST-001, TEST-020
Incoming links: FR-020, FR-021, FR-023
Features: none

Service test uses a fake MQTT client. Current validation covers required fields/ranges/seq, not topic identity or the SEC-012 ID regex.

- Source: `app/iot_home/collector.py` :: `main.on_connect`
- Source: `app/iot_home/collector.py` :: `main.on_message`
- Source: `app/iot_home/collector.py` :: `validate_status`
- Source: `app/iot_home/collector.py` :: `validate_telemetry`
- Available pytest: `tests/test_collector.py::test_main_processes_messages_reconnects_and_samples_temperature` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_collector.py::test_validate_status_rejects_invalid_payloads[payload0-missing status field]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_collector.py::test_validate_status_rejects_invalid_payloads[payload1-invalid]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_collector.py::test_validate_telemetry_accepts_range_edges` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_collector.py::test_validate_telemetry_rejects_invalid_payloads[payload0-missing telemetry fields]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_collector.py::test_validate_telemetry_rejects_invalid_payloads[payload1-temperature out of range]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_collector.py::test_validate_telemetry_rejects_invalid_payloads[payload2-humidity out of range]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_collector.py::test_validate_telemetry_rejects_invalid_payloads[payload3-could not convert]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_collector.py::test_validate_telemetry_rejects_invalid_payloads[payload4-missing telemetry fields: seq]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_collector.py::test_validate_telemetry_rejects_invalid_payloads[payload5-invalid telemetry seq]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### AC-005

**AC-005** (FR-024, DATA-001)

Definition: `specs/08-acceptance-criteria.md:43`

lifecycle: **active** | implementation: **unknown** | verification: **automated**

AC: none
TEST: TEST-002, TEST-020
Incoming links: DATA-001, FR-024
Features: dedupe

Covers dedupe, sentinel exemption, and lossless legacy duplicate handling at the SQLite boundary; not real MQTT redelivery.

- Source: `app/iot_home/db.py` :: `record_telemetry`
- Source: `app/iot_home/migrations/002_readings_dedupe.sql`
- Available pytest: `tests/test_db.py::test_record_telemetry_dedupes_repeated_device_seq_datetime` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_db_migrations.py::test_database_unique_index_and_recording_enforce_dedupe_contract` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_db_migrations.py::test_version_one_migration_preserves_legacy_duplicates_and_indexes_canonical_row` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### AC-006

**AC-006** (FR-022)

Definition: `specs/08-acceptance-criteria.md:47`

lifecycle: **active** | implementation: **missing** | verification: **unverified**

AC: none
TEST: TEST-001
Incoming links: FR-022
Features: none

Mapped inspection sites, not an enforcing implementation: handler dispatches by suffix and never compares payload ID to topic segment.

- Source: `app/iot_home/collector.py` :: `main.on_message`
- Source: `app/iot_home/mqtt_schema.py` :: `device_id_from_topic`
- Recorded evidence: none
- OPEN **insufficient-evidence**: No executable verification or precise manual procedure registered. This is not proof that the feature is absent. Follow-up: Phase 4: establish a suitable verification method and versioned result.
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **missing-implementation**: Collector handler does not enforce topic/payload identity equality. Follow-up: Phase 3: add mismatch/malformed topic rejection before all writes with synthetic fixtures.
- OPEN **missing-test**: No collected test currently asserts rejection of topic/payload mismatch. Follow-up: Phase 3: add identity regression cases to collector tests.

### AC-007

**AC-007** (FR-008)

Definition: `specs/08-acceptance-criteria.md:51`

lifecycle: **active** | implementation: **unknown** | verification: **mixed**

AC: none
TEST: TEST-020
Incoming links: FR-008
Features: none

Status persistence has unit coverage; real LWT timing is not proved by that test.

- Source: `app/iot_home/db.py` :: `record_status`
- Source: `firmware/src/main.cpp` :: `connectMqtt`
- Source: `firmware/src/main.cpp` :: `publishStatus`
- Available pytest: `tests/test_db.py::test_status_without_timestamp_preserves_last_seen` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Manual procedure/contract: `docs/operations-runbook.md` / ## OTA Rollout
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### AC-008

**AC-008** (FR-015 amendment, FR-024) *(added 2026-07-02)*

Definition: `specs/08-acceptance-criteria.md:55`

lifecycle: **active** | implementation: **unknown** | verification: **automated**

AC: none
TEST: TEST-002
Incoming links: FR-015, FR-024
Features: dedupe

The DB test explicitly covers repeated pre-NTP sentinel rows; it does not test the NTP service.

- Source: `app/iot_home/db.py` :: `record_telemetry`
- Source: `firmware/src/main.cpp` :: `isoTimestamp`
- Available pytest: `tests/test_db_migrations.py::test_database_unique_index_and_recording_enforce_dedupe_contract` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### AC-009

**AC-009** (FR-021) *(added 2026-07-02)*

Definition: `specs/08-acceptance-criteria.md:60`

lifecycle: **active** | implementation: **unknown** | verification: **automated**

AC: none
TEST: TEST-001
Incoming links: FR-021
Features: none

Service test uses a fake MQTT client. Current validation covers required fields/ranges/seq, not topic identity or the SEC-012 ID regex.

- Source: `app/iot_home/collector.py` :: `main.on_connect`
- Source: `app/iot_home/collector.py` :: `main.on_message`
- Source: `app/iot_home/collector.py` :: `validate_status`
- Source: `app/iot_home/collector.py` :: `validate_telemetry`
- Available pytest: `tests/test_collector.py::test_main_processes_messages_reconnects_and_samples_temperature` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_collector.py::test_validate_status_rejects_invalid_payloads[payload0-missing status field]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_collector.py::test_validate_status_rejects_invalid_payloads[payload1-invalid]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_collector.py::test_validate_telemetry_accepts_range_edges` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_collector.py::test_validate_telemetry_rejects_invalid_payloads[payload0-missing telemetry fields]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_collector.py::test_validate_telemetry_rejects_invalid_payloads[payload1-temperature out of range]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_collector.py::test_validate_telemetry_rejects_invalid_payloads[payload2-humidity out of range]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_collector.py::test_validate_telemetry_rejects_invalid_payloads[payload3-could not convert]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_collector.py::test_validate_telemetry_rejects_invalid_payloads[payload4-missing telemetry fields: seq]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_collector.py::test_validate_telemetry_rejects_invalid_payloads[payload5-invalid telemetry seq]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### AC-009a

**AC-009a** (FR-016) *(added 2026-07-12)*

Definition: `specs/08-acceptance-criteria.md:64`

lifecycle: **active** | implementation: **unknown** | verification: **manual**

AC: none
TEST: TEST-043
Incoming links: FR-016
Features: none

Negative LED behavior needs physical observation/source review; mapping entry points is not proof of absence.

- Source: `firmware/src/main.cpp` :: `connectMqtt`
- Source: `firmware/src/main.cpp` :: `publishTelemetry`
- Manual procedure/contract: `docs/decision-record.md` / ## DR-020: Disable Firmware-Driven Onboard LED Activity
- Manual procedure/contract: `docs/operations-runbook.md` / ## OTA Rollout
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### AC-010

**AC-010** (FR-030, API-021)

Definition: `specs/08-acceptance-criteria.md:72`

lifecycle: **active** | implementation: **unknown** | verification: **automated**

AC: none
TEST: TEST-022
Incoming links: API-021, FR-030
Features: dashboard

Mapping supports presentation and data-shape portions only; target latency/fleet-size criterion and full response field contract are not established.

- Source: `app/iot_home/dashboard.py` :: `device_stability`
- Source: `app/iot_home/dashboard.py` :: `page`
- Source: `app/iot_home/dashboard.py` :: `row_to_dict`
- Source: `app/iot_home/db.py` :: `latest_readings`
- Available pytest: `tests/test_dashboard.py::test_dashboard_page_keeps_attic_and_thermal_sorting_contract` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_db.py::test_latest_readings_counts_recent_sequence_resets` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### AC-011

**AC-011** (FR-031)

Definition: `specs/08-acceptance-criteria.md:77`

lifecycle: **active** | implementation: **unknown** | verification: **automated**

AC: none
TEST: TEST-022
Incoming links: FR-031
Features: dashboard

Fresh status does not refresh old telemetry: dedicated collected regression test.

- Source: `app/iot_home/dashboard.py` :: `row_to_dict`
- Available pytest: `tests/test_dashboard.py::test_latest_staleness_uses_telemetry_age_not_status_age` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### AC-012

**AC-012** (FR-032, API-022, SEC-012)

Definition: `specs/08-acceptance-criteria.md:81`

lifecycle: **active** | implementation: **unknown** | verification: **automated**

AC: none
TEST: TEST-021
Incoming links: API-022, FR-032, SEC-012
Features: none

HTTP bounds and generated JS contract assertions exist; not a rendered browser interaction test.

- Source: `app/iot_home/dashboard.py` :: `page`
- Source: `app/iot_home/dashboard.py` :: `query_int`
- Source: `app/iot_home/db.py` :: `reading_history`
- Available pytest: `tests/test_dashboard.py::test_dashboard_page_keeps_attic_and_thermal_sorting_contract` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_dashboard.py::test_dashboard_read_routes_and_static_assets` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_db.py::test_reading_history_bounds_limit_and_hours` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### AC-013

**AC-013** (SEC-011)

Definition: `specs/08-acceptance-criteria.md:85`

lifecycle: **active** | implementation: **partial** | verification: **unverified**

AC: none
TEST: none
Incoming links: SEC-011
Features: none

Page text APIs/source are mapped; malicious-location browser execution/encoding scenario is not established by existing string-presence tests.

- Source: `app/iot_home/dashboard.py` :: `page`
- Recorded evidence: none
- OPEN **insufficient-evidence**: No executable verification or precise manual procedure registered. This is not proof that the feature is absent. Follow-up: Phase 4: establish a suitable verification method and versioned result.
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **missing-test**: No rendered malicious-location/XSS browser scenario identified. Follow-up: Phase 4: pin literal rendering in browser without public/live inputs.

### AC-014

**AC-014** (SEC-009)

Definition: `specs/08-acceptance-criteria.md:90`

lifecycle: **active** | implementation: **unknown** | verification: **automated**

AC: none
TEST: TEST-021
Incoming links: SEC-009
Features: none

HTTP auth and explicit unauthenticated-read deployment option mapped, not live credential inspection.

- Source: `app/iot_home/dashboard.py` :: `Handler.do_POST`
- Source: `app/iot_home/dashboard.py` :: `basic_request_authorized`
- Source: `app/iot_home/dashboard.py` :: `main`
- Available pytest: `tests/test_dashboard.py::test_basic_auth_uses_configured_credentials` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_dashboard.py::test_dashboard_read_auth_floorplan_error_and_empty_system` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_dashboard.py::test_location_writes_require_auth_and_preserve_concurrent_updates` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_dashboard.py::test_main_requires_firmware_key_and_admin_credentials` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### AC-015

**AC-015** (SEC-010, TEST-021)

Definition: `specs/08-acceptance-criteria.md:96`

lifecycle: **active** | implementation: **partial** | verification: **automated**

AC: none
TEST: TEST-021
Incoming links: SEC-010
Features: none

HTTP fixture exercises real local handler; exact symlink-escape scenario is not currently covered.

- Source: `app/iot_home/dashboard.py` :: `Handler.serve_firmware`
- Source: `app/iot_home/dashboard.py` :: `Handler.serve_static_file`
- Available pytest: `tests/test_dashboard.py::test_dashboard_read_routes_and_static_assets` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_dashboard.py::test_firmware_route_requires_correct_capability_key` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **missing-test**: Dedicated real HTTP symlink escape and full encoded traversal corpus are not present in collected tests. Follow-up: Phase 4: add filesystem symlink and encoded traversal regression cases; do not assume vulnerability.

### AC-016

**AC-016** (SEC-009) *(added 2026-07-02)*

Definition: `specs/08-acceptance-criteria.md:101`

lifecycle: **active** | implementation: **unknown** | verification: **automated**

AC: none
TEST: TEST-021
Incoming links: SEC-009
Features: none

HTTP auth and explicit unauthenticated-read deployment option mapped, not live credential inspection.

- Source: `app/iot_home/dashboard.py` :: `Handler.do_POST`
- Source: `app/iot_home/dashboard.py` :: `basic_request_authorized`
- Source: `app/iot_home/dashboard.py` :: `main`
- Available pytest: `tests/test_dashboard.py::test_basic_auth_uses_configured_credentials` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_dashboard.py::test_dashboard_read_auth_floorplan_error_and_empty_system` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_dashboard.py::test_location_writes_require_auth_and_preserve_concurrent_updates` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_dashboard.py::test_main_requires_firmware_key_and_admin_credentials` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### AC-017

**AC-017** (SEC-016) *(added 2026-07-02)*

Definition: `specs/08-acceptance-criteria.md:107`

lifecycle: **active** | implementation: **unknown** | verification: **automated**

AC: none
TEST: TEST-021
Incoming links: SEC-016
Features: none

Definition inventoried; implementation and verification scope not investigated beyond explicit references.

- Source: `app/iot_home/dashboard.py` :: `Handler.log_message`
- Source: `app/iot_home/dashboard.py` :: `firmware_request_authorized`
- Source: `app/iot_home/publish_ota.py` :: `firmware_download_url`
- Available pytest: `tests/test_dashboard.py::test_dashboard_access_log_redacts_query_string` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_dashboard.py::test_firmware_route_requires_correct_capability_key` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_publish_ota.py::test_firmware_download_url_requires_and_encodes_key` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### AC-018

**AC-018** (FR-030, FR-032) *(added 2026-07-10)*

Definition: `specs/08-acceptance-criteria.md:112`

lifecycle: **active** | implementation: **unknown** | verification: **automated**

AC: none
TEST: TEST-007
Incoming links: FR-030, FR-032
Features: dashboard

HTTP bounds and generated JS contract assertions exist; not a rendered browser interaction test.

- Source: `app/iot_home/dashboard.py` :: `page`
- Source: `app/iot_home/dashboard.py` :: `query_int`
- Source: `app/iot_home/db.py` :: `reading_history`
- Available pytest: `tests/test_dashboard.py::test_dashboard_page_keeps_attic_and_thermal_sorting_contract` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_dashboard.py::test_dashboard_read_routes_and_static_assets` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_db.py::test_reading_history_bounds_limit_and_hours` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### AC-019

**AC-019** (FR-038, DATA-011) *(added 2026-08-04)*

Definition: `specs/08-acceptance-criteria.md:119`

lifecycle: **active** | implementation: **unknown** | verification: **automated**

AC: none
TEST: none
Incoming links: DATA-011, FR-038
Features: none

Definition inventoried; implementation and verification scope not investigated beyond explicit references.

- Source: `app/iot_home/collector.py` :: `main`
- Source: `app/iot_home/collector.py` :: `read_pi_temperature_f`
- Source: `app/iot_home/dashboard.py` :: `Handler.do_GET`
- Source: `app/iot_home/db.py` :: `record_system_metric`
- Available pytest: `tests/test_collector.py::test_main_processes_messages_reconnects_and_samples_temperature` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_collector_deployment.py::test_read_pi_temperature_f` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_dashboard.py::test_dashboard_read_routes_and_static_assets` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### AC-019A

**AC-019A** (FR-032, API-024B) *(added 2026-08-21)*

Definition: `specs/08-acceptance-criteria.md:124`

lifecycle: **active** | implementation: **unknown** | verification: **automated**

AC: none
TEST: none
Incoming links: API-024B, FR-032
Features: weather

Collector test mocks internet fetch, HTTP route test uses stored temporary metrics. Not a current internet-weather service pass.

- Source: `app/iot_home/collector.py` :: `main`
- Source: `app/iot_home/dashboard.py` :: `Handler.do_GET`
- Source: `app/iot_home/dashboard.py` :: `weather_row_to_dict`
- Source: `app/iot_home/db.py` :: `system_metric_history`
- Source: `app/iot_home/weather.py` :: `fetch_weather_temperature_f`
- Available pytest: `tests/test_collector.py::test_main_samples_weather_when_configured` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_dashboard.py::test_weather_routes_use_stored_metric_history` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### AC-020

**AC-020** (FR-009, API-012)

Definition: `specs/08-acceptance-criteria.md:135`

lifecycle: **active** | implementation: **unknown** | verification: **manual**

AC: none
TEST: TEST-030
Incoming links: API-012, FR-009
Features: none

Typed retained configuration handler and release procedure mapped; physical apply/reject/reset remains hardware verification.

- Source: `firmware/src/main.cpp` :: `applyConfigPayload`
- Source: `firmware/src/main.cpp` :: `publishConfigResponse`
- Manual procedure/contract: `docs/operations-runbook.md` / ## OTA Rollout
- Recorded evidence: release-2026080703-reported-bench
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### AC-021

**AC-021** (FR-009)

Definition: `specs/08-acceptance-criteria.md:145`

lifecycle: **active** | implementation: **unknown** | verification: **manual**

AC: none
TEST: TEST-030
Incoming links: FR-009
Features: none

Typed retained configuration handler and release procedure mapped; physical apply/reject/reset remains hardware verification.

- Source: `firmware/src/main.cpp` :: `applyConfigPayload`
- Source: `firmware/src/main.cpp` :: `publishConfigResponse`
- Manual procedure/contract: `docs/operations-runbook.md` / ## OTA Rollout
- Recorded evidence: release-2026080703-reported-bench
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### AC-030

**AC-030** (FR-010, FR-011, FR-040)

Definition: `specs/08-acceptance-criteria.md:155`

lifecycle: **active** | implementation: **unknown** | verification: **manual**

AC: none
TEST: TEST-030
Incoming links: FR-010, FR-011, FR-040
Features: none

Use exact release artifact plus signed OTA hardware checklist; historical reports are not dirty-tree verification.

- Source: `firmware/src/main.cpp` :: `applyCommandPayload`
- Source: `firmware/src/main.cpp` :: `performOtaUpdate`
- Manual procedure/contract: `docs/operations-runbook.md` / ## OTA Rollout
- Recorded evidence: release-2026080703-reported-bench
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### AC-031

**AC-031** (FR-011)

Definition: `specs/08-acceptance-criteria.md:165`

lifecycle: **active** | implementation: **unknown** | verification: **manual**

AC: none
TEST: TEST-030
Incoming links: FR-011
Features: none

Use exact release artifact plus signed OTA hardware checklist; historical reports are not dirty-tree verification.

- Source: `firmware/src/main.cpp` :: `applyCommandPayload`
- Source: `firmware/src/main.cpp` :: `performOtaUpdate`
- Manual procedure/contract: `docs/operations-runbook.md` / ## OTA Rollout
- Recorded evidence: release-2026080703-reported-bench
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### AC-032

**AC-032** (FR-012, SEC-006)

Definition: `specs/08-acceptance-criteria.md:177`

lifecycle: **active** | implementation: **unknown** | verification: **manual**

AC: none
TEST: TEST-030
Incoming links: FR-012, SEC-006
Features: none

Use exact release artifact plus signed OTA hardware checklist; historical reports are not dirty-tree verification.

- Source: `firmware/src/main.cpp` :: `applyCommandPayload`
- Source: `firmware/src/main.cpp` :: `performOtaUpdate`
- Manual procedure/contract: `docs/operations-runbook.md` / ## OTA Rollout
- Recorded evidence: release-2026080703-reported-bench
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### AC-032a

**AC-032a** (FR-016, TEST-043) *(added 2026-07-12)*

Definition: `specs/08-acceptance-criteria.md:189`

lifecycle: **active** | implementation: **unknown** | verification: **manual**

AC: none
TEST: TEST-043
Incoming links: FR-016
Features: none

Negative LED behavior needs physical observation/source review; mapping entry points is not proof of absence.

- Source: `firmware/src/main.cpp` :: `connectMqtt`
- Source: `firmware/src/main.cpp` :: `publishTelemetry`
- Manual procedure/contract: `docs/decision-record.md` / ## DR-020: Disable Firmware-Driven Onboard LED Activity
- Manual procedure/contract: `docs/operations-runbook.md` / ## OTA Rollout
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### AC-033

**AC-033** (SEC-003)

Definition: `specs/08-acceptance-criteria.md:203`

lifecycle: **active** | implementation: **unknown** | verification: **mixed**

AC: none
TEST: TEST-023
Incoming links: SEC-003
Features: acl

ACL matrix launches an isolated authenticated real Mosquitto; it is not collector ingest, physical TLS verification, or proof every deployed listener/device has migrated.

- Source: `deploy/mosquitto/iot-home-per-device.acl`
- Source: `scripts/configure_mosquitto_tls_acl.sh`
- Available pytest: `tests/test_mqtt_acl.py::test_broker_acl_matrix_enforces_device_collector_and_admin_roles` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_mqtt_acl.py::test_tls_installer_uses_tested_acl_without_replacing_interim_acl` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Manual procedure/contract: `docs/security-hardening.md` / ## MQTT TLS And ACLs
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### AC-034

**AC-034** (FR-042, SEC-001, SEC-002, API-034)

Definition: `specs/08-acceptance-criteria.md:210`

lifecycle: **active** | implementation: **unknown** | verification: **mixed**

AC: none
TEST: TEST-033
Incoming links: API-034, FR-042, SEC-001, SEC-002
Features: acl

Host fake serial and native typed-profile tests do not prove radio TLS or fleet migration; compiled shared migration fallback remains.

- Source: `app/iot_home/provision_mqtt.py` :: `build_profile`
- Source: `app/iot_home/provision_mqtt.py` :: `provision`
- Source: `app/iot_home/provision_mqtt.py` :: `read_password_file`
- Source: `firmware/lib/mqtt_provisioning/mqtt_provisioning.cpp` :: `parse_profile`
- Source: `firmware/src/main.cpp` :: `clearMqttProfile`
- Source: `firmware/src/main.cpp` :: `storeMqttProfile`
- Source: `scripts/add_mqtt_device_user.sh`
- Available pytest: `tests/test_provision_mqtt.py::test_password_file_requires_private_permissions` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_provision_mqtt.py::test_profile_json_is_typed_bounded_and_secret_is_not_in_repr` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_provision_mqtt.py::test_provision_waits_for_ready_and_sends_one_secret_bearing_command` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available native: `native` / `firmware/test/test_mqtt_provisioning/test_main.cpp` :: `test_tls_and_ca_are_required`
- Available native: `native` / `firmware/test/test_mqtt_provisioning/test_main.cpp` :: `test_username_must_equal_device_identity`
- Available native: `native` / `firmware/test/test_mqtt_provisioning/test_main.cpp` :: `test_valid_tls_profile_parses`
- Manual procedure/contract: `docs/operations-runbook.md` / ## USB Per-Device MQTT TLS Provisioning
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### AC-040

**AC-040** (FR-044, DATA-007, TEST-030)

Definition: `specs/08-acceptance-criteria.md:231`

lifecycle: **active** | implementation: **unknown** | verification: **manual**

AC: none
TEST: TEST-030, TEST-031
Incoming links: DATA-007, FR-044
Features: none

Backup export/integrity/gzip and restore procedures mapped; pruning retention and signing-key exclusion are not demonstrated by mapping.

- Source: `scripts/backup_sqlite.sh`
- Source: `scripts/restic_iot_backup.sh`
- Manual procedure/contract: `docs/backup-runbook.md` / ## Restore Check
- Manual procedure/contract: `docs/backup-runbook.md` / ### Restore Test
- Manual procedure/contract: `docs/operations-runbook.md` / ## Backup Check
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### AC-040a

**AC-040a** (FR-044, DATA-007, TEST-030)

Definition: `specs/08-acceptance-criteria.md:236`

lifecycle: **active** | implementation: **unknown** | verification: **manual**

AC: none
TEST: TEST-030, TEST-031
Incoming links: DATA-007, FR-044
Features: none

Backup export/integrity/gzip and restore procedures mapped; pruning retention and signing-key exclusion are not demonstrated by mapping.

- Source: `scripts/backup_sqlite.sh`
- Source: `scripts/restic_iot_backup.sh`
- Manual procedure/contract: `docs/backup-runbook.md` / ## Restore Check
- Manual procedure/contract: `docs/backup-runbook.md` / ### Restore Test
- Manual procedure/contract: `docs/operations-runbook.md` / ## Backup Check
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### AC-041

**AC-041** (NFR-007, DATA-005)

Definition: `specs/08-acceptance-criteria.md:242`

lifecycle: **active** | implementation: **unknown** | verification: **mixed**

AC: none
TEST: TEST-005
Incoming links: DATA-005, NFR-007
Features: none

Temporary-database preservation and capacity assertions exist; they are not a live maintenance pass.

- Source: `app/iot_home/db_maintenance.py` :: `maintain_database`
- Source: `scripts/install_db_maintenance_timer.sh`
- Available pytest: `tests/test_db_maintenance.py::test_maintenance_preserves_rows_and_checks_backup` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_db_maintenance.py::test_maintenance_reports_capacity_and_stale_backup_alerts` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Manual procedure/contract: `docs/operations-runbook.md` / ## Backup Check
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### AC-042

**AC-042** (NFR-008)

Definition: `specs/08-acceptance-criteria.md:247`

lifecycle: **active** | implementation: **partial** | verification: **unverified**

AC: none
TEST: TEST-032
Incoming links: NFR-008
Features: none

Tracked installer/units are still machine-specific rather than parameterized generated templates; no fresh image drill.

- Source: `deploy/systemd/iot-home-collector.service`
- Source: `deploy/systemd/iot-home-dashboard.service`
- Source: `scripts/install_systemd_services.sh`
- Recorded evidence: none
- OPEN **insufficient-evidence**: No executable verification or precise manual procedure registered. This is not proof that the feature is absent. Follow-up: Phase 4: establish a suitable verification method and versioned result.
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **missing-implementation**: Tracked installer/units still contain fixed machine paths/users; no template generator established. Follow-up: Phase 2: record deployment discrepancy and create separately scoped parameterization task.

### AC-043

**AC-043** (NFR-005)

Definition: `specs/08-acceptance-criteria.md:253`

lifecycle: **active** | implementation: **unknown** | verification: **automated**

AC: none
TEST: none
Incoming links: NFR-005
Features: none

WAL/dedupe and service units mapped. Random-kill under load plus restart scenario is not covered by the dedupe test.

- Source: `app/iot_home/db.py` :: `connect`
- Source: `deploy/systemd/iot-home-collector.service`
- Source: `deploy/systemd/iot-home-dashboard.service`
- Available pytest: `tests/test_db_migrations.py::test_database_unique_index_and_recording_enforce_dedupe_contract` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### AC-044

**AC-044** (FR-014, NFR-006)

Definition: `specs/08-acceptance-criteria.md:258`

lifecycle: **active** | implementation: **unknown** | verification: **manual**

AC: none
TEST: TEST-030
Incoming links: FR-014, NFR-006
Features: none

Device recovery is distinct from the separate relay watchdog. Historical prose reports outage and accelerated safety-reboot exercises; no new hardware run.

- Source: `firmware/src/main.cpp` :: `deviceSafetyRebootDelayMs`
- Source: `firmware/src/main.cpp` :: `maintainRecoveryTimers`
- Source: `firmware/src/main.cpp` :: `maintainWifi`
- Source: `firmware/src/main.cpp` :: `restartForRecovery`
- Manual procedure/contract: `docs/operations-runbook.md` / ## OTA Rollout
- Manual procedure/contract: `docs/progress-log.md` / ## Recovery Firmware Bench Gate
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### AC-044a

**AC-044a** (FR-014, NFR-006) *(added 2026-07-24)*

Definition: `specs/08-acceptance-criteria.md:262`

lifecycle: **active** | implementation: **unknown** | verification: **manual**

AC: none
TEST: TEST-030
Incoming links: FR-014, NFR-006
Features: none

Device recovery is distinct from the separate relay watchdog. Historical prose reports outage and accelerated safety-reboot exercises; no new hardware run.

- Source: `firmware/src/main.cpp` :: `deviceSafetyRebootDelayMs`
- Source: `firmware/src/main.cpp` :: `maintainRecoveryTimers`
- Source: `firmware/src/main.cpp` :: `maintainWifi`
- Source: `firmware/src/main.cpp` :: `restartForRecovery`
- Manual procedure/contract: `docs/operations-runbook.md` / ## OTA Rollout
- Manual procedure/contract: `docs/progress-log.md` / ## Recovery Firmware Bench Gate
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### AC-045

**AC-045** (FR-046, DATA-010) *(added 2026-07-05)*

Definition: `specs/08-acceptance-criteria.md:196`

lifecycle: **active** | implementation: **unknown** | verification: **mixed**

AC: none
TEST: TEST-043
Incoming links: DATA-010, FR-046
Features: none

Unit tests cover recording/cooldown and no collector command authority, not an OTA release result.

- Source: `app/iot_home/collector.py` :: `maybe_record_deployment`
- Source: `app/iot_home/db.py` :: `recent_deployment_attempt_exists`
- Source: `app/iot_home/db.py` :: `record_deployment_attempt`
- Available pytest: `tests/test_collector_deployment.py::test_mismatch_records_attempt_for_operator_action` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_collector_deployment.py::test_recent_attempt_suppresses_duplicate_deployment` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Manual procedure/contract: `docs/decision-record.md` / ## DR-022: Keep MQTT OTA Publication Operator-Only
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### API-001

**API-001 — Topic scheme** `MUST`

Definition: `specs/07-api-interface-requirements.md:5`

lifecycle: **active** | implementation: **unknown** | verification: **manual**

AC: AC-003
TEST: TEST-020
Incoming links: none
Features: none

Firmware publish path is mapped; retain=false inspection is not a new broker observation. FR-007 parenthetical still incorrectly describes current retained behavior.

- Source: `app/iot_home/mqtt_schema.py`
- Source: `firmware/src/main.cpp` :: `publishTelemetry`
- Manual procedure/contract: `docs/operations-runbook.md` / ## OTA Rollout
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### API-010

**API-010 — Telemetry payload** `MUST`

Definition: `specs/07-api-interface-requirements.md:19`

lifecycle: **active** | implementation: **partial** | verification: **manual**

AC: none
TEST: TEST-001
Incoming links: none
Features: none

Firmware publish path is mapped; retain=false inspection is not a new broker observation. FR-007 parenthetical still incorrectly describes current retained behavior.

- Source: `app/iot_home/mqtt_schema.py`
- Source: `firmware/src/main.cpp` :: `publishTelemetry`
- Manual procedure/contract: `docs/operations-runbook.md` / ## OTA Rollout
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### API-011

**API-011 — Status payload** `MUST`

Definition: `specs/07-api-interface-requirements.md:52`

lifecycle: **active** | implementation: **unknown** | verification: **mixed**

AC: none
TEST: TEST-001
Incoming links: none
Features: none

Status persistence has unit coverage; real LWT timing is not proved by that test.

- Source: `app/iot_home/db.py` :: `record_status`
- Source: `firmware/src/main.cpp` :: `connectMqtt`
- Source: `firmware/src/main.cpp` :: `publishStatus`
- Available pytest: `tests/test_db.py::test_status_without_timestamp_preserves_last_seen` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Manual procedure/contract: `docs/operations-runbook.md` / ## OTA Rollout
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### API-012

**API-012 — Config document & response** `SHOULD` (R3)

Definition: `specs/07-api-interface-requirements.md:59`

lifecycle: **active** | implementation: **unknown** | verification: **manual**

AC: AC-020
TEST: none
Incoming links: none
Features: none

Typed retained configuration handler and release procedure mapped; physical apply/reject/reset remains hardware verification.

- Source: `firmware/src/main.cpp` :: `applyConfigPayload`
- Source: `firmware/src/main.cpp` :: `publishConfigResponse`
- Manual procedure/contract: `docs/operations-runbook.md` / ## OTA Rollout
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### API-013

**API-013 — OTA command** `SHOULD` (R4)

Definition: `specs/07-api-interface-requirements.md:65`

lifecycle: **active** | implementation: **unknown** | verification: **mixed**

AC: none
TEST: TEST-004, TEST-012
Incoming links: none
Features: none

Native signature validators are injected fakes: ordering and rejection tests are not independent cryptographic verification.

- Source: `firmware/lib/ota_manifest/ota_manifest.cpp` :: `validate_download`
- Source: `firmware/lib/ota_manifest/ota_manifest.cpp` :: `validate_preflight`
- Source: `firmware/src/main.cpp` :: `applyCommandPayload`
- Source: `firmware/src/main.cpp` :: `otaMetadataSignatureValid`
- Source: `firmware/src/main.cpp` :: `otaSignatureValid`
- Source: `firmware/src/main.cpp` :: `performOtaUpdate`
- Available native: `native` / `firmware/test/test_ota_manifest/test_main.cpp` :: `test_download_gate_order_is_length_then_sha_then_signature`
- Available native: `native` / `firmware/test/test_ota_manifest/test_main.cpp` :: `test_preflight_gate_order_stops_before_signature_when_earlier_gate_fails`
- Manual procedure/contract: `docs/operations-runbook.md` / ## OTA Rollout
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### API-014

**API-014 — OTA manifest file** `SHOULD` (R4)

Definition: `specs/07-api-interface-requirements.md:121`

lifecycle: **active** | implementation: **unknown** | verification: **automated**

AC: none
TEST: TEST-004
Incoming links: none
Features: none

Staging/signing tests mock subprocess/signature helpers; no real independent ECDSA verification. Runtime signing uses openssl rather than normative cryptography library.

- Source: `app/iot_home/publish_ota.py` :: `sha256_file`
- Source: `app/iot_home/publish_ota.py` :: `sign_firmware`
- Source: `app/iot_home/publish_ota.py` :: `sign_metadata`
- Source: `app/iot_home/publish_ota.py` :: `stage_firmware`
- Available pytest: `tests/test_publish_ota.py::test_main_stages_and_optionally_publishes` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_publish_ota.py::test_sha256_file_hashes_complete_binary` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_publish_ota.py::test_signing_helpers_invoke_openssl_and_return_hex` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_publish_ota.py::test_stage_firmware_copies_binary_and_writes_manifest` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### API-015

**API-015 — OTA status payload** `SHOULD` (R4)

Definition: `specs/07-api-interface-requirements.md:125`

lifecycle: **active** | implementation: **unknown** | verification: **manual**

AC: none
TEST: none
Incoming links: none
Features: none

Definition inventoried; implementation and verification scope not investigated beyond explicit references.

- Source: `firmware/src/main.cpp` :: `publishOtaStatus`
- Manual procedure/contract: `docs/operations-runbook.md` / ## OTA Rollout
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### API-020

**API-020 — `GET /`** `MUST`

Definition: `specs/07-api-interface-requirements.md:136`

lifecycle: **active** | implementation: **partial** | verification: **automated**

AC: none
TEST: none
Incoming links: none
Features: dashboard

Stdlib HTTP exists, but large inline HTML/JS remains; separate static UI/shared MQTT helper targets are unmet.

- Source: `app/iot_home/dashboard.py` :: `Handler.do_GET`
- Source: `app/iot_home/dashboard.py` :: `page`
- Available pytest: `tests/test_dashboard.py::test_dashboard_read_routes_and_static_assets` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **missing-implementation**: Dashboard UI is still a large inline page() string, not packaged static assets. Follow-up: Phase 2: record architecture deviation; separate UI extraction task, not Phase 1 behavior changes.

### API-021

**API-021 — `GET /api/latest`** `MUST`

Definition: `specs/07-api-interface-requirements.md:139`

lifecycle: **active** | implementation: **partial** | verification: **automated**

AC: AC-010
TEST: TEST-002, TEST-022
Incoming links: none
Features: dashboard, sensor-health

Mapping supports presentation and data-shape portions only; target latency/fleet-size criterion and full response field contract are not established.

- Source: `app/iot_home/dashboard.py` :: `device_stability`
- Source: `app/iot_home/dashboard.py` :: `page`
- Source: `app/iot_home/dashboard.py` :: `row_to_dict`
- Source: `app/iot_home/db.py` :: `latest_readings`
- Available pytest: `tests/test_dashboard.py::test_dashboard_page_keeps_attic_and_thermal_sorting_contract` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_db.py::test_latest_readings_counts_recent_sequence_resets` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **missing-implementation**: Normative /api/latest includes buildNumber, but row_to_dict() does not return that key and devices schema does not track it. Follow-up: Phase 2: reconcile API/registry discrepancy; separately scoped contract implementation/test task.

### API-022

**API-022 — `GET /api/history?hours=&limit=`** `MUST`

Definition: `specs/07-api-interface-requirements.md:153`

lifecycle: **active** | implementation: **unknown** | verification: **automated**

AC: AC-012
TEST: TEST-002, TEST-022
Incoming links: none
Features: dashboard

HTTP bounds and generated JS contract assertions exist; not a rendered browser interaction test.

- Source: `app/iot_home/dashboard.py` :: `page`
- Source: `app/iot_home/dashboard.py` :: `query_int`
- Source: `app/iot_home/db.py` :: `reading_history`
- Available pytest: `tests/test_dashboard.py::test_dashboard_page_keeps_attic_and_thermal_sorting_contract` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_dashboard.py::test_dashboard_read_routes_and_static_assets` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_db.py::test_reading_history_bounds_limit_and_hours` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### API-023

**API-023 — `GET /api/floorplan`** `MAY` (R5)

Definition: `specs/07-api-interface-requirements.md:160`

lifecycle: **active** | implementation: **unknown** | verification: **automated**

AC: none
TEST: TEST-003, TEST-022
Incoming links: none
Features: none

Definition inventoried; implementation and verification scope not investigated beyond explicit references.

- Source: `app/iot_home/dashboard.py` :: `Handler.do_GET`
- Source: `app/iot_home/floorplan.py` :: `load_floorplan`
- Available pytest: `tests/test_dashboard.py::test_dashboard_read_auth_floorplan_error_and_empty_system` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_floorplan.py::test_load_floorplan_normalizes_valid_zones` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_floorplan.py::test_load_floorplan_rejects_invalid_shapes[payload0-must contain a JSON object]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_floorplan.py::test_load_floorplan_rejects_invalid_shapes[payload1-zones must be a list]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_floorplan.py::test_load_floorplan_rejects_invalid_shapes[payload2-location must be]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_floorplan.py::test_load_floorplan_rejects_invalid_shapes[payload3-x must be a number]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### API-024

**API-024 — `GET /api/locations` and `POST /api/locations`** `MAY` (R5)

Definition: `specs/07-api-interface-requirements.md:164`

lifecycle: **active** | implementation: **unknown** | verification: **automated**

AC: none
TEST: TEST-003
Incoming links: none
Features: none

Definition inventoried; implementation and verification scope not investigated beyond explicit references.

- Source: `app/iot_home/dashboard.py` :: `Handler.do_POST`
- Source: `app/iot_home/dashboard.py` :: `location_payload`
- Source: `app/iot_home/locations.py` :: `save_locations`
- Available pytest: `tests/test_dashboard.py::test_location_write_rejects_invalid_requests[-0]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_dashboard.py::test_location_write_rejects_invalid_requests[[]-None]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_dashboard.py::test_location_write_rejects_invalid_requests[not-json-None]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_dashboard.py::test_location_write_rejects_invalid_requests[xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx-4097]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_dashboard.py::test_location_write_rejects_invalid_requests[{"deviceId": "esp32-test", "location": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"}-None]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_dashboard.py::test_location_write_rejects_invalid_requests[{"deviceId": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "location": "Room"}-None]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_dashboard.py::test_location_write_rejects_invalid_requests[{"deviceId":"","location":"Room"}-None]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_dashboard.py::test_location_write_rejects_invalid_requests[{}-invalid]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_dashboard.py::test_location_writes_require_auth_and_preserve_concurrent_updates` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### API-024A

**API-024A — `GET /api/system`** `SHOULD` (R5)

Definition: `specs/07-api-interface-requirements.md:174`

lifecycle: **active** | implementation: **unknown** | verification: **automated**

AC: none
TEST: none
Incoming links: none
Features: external-watchdog

Monitoring API contract exists; it is not a normative external-watchdog recovery policy.

- Source: `app/iot_home/dashboard.py` :: `Handler.do_GET`
- Source: `app/iot_home/dashboard.py` :: `monitoring_event_to_dict`
- Source: `app/iot_home/db.py` :: `latest_monitoring_events`
- Available pytest: `tests/test_dashboard.py::test_dashboard_read_routes_and_static_assets` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_db.py::test_record_and_read_latest_monitoring_events` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### API-024B

**API-024B — `GET /api/weather` and `GET /api/weather/history?hours=&limit=`** `MAY` (R5)

Definition: `specs/07-api-interface-requirements.md:182`

lifecycle: **active** | implementation: **unknown** | verification: **automated**

AC: AC-019A
TEST: none
Incoming links: none
Features: weather

Collector test mocks internet fetch, HTTP route test uses stored temporary metrics. Not a current internet-weather service pass.

- Source: `app/iot_home/collector.py` :: `main`
- Source: `app/iot_home/dashboard.py` :: `Handler.do_GET`
- Source: `app/iot_home/dashboard.py` :: `weather_row_to_dict`
- Source: `app/iot_home/db.py` :: `system_metric_history`
- Source: `app/iot_home/weather.py` :: `fetch_weather_temperature_f`
- Available pytest: `tests/test_collector.py::test_main_samples_weather_when_configured` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_dashboard.py::test_weather_routes_use_stored_metric_history` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### API-025

**API-025 — `GET /firmware/<version>/firmware.bin?key=…`** `SHOULD` (R4)

Definition: `specs/07-api-interface-requirements.md:193`

lifecycle: **active** | implementation: **unknown** | verification: **automated**

AC: none
TEST: TEST-021
Incoming links: none
Features: none

HTTP fixture exercises real local handler; exact symlink-escape scenario is not currently covered.

- Source: `app/iot_home/dashboard.py` :: `Handler.serve_firmware`
- Source: `app/iot_home/dashboard.py` :: `Handler.serve_static_file`
- Available pytest: `tests/test_dashboard.py::test_dashboard_read_routes_and_static_assets` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_dashboard.py::test_firmware_route_requires_correct_capability_key` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### API-026

**API-026 — Static file roots** `MUST`

Definition: `specs/07-api-interface-requirements.md:198`

lifecycle: **active** | implementation: **partial** | verification: **automated**

AC: none
TEST: TEST-021
Incoming links: none
Features: none

Current /dashboard-assets/ route/--asset-dir differs from target /assets/ and /media/ contract.

- Source: `app/iot_home/dashboard.py` :: `Handler.do_GET`
- Source: `app/iot_home/dashboard.py` :: `Handler.serve_static_file`
- Available pytest: `tests/test_dashboard.py::test_dashboard_read_routes_and_static_assets` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **missing-implementation**: Packaged /assets/ and standardized /media/ routes are not implemented under target names. Follow-up: Phase 2: reconcile interface migration; separately approve route/UI extraction changes.

### API-027

**API-027 — Errors** `MUST`

Definition: `specs/07-api-interface-requirements.md:207`

lifecycle: **active** | implementation: **unknown** | verification: **automated**

AC: none
TEST: TEST-021
Incoming links: none
Features: none

Error status portions mapped; path-free details for every exception not established.

- Source: `app/iot_home/dashboard.py` :: `Handler.do_GET`
- Source: `app/iot_home/dashboard.py` :: `Handler.do_POST`
- Available pytest: `tests/test_dashboard.py::test_dashboard_read_auth_floorplan_error_and_empty_system` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_dashboard.py::test_location_write_rejects_unknown_route_and_can_remove_mapping` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### API-030

**API-030 — `iot-home-collector`** `MUST`

Definition: `specs/07-api-interface-requirements.md:213`

lifecycle: **active** | implementation: **partial** | verification: **automated**

AC: none
TEST: none
Incoming links: none
Features: none

Definition inventoried; implementation and verification scope not investigated beyond explicit references.

- Source: `app/iot_home/collector.py` :: `parse_args`
- Available pytest: `tests/test_collector.py::test_parse_args_supports_service_options` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### API-031

**API-031 — `iot-home-dashboard`** `MUST`

Definition: `specs/07-api-interface-requirements.md:217`

lifecycle: **active** | implementation: **partial** | verification: **automated**

AC: none
TEST: none
Incoming links: none
Features: none

CLI uses --asset-dir rather than normative --media-dir; command alias/flag completeness not established.

- Source: `app/iot_home/dashboard.py` :: `parse_args`
- Available pytest: `tests/test_dashboard.py::test_main_configures_handler_and_closes_server` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### API-032

**API-032 — `iot-home-ota`** `SHOULD` (R4)

Definition: `specs/07-api-interface-requirements.md:221`

lifecycle: **active** | implementation: **partial** | verification: **automated**

AC: none
TEST: none
Incoming links: none
Features: none

Current CLI positional device/version and --stage-only do not supply normative stage|publish subcommands.

- Source: `app/iot_home/publish_ota.py` :: `main`
- Source: `app/iot_home/publish_ota.py` :: `parse_args`
- Available pytest: `tests/test_publish_ota.py::test_main_stages_and_optionally_publishes` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_publish_ota.py::test_parse_args_reads_required_ota_options` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **missing-implementation**: Normative stage|publish subcommands are absent from current parse_args. Follow-up: Phase 2: reconcile CLI contract and schedule compatibility-safe change.

### API-033

**API-033 — `iot-home-config`** `SHOULD` (R3)

Definition: `specs/07-api-interface-requirements.md:224`

lifecycle: **active** | implementation: **partial** | verification: **automated**

AC: none
TEST: none
Incoming links: none
Features: none

CLI validation and retained publish use fake client assertions; normative command naming/options require reconciliation.

- Source: `app/iot_home/publish_config.py` :: `config_payload`
- Source: `app/iot_home/publish_config.py` :: `main`
- Available pytest: `tests/test_publish_config.py::test_config_payload_clear` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_publish_config.py::test_config_payload_custom_values` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_publish_config.py::test_main_publishes_retained_config` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### API-034

**API-034 — USB MQTT provisioning** `MUST`

Definition: `specs/07-api-interface-requirements.md:227`

lifecycle: **active** | implementation: **unknown** | verification: **mixed**

AC: AC-034
TEST: TEST-013
Incoming links: none
Features: none

Host fake serial and native typed-profile tests do not prove radio TLS or fleet migration; compiled shared migration fallback remains.

- Source: `app/iot_home/provision_mqtt.py` :: `build_profile`
- Source: `app/iot_home/provision_mqtt.py` :: `provision`
- Source: `app/iot_home/provision_mqtt.py` :: `read_password_file`
- Source: `firmware/lib/mqtt_provisioning/mqtt_provisioning.cpp` :: `parse_profile`
- Source: `firmware/src/main.cpp` :: `clearMqttProfile`
- Source: `firmware/src/main.cpp` :: `storeMqttProfile`
- Source: `scripts/add_mqtt_device_user.sh`
- Available pytest: `tests/test_provision_mqtt.py::test_password_file_requires_private_permissions` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_provision_mqtt.py::test_profile_json_is_typed_bounded_and_secret_is_not_in_repr` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_provision_mqtt.py::test_provision_waits_for_ready_and_sends_one_secret_bearing_command` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available native: `native` / `firmware/test/test_mqtt_provisioning/test_main.cpp` :: `test_tls_and_ca_are_required`
- Available native: `native` / `firmware/test/test_mqtt_provisioning/test_main.cpp` :: `test_username_must_equal_device_identity`
- Available native: `native` / `firmware/test/test_mqtt_provisioning/test_main.cpp` :: `test_valid_tls_profile_parses`
- Manual procedure/contract: `docs/operations-runbook.md` / ## USB Per-Device MQTT TLS Provisioning
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### DATA-001

**DATA-001 — Readings store** `MUST`

Definition: `specs/06-data-requirements.md:3`

lifecycle: **active** | implementation: **unknown** | verification: **automated**

AC: AC-005
TEST: TEST-002
Incoming links: none
Features: dedupe, sensor-health

Covers dedupe, sentinel exemption, and lossless legacy duplicate handling at the SQLite boundary; not real MQTT redelivery.

- Source: `app/iot_home/db.py` :: `record_telemetry`
- Source: `app/iot_home/migrations/002_readings_dedupe.sql`
- Available pytest: `tests/test_db.py::test_record_telemetry_dedupes_repeated_device_seq_datetime` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_db_migrations.py::test_database_unique_index_and_recording_enforce_dedupe_contract` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_db_migrations.py::test_version_one_migration_preserves_legacy_duplicates_and_indexes_canonical_row` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### DATA-002

**DATA-002 — Device registry** `MUST`

Definition: `specs/06-data-requirements.md:35`

lifecycle: **active** | implementation: **unknown** | verification: **automated**

AC: none
TEST: TEST-002
Incoming links: none
Features: sensor-health

Device build_number storage/response completeness has not been established; no full registry-contract compliance claim.

- Source: `app/iot_home/db.py` :: `record_status`
- Source: `app/iot_home/db.py` :: `record_telemetry`
- Available pytest: `tests/test_db.py::test_record_telemetry_updates_latest_device_state` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_db.py::test_status_without_timestamp_preserves_last_seen` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### DATA-003

**DATA-003 — Operator config files** `MUST`

Definition: `specs/06-data-requirements.md:43`

lifecycle: **active** | implementation: **unknown** | verification: **mixed**

AC: none
TEST: TEST-003
Incoming links: none
Features: none

Retired-device ignore filtering is implemented; full scripted credential revocation/registry/mapping lifecycle is not established.

- Source: `app/iot_home/collector.py` :: `main.on_message`
- Source: `app/iot_home/dashboard.py` :: `visible_rows`
- Source: `app/iot_home/retired_devices.py` :: `load_retired_devices`
- Available pytest: `tests/test_collector.py::test_main_ignores_retired_devices` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_dashboard.py::test_dashboard_read_routes_hide_retired_devices` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Manual procedure/contract: `docs/operations-runbook.md` / ## Add Or Replace A Sensor
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### DATA-004

**DATA-004 — Timestamp semantics** `MUST`

Definition: `specs/06-data-requirements.md:53`

lifecycle: **active** | implementation: **partial** | verification: **automated**

AC: none
TEST: TEST-002
Incoming links: none
Features: none

API UTC normalization has tests, but persisted SQLite CURRENT_TIMESTAMP values use SQLite format rather than universal Z-suffixed ISO strings.

- Source: `app/iot_home/dashboard.py` :: `row_to_dict`
- Source: `app/iot_home/db.py` :: `record_telemetry`
- Source: `app/iot_home/weather.py` :: `format_utc`
- Source: `firmware/src/main.cpp` :: `isoTimestamp`
- Available pytest: `tests/test_dashboard.py::test_dashboard_helpers_normalize_dates_queries_and_addresses` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **policy-ambiguity**: Normative all-persisted-Z wording differs from SQLite CURRENT_TIMESTAMP storage and API normalization. Follow-up: Phase 2: decide persistence versus wire timestamp contract without silently weakening it.

### DATA-005

**DATA-005 — Historical preservation and capacity** `MUST`

Definition: `specs/06-data-requirements.md:58`

lifecycle: **active** | implementation: **implemented** | verification: **mixed**

AC: AC-041
TEST: TEST-005
Incoming links: none
Features: none

Temporary-database preservation and capacity assertions exist; they are not a live maintenance pass.

- Source: `app/iot_home/db_maintenance.py` :: `maintain_database`
- Source: `scripts/install_db_maintenance_timer.sh`
- Available pytest: `tests/test_db_maintenance.py::test_maintenance_preserves_rows_and_checks_backup` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_db_maintenance.py::test_maintenance_reports_capacity_and_stale_backup_alerts` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Manual procedure/contract: `docs/operations-runbook.md` / ## Backup Check
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### DATA-006

**DATA-006 — Migrations** `MUST` `[CHANGE]`

Definition: `specs/06-data-requirements.md:66`

lifecycle: **active** | implementation: **implemented** | verification: **automated**

AC: none
TEST: TEST-006
Incoming links: none
Features: none

Definition inventoried; implementation and verification scope not investigated beyond explicit references.

- Source: `app/iot_home/db.py` :: `apply_migrations`
- Source: `app/iot_home/db.py` :: `validate_schema`
- Available pytest: `tests/test_db_migrations.py::test_concurrent_start_skips_migration_completed_while_waiting_for_lock` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_db_migrations.py::test_failed_legacy_adoption_rolls_back_version_and_created_tables` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_db_migrations.py::test_fresh_database_migrates_to_current_and_is_idempotent` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_db_migrations.py::test_migration_rejects_database_from_newer_schema` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### DATA-007

**DATA-007 — Backups** `MUST`

Definition: `specs/06-data-requirements.md:74`

lifecycle: **active** | implementation: **partial** | verification: **manual**

AC: AC-040, AC-040a
TEST: TEST-031
Incoming links: none
Features: none

Backup export/integrity/gzip and restore procedures mapped; pruning retention and signing-key exclusion are not demonstrated by mapping.

- Source: `scripts/backup_sqlite.sh`
- Source: `scripts/restic_iot_backup.sh`
- Manual procedure/contract: `docs/backup-runbook.md` / ## Restore Check
- Manual procedure/contract: `docs/backup-runbook.md` / ### Restore Test
- Manual procedure/contract: `docs/operations-runbook.md` / ## Backup Check
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **missing-implementation**: Mapped SQLite backup script has no retention-count pruning despite normative local backup retention. Follow-up: Phase 2: disposition backup policy; separate approved implementation task for retention, never prune telemetry rows.

### DATA-008

**DATA-008 — OTA artifacts** `SHOULD` (R4)

Definition: `specs/06-data-requirements.md:92`

lifecycle: **active** | implementation: **partial** | verification: **automated**

AC: none
TEST: TEST-004
Incoming links: none
Features: none

Per-version binary/manifest exists, but copy/write is not an atomic replacement of the release directory.

- Source: `app/iot_home/publish_ota.py` :: `stage_firmware`
- Available pytest: `tests/test_publish_ota.py::test_stage_firmware_copies_binary_and_writes_manifest` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **missing-implementation**: Staging copy2 plus direct manifest write is not atomic re-staging. Follow-up: Phase 2: record atomicity discrepancy; separately scope safe staging improvement.

### DATA-009

**DATA-009 — Data privacy** `SHOULD`

Definition: `specs/06-data-requirements.md:97`

lifecycle: **active** | implementation: **unknown** | verification: **manual**

AC: none
TEST: none
Incoming links: none
Features: none

Sensitive-data handling policy mapped without reading runtime DB/config. Exact file ownership/mode enforcement not investigated.

- Source: `.gitignore`
- Source: `scripts/restic_iot_backup.sh`
- Manual procedure/contract: `docs/backup-runbook.md` / ### Security Notes
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### DATA-010

**DATA-010 — Deployment attempts** `MAY` *(added 2026-07-05, implemented

Definition: `specs/06-data-requirements.md:103`

lifecycle: **active** | implementation: **implemented** | verification: **mixed**

AC: AC-045
TEST: none
Incoming links: none
Features: none

Unit tests cover recording/cooldown and no collector command authority, not an OTA release result.

- Source: `app/iot_home/collector.py` :: `maybe_record_deployment`
- Source: `app/iot_home/db.py` :: `recent_deployment_attempt_exists`
- Source: `app/iot_home/db.py` :: `record_deployment_attempt`
- Available pytest: `tests/test_collector_deployment.py::test_mismatch_records_attempt_for_operator_action` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_collector_deployment.py::test_recent_attempt_suppresses_duplicate_deployment` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Manual procedure/contract: `docs/decision-record.md` / ## DR-022: Keep MQTT OTA Publication Operator-Only
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### DATA-011

**DATA-011 — Hub system metrics** `SHOULD` *(added 2026-08-04)*

Definition: `specs/06-data-requirements.md:114`

lifecycle: **active** | implementation: **implemented** | verification: **automated**

AC: AC-019
TEST: none
Incoming links: none
Features: weather

Definition inventoried; implementation and verification scope not investigated beyond explicit references.

- Source: `app/iot_home/db.py` :: `record_system_metric`
- Source: `app/iot_home/db.py` :: `system_metric_history`
- Available pytest: `tests/test_db.py::test_record_and_read_latest_system_metric` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_db.py::test_system_metric_history_bounds_limit_and_hours` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### FR-001

**FR-001 — Device identity** `MUST`

Definition: `specs/02-functional-requirements.md:8`

lifecycle: **active** | implementation: **partial** | verification: **unverified**

AC: none
TEST: none
Incoming links: none
Features: none

Hardware-derived identity is constructed in firmware. Compiled migration credentials remain; equality of MQTT username is not universal.

- Source: `firmware/src/main.cpp` :: `buildDeviceIdentity`
- Source: `firmware/src/main.cpp` :: `connectMqtt`
- Recorded evidence: none
- OPEN **insufficient-evidence**: No executable verification or precise manual procedure registered. This is not proof that the feature is absent. Follow-up: Phase 4: establish a suitable verification method and versioned result.
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **missing-mapping**: No established normative AC, TESTS link for this definition. Available code/tests are separately listed; do not invent a criterion. Follow-up: Phase 2: add or explicitly link feature-specific AC/TEST contract after policy review.

### FR-002

**FR-002 — Sensor sampling** `MUST`

Definition: `specs/02-functional-requirements.md:13`

lifecycle: **active** | implementation: **unknown** | verification: **manual**

AC: AC-001
TEST: TEST-030
Incoming links: none
Features: none

Sampling cadence and radio/sensor behavior require the exact physical candidate; native filter tests do not prove cadence.

- Source: `firmware/src/main.cpp` :: `acceptSensorReading`
- Source: `firmware/src/main.cpp` :: `loop`
- Manual procedure/contract: `docs/operations-runbook.md` / ## OTA Rollout
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### FR-003

**FR-003 — Plausibility filtering** `MUST`

Definition: `specs/02-functional-requirements.md:17`

lifecycle: **active** | implementation: **implemented** | verification: **automated**

AC: AC-001
TEST: TEST-010
Incoming links: none
Features: none

Pure filter plausibility boundary assertions are available.

- Source: `firmware/lib/sensor_core/sensor_core.cpp` :: `SensorFilter::accept`
- Available native: `native` / `firmware/test/test_sensor_core/test_main.cpp` :: `test_filter_enforces_plausibility_bounds`
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### FR-004

**FR-004 — Outlier rejection** `MUST`

Definition: `specs/02-functional-requirements.md:21`

lifecycle: **active** | implementation: **implemented** | verification: **automated**

AC: AC-001, AC-002
TEST: TEST-010
Incoming links: none
Features: none

Native state-machine tests cover candidate confirmation, not physical DHT22 behavior.

- Source: `firmware/lib/sensor_core/sensor_core.cpp` :: `SensorFilter::accept`
- Available native: `native` / `firmware/test/test_sensor_core/test_main.cpp` :: `test_filter_requires_three_consistent_outliers`
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### FR-005

**FR-005 — Median smoothing** `MUST`

Definition: `specs/02-functional-requirements.md:27`

lifecycle: **active** | implementation: **implemented** | verification: **automated**

AC: AC-001
TEST: TEST-010
Incoming links: none
Features: none

Definition inventoried; implementation and verification scope not investigated beyond explicit references.

- Source: `firmware/lib/sensor_core/sensor_core.cpp` :: `SensorFilter::filtered_reading`
- Available native: `native` / `firmware/test/test_sensor_core/test_main.cpp` :: `test_filter_reports_window_medians_and_resets`
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### FR-006

**FR-006 — Publish policy** `MUST`

Definition: `specs/02-functional-requirements.md:31`

lifecycle: **active** | implementation: **implemented** | verification: **automated**

AC: AC-001
TEST: TEST-011
Incoming links: none
Features: none

Definition inventoried; implementation and verification scope not investigated beyond explicit references.

- Source: `firmware/lib/sensor_core/sensor_core.cpp` :: `PublishPolicy::should_publish`
- Available native: `native` / `firmware/test/test_sensor_core/test_main.cpp` :: `test_publish_policy_handles_initial_interval_and_confirmed_change`
- Available native: `native` / `firmware/test/test_sensor_core/test_main.cpp` :: `test_publish_policy_resets_confirmation_after_small_change`
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### FR-007

**FR-007 — Telemetry payload** `MUST`

Definition: `specs/02-functional-requirements.md:37`

lifecycle: **active** | implementation: **partial** | verification: **manual**

AC: AC-003
TEST: TEST-020
Incoming links: none
Features: none

Firmware publish path is mapped; retain=false inspection is not a new broker observation. FR-007 parenthetical still incorrectly describes current retained behavior.

- Source: `app/iot_home/mqtt_schema.py`
- Source: `firmware/src/main.cpp` :: `publishTelemetry`
- Manual procedure/contract: `docs/operations-runbook.md` / ## OTA Rollout
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **policy-ambiguity**: Obsolete current-firmware-retains parenthetical conflicts with the mapped retain=false code. Follow-up: Phase 2: reconcile retained-telemetry wording, preserving normative retain=false.

### FR-008

**FR-008 — Status and last-will** `MUST`

Definition: `specs/02-functional-requirements.md:42`

lifecycle: **active** | implementation: **unknown** | verification: **mixed**

AC: AC-007
TEST: TEST-020
Incoming links: none
Features: none

Status persistence has unit coverage; real LWT timing is not proved by that test.

- Source: `app/iot_home/db.py` :: `record_status`
- Source: `firmware/src/main.cpp` :: `connectMqtt`
- Source: `firmware/src/main.cpp` :: `publishStatus`
- Available pytest: `tests/test_db.py::test_status_without_timestamp_preserves_last_seen` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Manual procedure/contract: `docs/operations-runbook.md` / ## OTA Rollout
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### FR-009

**FR-009 — Runtime configuration** `SHOULD` (R3)

Definition: `specs/02-functional-requirements.md:46`

lifecycle: **active** | implementation: **implemented** | verification: **manual**

AC: AC-020, AC-021
TEST: TEST-030
Incoming links: none
Features: none

Typed retained configuration handler and release procedure mapped; physical apply/reject/reset remains hardware verification.

- Source: `firmware/src/main.cpp` :: `applyConfigPayload`
- Source: `firmware/src/main.cpp` :: `publishConfigResponse`
- Manual procedure/contract: `docs/operations-runbook.md` / ## OTA Rollout
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### FR-010

**FR-010 — OTA command handling** `SHOULD` (R4)

Definition: `specs/02-functional-requirements.md:53`

lifecycle: **active** | implementation: **unknown** | verification: **mixed**

AC: AC-030
TEST: TEST-012, TEST-030
Incoming links: none
Features: none

Native signature validators are injected fakes: ordering and rejection tests are not independent cryptographic verification.

- Source: `firmware/lib/ota_manifest/ota_manifest.cpp` :: `validate_download`
- Source: `firmware/lib/ota_manifest/ota_manifest.cpp` :: `validate_preflight`
- Source: `firmware/src/main.cpp` :: `applyCommandPayload`
- Source: `firmware/src/main.cpp` :: `otaMetadataSignatureValid`
- Source: `firmware/src/main.cpp` :: `otaSignatureValid`
- Source: `firmware/src/main.cpp` :: `performOtaUpdate`
- Available native: `native` / `firmware/test/test_ota_manifest/test_main.cpp` :: `test_download_gate_order_is_length_then_sha_then_signature`
- Available native: `native` / `firmware/test/test_ota_manifest/test_main.cpp` :: `test_preflight_gate_order_stops_before_signature_when_earlier_gate_fails`
- Manual procedure/contract: `docs/operations-runbook.md` / ## OTA Rollout
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### FR-011

**FR-011 — OTA verification** `SHOULD` (R4)

Definition: `specs/02-functional-requirements.md:58`

lifecycle: **active** | implementation: **unknown** | verification: **mixed**

AC: AC-030, AC-031
TEST: TEST-012, TEST-030
Incoming links: none
Features: none

Native signature validators are injected fakes: ordering and rejection tests are not independent cryptographic verification.

- Source: `firmware/lib/ota_manifest/ota_manifest.cpp` :: `validate_download`
- Source: `firmware/lib/ota_manifest/ota_manifest.cpp` :: `validate_preflight`
- Source: `firmware/src/main.cpp` :: `applyCommandPayload`
- Source: `firmware/src/main.cpp` :: `otaMetadataSignatureValid`
- Source: `firmware/src/main.cpp` :: `otaSignatureValid`
- Source: `firmware/src/main.cpp` :: `performOtaUpdate`
- Available native: `native` / `firmware/test/test_ota_manifest/test_main.cpp` :: `test_download_gate_order_is_length_then_sha_then_signature`
- Available native: `native` / `firmware/test/test_ota_manifest/test_main.cpp` :: `test_preflight_gate_order_stops_before_signature_when_earlier_gate_fails`
- Manual procedure/contract: `docs/operations-runbook.md` / ## OTA Rollout
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### FR-012

**FR-012 — OTA anti-rollback** `MUST` (R4) `[CHANGE]` *(updated 2026-07-05)*

Definition: `specs/02-functional-requirements.md:65`

lifecycle: **active** | implementation: **unknown** | verification: **mixed**

AC: AC-032
TEST: TEST-012, TEST-030
Incoming links: none
Features: none

Native signature validators are injected fakes: ordering and rejection tests are not independent cryptographic verification.

- Source: `firmware/lib/ota_manifest/ota_manifest.cpp` :: `validate_download`
- Source: `firmware/lib/ota_manifest/ota_manifest.cpp` :: `validate_preflight`
- Source: `firmware/src/main.cpp` :: `applyCommandPayload`
- Source: `firmware/src/main.cpp` :: `otaMetadataSignatureValid`
- Source: `firmware/src/main.cpp` :: `otaSignatureValid`
- Source: `firmware/src/main.cpp` :: `performOtaUpdate`
- Available native: `native` / `firmware/test/test_ota_manifest/test_main.cpp` :: `test_download_gate_order_is_length_then_sha_then_signature`
- Available native: `native` / `firmware/test/test_ota_manifest/test_main.cpp` :: `test_preflight_gate_order_stops_before_signature_when_earlier_gate_fails`
- Manual procedure/contract: `docs/operations-runbook.md` / ## OTA Rollout
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### FR-013

**FR-013 — OTA progress reporting** `SHOULD` (R4)

Definition: `specs/02-functional-requirements.md:75`

lifecycle: **active** | implementation: **unknown** | verification: **manual**

AC: none
TEST: TEST-030
Incoming links: none
Features: none

Definition inventoried; implementation and verification scope not investigated beyond explicit references.

- Source: `firmware/src/main.cpp` :: `publishOtaStatus`
- Manual procedure/contract: `docs/operations-runbook.md` / ## OTA Rollout
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **missing-mapping**: No established normative AC link for this definition. Available code/tests are separately listed; do not invent a criterion. Follow-up: Phase 2: add or explicitly link feature-specific AC/TEST contract after policy review.

### FR-014

**FR-014 — Network resilience** `MUST` `[CHANGE]`

Definition: `specs/02-functional-requirements.md:79`

lifecycle: **active** | implementation: **unknown** | verification: **manual**

AC: AC-044, AC-044a
TEST: TEST-030
Incoming links: none
Features: none

Device recovery is distinct from the separate relay watchdog. Historical prose reports outage and accelerated safety-reboot exercises; no new hardware run.

- Source: `firmware/src/main.cpp` :: `deviceSafetyRebootDelayMs`
- Source: `firmware/src/main.cpp` :: `maintainRecoveryTimers`
- Source: `firmware/src/main.cpp` :: `maintainWifi`
- Source: `firmware/src/main.cpp` :: `restartForRecovery`
- Manual procedure/contract: `docs/operations-runbook.md` / ## OTA Rollout
- Manual procedure/contract: `docs/progress-log.md` / ## Recovery Firmware Bench Gate
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### FR-015

**FR-015 — Time handling** `MUST`

Definition: `specs/02-functional-requirements.md:89`

lifecycle: **active** | implementation: **unknown** | verification: **automated**

AC: AC-008
TEST: TEST-002
Incoming links: none
Features: dedupe

The DB test explicitly covers repeated pre-NTP sentinel rows; it does not test the NTP service.

- Source: `app/iot_home/db.py` :: `record_telemetry`
- Source: `firmware/src/main.cpp` :: `isoTimestamp`
- Available pytest: `tests/test_db_migrations.py::test_database_unique_index_and_recording_enforce_dedupe_contract` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### FR-016

**FR-016 — No activity LED** `MUST` *(added 2026-07-12)*

Definition: `specs/02-functional-requirements.md:99`

lifecycle: **active** | implementation: **unknown** | verification: **manual**

AC: AC-009a, AC-032a
TEST: TEST-043
Incoming links: none
Features: none

Negative LED behavior needs physical observation/source review; mapping entry points is not proof of absence.

- Source: `firmware/src/main.cpp` :: `connectMqtt`
- Source: `firmware/src/main.cpp` :: `publishTelemetry`
- Manual procedure/contract: `docs/decision-record.md` / ## DR-020: Disable Firmware-Driven Onboard LED Activity
- Manual procedure/contract: `docs/operations-runbook.md` / ## OTA Rollout
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### FR-020

**FR-020 — Subscription** `MUST`

Definition: `specs/02-functional-requirements.md:108`

lifecycle: **active** | implementation: **unknown** | verification: **automated**

AC: AC-004
TEST: TEST-001, TEST-020
Incoming links: none
Features: none

Service test uses a fake MQTT client. Current validation covers required fields/ranges/seq, not topic identity or the SEC-012 ID regex.

- Source: `app/iot_home/collector.py` :: `main.on_connect`
- Source: `app/iot_home/collector.py` :: `main.on_message`
- Source: `app/iot_home/collector.py` :: `validate_status`
- Source: `app/iot_home/collector.py` :: `validate_telemetry`
- Available pytest: `tests/test_collector.py::test_main_processes_messages_reconnects_and_samples_temperature` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_collector.py::test_validate_status_rejects_invalid_payloads[payload0-missing status field]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_collector.py::test_validate_status_rejects_invalid_payloads[payload1-invalid]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_collector.py::test_validate_telemetry_accepts_range_edges` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_collector.py::test_validate_telemetry_rejects_invalid_payloads[payload0-missing telemetry fields]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_collector.py::test_validate_telemetry_rejects_invalid_payloads[payload1-temperature out of range]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_collector.py::test_validate_telemetry_rejects_invalid_payloads[payload2-humidity out of range]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_collector.py::test_validate_telemetry_rejects_invalid_payloads[payload3-could not convert]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_collector.py::test_validate_telemetry_rejects_invalid_payloads[payload4-missing telemetry fields: seq]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_collector.py::test_validate_telemetry_rejects_invalid_payloads[payload5-invalid telemetry seq]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### FR-021

**FR-021 — Validation** `MUST`

Definition: `specs/02-functional-requirements.md:112`

lifecycle: **active** | implementation: **unknown** | verification: **automated**

AC: AC-004, AC-009
TEST: TEST-001, TEST-020
Incoming links: none
Features: none

Service test uses a fake MQTT client. Current validation covers required fields/ranges/seq, not topic identity or the SEC-012 ID regex.

- Source: `app/iot_home/collector.py` :: `main.on_connect`
- Source: `app/iot_home/collector.py` :: `main.on_message`
- Source: `app/iot_home/collector.py` :: `validate_status`
- Source: `app/iot_home/collector.py` :: `validate_telemetry`
- Available pytest: `tests/test_collector.py::test_main_processes_messages_reconnects_and_samples_temperature` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_collector.py::test_validate_status_rejects_invalid_payloads[payload0-missing status field]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_collector.py::test_validate_status_rejects_invalid_payloads[payload1-invalid]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_collector.py::test_validate_telemetry_accepts_range_edges` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_collector.py::test_validate_telemetry_rejects_invalid_payloads[payload0-missing telemetry fields]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_collector.py::test_validate_telemetry_rejects_invalid_payloads[payload1-temperature out of range]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_collector.py::test_validate_telemetry_rejects_invalid_payloads[payload2-humidity out of range]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_collector.py::test_validate_telemetry_rejects_invalid_payloads[payload3-could not convert]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_collector.py::test_validate_telemetry_rejects_invalid_payloads[payload4-missing telemetry fields: seq]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_collector.py::test_validate_telemetry_rejects_invalid_payloads[payload5-invalid telemetry seq]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### FR-022

**FR-022 — Identity cross-check** `SHOULD` `[CHANGE]`

Definition: `specs/02-functional-requirements.md:120`

lifecycle: **active** | implementation: **missing** | verification: **unverified**

AC: AC-006
TEST: TEST-001
Incoming links: none
Features: none

Mapped inspection sites, not an enforcing implementation: handler dispatches by suffix and never compares payload ID to topic segment.

- Source: `app/iot_home/collector.py` :: `main.on_message`
- Source: `app/iot_home/mqtt_schema.py` :: `device_id_from_topic`
- Recorded evidence: none
- OPEN **insufficient-evidence**: No executable verification or precise manual procedure registered. This is not proof that the feature is absent. Follow-up: Phase 4: establish a suitable verification method and versioned result.
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **missing-implementation**: Collector handler does not enforce topic/payload identity equality. Follow-up: Phase 3: add mismatch/malformed topic rejection before all writes with synthetic fixtures.
- OPEN **missing-test**: No collected test currently asserts rejection of topic/payload mismatch. Follow-up: Phase 3: add identity regression cases to collector tests.

### FR-023

**FR-023 — Persistence** `MUST`

Definition: `specs/02-functional-requirements.md:126`

lifecycle: **active** | implementation: **partial** | verification: **automated**

AC: AC-004
TEST: TEST-002, TEST-020
Incoming links: none
Features: none

Device build_number storage/response completeness has not been established; no full registry-contract compliance claim.

- Source: `app/iot_home/db.py` :: `record_status`
- Source: `app/iot_home/db.py` :: `record_telemetry`
- Available pytest: `tests/test_db.py::test_record_telemetry_updates_latest_device_state` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_db.py::test_status_without_timestamp_preserves_last_seen` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### FR-024

**FR-024 — De-duplication** `MUST` `[CHANGE]`

Definition: `specs/02-functional-requirements.md:131`

lifecycle: **active** | implementation: **implemented** | verification: **automated**

AC: AC-005, AC-008
TEST: TEST-002, TEST-020
Incoming links: none
Features: dedupe

Covers dedupe, sentinel exemption, and lossless legacy duplicate handling at the SQLite boundary; not real MQTT redelivery.

- Source: `app/iot_home/db.py` :: `record_telemetry`
- Source: `app/iot_home/migrations/002_readings_dedupe.sql`
- Available pytest: `tests/test_db.py::test_record_telemetry_dedupes_repeated_device_seq_datetime` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_db_migrations.py::test_database_unique_index_and_recording_enforce_dedupe_contract` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_db_migrations.py::test_version_one_migration_preserves_legacy_duplicates_and_indexes_canonical_row` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### FR-025

**FR-025 — Location mapping** `MUST`

Definition: `specs/02-functional-requirements.md:137`

lifecycle: **active** | implementation: **implemented** | verification: **automated**

AC: none
TEST: TEST-003
Incoming links: none
Features: none

Definition inventoried; implementation and verification scope not investigated beyond explicit references.

- Source: `app/iot_home/locations.py` :: `mapped_location`
- Source: `app/iot_home/locations.py` :: `save_locations`
- Available pytest: `tests/test_locations.py::test_mapped_location_prefers_local_mapping` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_locations.py::test_save_locations_sorts_and_strips_values` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **missing-mapping**: No established normative AC link for this definition. Available code/tests are separately listed; do not invent a criterion. Follow-up: Phase 2: add or explicitly link feature-specific AC/TEST contract after policy review.

### FR-030

**FR-030 — Latest view** `MUST`

Definition: `specs/02-functional-requirements.md:145`

lifecycle: **active** | implementation: **partial** | verification: **automated**

AC: AC-010, AC-018
TEST: TEST-007, TEST-022
Incoming links: none
Features: dashboard, sensor-health

Mapping supports presentation and data-shape portions only; target latency/fleet-size criterion and full response field contract are not established.

- Source: `app/iot_home/dashboard.py` :: `device_stability`
- Source: `app/iot_home/dashboard.py` :: `page`
- Source: `app/iot_home/dashboard.py` :: `row_to_dict`
- Source: `app/iot_home/db.py` :: `latest_readings`
- Available pytest: `tests/test_dashboard.py::test_dashboard_page_keeps_attic_and_thermal_sorting_contract` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_db.py::test_latest_readings_counts_recent_sequence_resets` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### FR-030a

**FR-030a — Sensor health** `SHOULD`

Definition: `specs/02-functional-requirements.md:155`

lifecycle: **active** | implementation: **implemented** | verification: **automated**

AC: none
TEST: none
Incoming links: none
Features: sensor-health

Exact tests exercise stored diagnostic deltas and Unknown/OK/Watch/Fault/offline/stale precedence. No dedicated normative AC/TEST heading yet.

- Source: `app/iot_home/dashboard.py` :: `sensor_health_status`
- Source: `app/iot_home/db.py` :: `latest_readings`
- Source: `app/iot_home/db.py` :: `record_telemetry`
- Available pytest: `tests/test_dashboard.py::test_sensor_health_classification_uses_counter_deltas` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_db.py::test_latest_readings_reports_sensor_counter_deltas` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **missing-mapping**: No established normative AC, TESTS link for this definition. Available code/tests are separately listed; do not invent a criterion. Follow-up: Phase 2: add or explicitly link feature-specific AC/TEST contract after policy review.

### FR-031

**FR-031 — Stale detection** `MUST`

Definition: `specs/02-functional-requirements.md:163`

lifecycle: **active** | implementation: **implemented** | verification: **automated**

AC: AC-011
TEST: TEST-022
Incoming links: none
Features: dashboard

Fresh status does not refresh old telemetry: dedicated collected regression test.

- Source: `app/iot_home/dashboard.py` :: `row_to_dict`
- Available pytest: `tests/test_dashboard.py::test_latest_staleness_uses_telemetry_age_not_status_age` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### FR-032

**FR-032 — History view** `MUST`

Definition: `specs/02-functional-requirements.md:170`

lifecycle: **active** | implementation: **unknown** | verification: **automated**

AC: AC-012, AC-018, AC-019A
TEST: TEST-007, TEST-022
Incoming links: none
Features: dashboard, weather

HTTP bounds and generated JS contract assertions exist; not a rendered browser interaction test.

- Source: `app/iot_home/dashboard.py` :: `page`
- Source: `app/iot_home/dashboard.py` :: `query_int`
- Source: `app/iot_home/db.py` :: `reading_history`
- Available pytest: `tests/test_dashboard.py::test_dashboard_page_keeps_attic_and_thermal_sorting_contract` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_dashboard.py::test_dashboard_read_routes_and_static_assets` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_db.py::test_reading_history_bounds_limit_and_hours` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### FR-033

**FR-033 — Summary stats** `SHOULD`

Definition: `specs/02-functional-requirements.md:179`

lifecycle: **active** | implementation: **unknown** | verification: **automated**

AC: none
TEST: none
Incoming links: none
Features: none

Summary tiles live in generated HTML/JS. The mapped test is a partial page contract, not aggregate tile behavior coverage.

- Source: `app/iot_home/dashboard.py` :: `page`
- Available pytest: `tests/test_dashboard.py::test_dashboard_page_keeps_attic_and_thermal_sorting_contract` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **missing-mapping**: No established normative AC, TESTS link for this definition. Available code/tests are separately listed; do not invent a criterion. Follow-up: Phase 2: add or explicitly link feature-specific AC/TEST contract after policy review.

### FR-034

**FR-034 — Rotating operator views** `MAY` (R5)

Definition: `specs/02-functional-requirements.md:182`

lifecycle: **active** | implementation: **partial** | verification: **automated**

AC: none
TEST: none
Incoming links: none
Features: dashboard

Dirty working-tree page has manual tabs rather than timer rotation. Test checks strings; does not resolve intended product policy.

- Source: `app/iot_home/dashboard.py` :: `page`
- Available pytest: `tests/test_dashboard.py::test_dashboard_page_keeps_attic_and_thermal_sorting_contract` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **missing-mapping**: No established normative AC, TESTS link for this definition. Available code/tests are separately listed; do not invent a criterion. Follow-up: Phase 2: add or explicitly link feature-specific AC/TEST contract after policy review.
- OPEN **policy-ambiguity**: Normative timer rotation conflicts with local manual tabs; no approved normative amendment. Follow-up: Phase 2: confirm manual-tab intent and amend FR-034/AC/TEST without erasing rotation history.

### FR-035

**FR-035 — Floorplan view** `MAY` (R5)

Definition: `specs/02-functional-requirements.md:186`

lifecycle: **active** | implementation: **implemented** | verification: **automated**

AC: none
TEST: TEST-003, TEST-022
Incoming links: none
Features: none

Definition inventoried; implementation and verification scope not investigated beyond explicit references.

- Source: `app/iot_home/dashboard.py` :: `Handler.do_GET`
- Source: `app/iot_home/floorplan.py` :: `load_floorplan`
- Available pytest: `tests/test_dashboard.py::test_dashboard_read_auth_floorplan_error_and_empty_system` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_floorplan.py::test_load_floorplan_normalizes_valid_zones` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_floorplan.py::test_load_floorplan_rejects_invalid_shapes[payload0-must contain a JSON object]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_floorplan.py::test_load_floorplan_rejects_invalid_shapes[payload1-zones must be a list]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_floorplan.py::test_load_floorplan_rejects_invalid_shapes[payload2-location must be]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_floorplan.py::test_load_floorplan_rejects_invalid_shapes[payload3-x must be a number]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **missing-mapping**: No established normative AC link for this definition. Available code/tests are separately listed; do not invent a criterion. Follow-up: Phase 2: add or explicitly link feature-specific AC/TEST contract after policy review.

### FR-036

**FR-036 — Suspect-reading flag** `MAY` (R5)

Definition: `specs/02-functional-requirements.md:191`

lifecycle: **active** | implementation: **partial** | verification: **manual**

AC: none
TEST: none
Incoming links: none
Features: none

Suspect-humidity UI rule found; arbitrary operator-configurable suspicion rules and rendered behavior are not established.

- Source: `app/iot_home/dashboard.py` :: `page`
- Manual procedure/contract: `docs/decision-record.md` / ## DR-016: Outdoor DHT22 Humidity Is Advisory
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **missing-mapping**: No established normative AC, TESTS link for this definition. Available code/tests are separately listed; do not invent a criterion. Follow-up: Phase 2: add or explicitly link feature-specific AC/TEST contract after policy review.

### FR-037

**FR-037 — Firmware distribution** `SHOULD` (R4)

Definition: `specs/02-functional-requirements.md:195`

lifecycle: **active** | implementation: **unknown** | verification: **automated**

AC: none
TEST: TEST-021
Incoming links: none
Features: none

HTTP fixture exercises real local handler; exact symlink-escape scenario is not currently covered.

- Source: `app/iot_home/dashboard.py` :: `Handler.serve_firmware`
- Source: `app/iot_home/dashboard.py` :: `Handler.serve_static_file`
- Available pytest: `tests/test_dashboard.py::test_dashboard_read_routes_and_static_assets` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_dashboard.py::test_firmware_route_requires_correct_capability_key` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **missing-mapping**: No established normative AC link for this definition. Available code/tests are separately listed; do not invent a criterion. Follow-up: Phase 2: add or explicitly link feature-specific AC/TEST contract after policy review.

### FR-038

**FR-038 — Hub temperature monitoring** `SHOULD` *(added 2026-08-04)*

Definition: `specs/02-functional-requirements.md:199`

lifecycle: **active** | implementation: **implemented** | verification: **automated**

AC: AC-019
TEST: none
Incoming links: none
Features: none

Definition inventoried; implementation and verification scope not investigated beyond explicit references.

- Source: `app/iot_home/collector.py` :: `main`
- Source: `app/iot_home/collector.py` :: `read_pi_temperature_f`
- Source: `app/iot_home/dashboard.py` :: `Handler.do_GET`
- Source: `app/iot_home/db.py` :: `record_system_metric`
- Available pytest: `tests/test_collector.py::test_main_processes_messages_reconnects_and_samples_temperature` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_collector_deployment.py::test_read_pi_temperature_f` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_dashboard.py::test_dashboard_read_routes_and_static_assets` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **missing-mapping**: No established normative TESTS link for this definition. Available code/tests are separately listed; do not invent a criterion. Follow-up: Phase 2: add or explicitly link feature-specific AC/TEST contract after policy review.

### FR-040

**FR-040 — OTA staging CLI** `SHOULD` (R4)

Definition: `specs/02-functional-requirements.md:206`

lifecycle: **active** | implementation: **partial** | verification: **automated**

AC: AC-030
TEST: TEST-004, TEST-030
Incoming links: none
Features: none

Staging/signing tests mock subprocess/signature helpers; no real independent ECDSA verification. Runtime signing uses openssl rather than normative cryptography library.

- Source: `app/iot_home/publish_ota.py` :: `sha256_file`
- Source: `app/iot_home/publish_ota.py` :: `sign_firmware`
- Source: `app/iot_home/publish_ota.py` :: `sign_metadata`
- Source: `app/iot_home/publish_ota.py` :: `stage_firmware`
- Available pytest: `tests/test_publish_ota.py::test_main_stages_and_optionally_publishes` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_publish_ota.py::test_sha256_file_hashes_complete_binary` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_publish_ota.py::test_signing_helpers_invoke_openssl_and_return_hex` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_publish_ota.py::test_stage_firmware_copies_binary_and_writes_manifest` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **missing-implementation**: Runtime signs with openssl subprocess and pyproject declares paho only, not normative cryptography. Follow-up: Phase 2: disposition dependency/backend mismatch; Phase 4 strengthens crypto tests without unapproved runtime rewrite.

### FR-041

**FR-041 — Config CLI** `SHOULD` (R3)

Definition: `specs/02-functional-requirements.md:212`

lifecycle: **active** | implementation: **implemented** | verification: **automated**

AC: none
TEST: none
Incoming links: none
Features: none

CLI validation and retained publish use fake client assertions; normative command naming/options require reconciliation.

- Source: `app/iot_home/publish_config.py` :: `config_payload`
- Source: `app/iot_home/publish_config.py` :: `main`
- Available pytest: `tests/test_publish_config.py::test_config_payload_clear` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_publish_config.py::test_config_payload_custom_values` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_publish_config.py::test_main_publishes_retained_config` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **missing-mapping**: No established normative AC, TESTS link for this definition. Available code/tests are separately listed; do not invent a criterion. Follow-up: Phase 2: add or explicitly link feature-specific AC/TEST contract after policy review.

### FR-042

**FR-042 — Provisioning CLI** `MUST`

Definition: `specs/02-functional-requirements.md:216`

lifecycle: **active** | implementation: **partial** | verification: **mixed**

AC: AC-034
TEST: TEST-013, TEST-033
Incoming links: none
Features: acl

Host fake serial and native typed-profile tests do not prove radio TLS or fleet migration; compiled shared migration fallback remains.

- Source: `app/iot_home/provision_mqtt.py` :: `build_profile`
- Source: `app/iot_home/provision_mqtt.py` :: `provision`
- Source: `app/iot_home/provision_mqtt.py` :: `read_password_file`
- Source: `firmware/lib/mqtt_provisioning/mqtt_provisioning.cpp` :: `parse_profile`
- Source: `firmware/src/main.cpp` :: `clearMqttProfile`
- Source: `firmware/src/main.cpp` :: `storeMqttProfile`
- Source: `scripts/add_mqtt_device_user.sh`
- Available pytest: `tests/test_provision_mqtt.py::test_password_file_requires_private_permissions` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_provision_mqtt.py::test_profile_json_is_typed_bounded_and_secret_is_not_in_repr` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_provision_mqtt.py::test_provision_waits_for_ready_and_sends_one_secret_bearing_command` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available native: `native` / `firmware/test/test_mqtt_provisioning/test_main.cpp` :: `test_tls_and_ca_are_required`
- Available native: `native` / `firmware/test/test_mqtt_provisioning/test_main.cpp` :: `test_username_must_equal_device_identity`
- Available native: `native` / `firmware/test/test_mqtt_provisioning/test_main.cpp` :: `test_valid_tls_profile_parses`
- Manual procedure/contract: `docs/operations-runbook.md` / ## USB Per-Device MQTT TLS Provisioning
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### FR-043

**FR-043 — Simulator** `MAY`

Definition: `specs/02-functional-requirements.md:226`

lifecycle: **active** | implementation: **partial** | verification: **unverified**

AC: none
TEST: TEST-020
Incoming links: none
Features: none

Simulator source mapped; no dedicated collected simulator or real ingest scenario established.

- Source: `app/iot_home/simulator.py` :: `main`
- Source: `app/iot_home/simulator.py` :: `telemetry_payload`
- Recorded evidence: none
- OPEN **insufficient-evidence**: No executable verification or precise manual procedure registered. This is not proof that the feature is absent. Follow-up: Phase 4: establish a suitable verification method and versioned result.
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **missing-mapping**: No established normative AC link for this definition. Available code/tests are separately listed; do not invent a criterion. Follow-up: Phase 2: add or explicitly link feature-specific AC/TEST contract after policy review.
- OPEN **missing-test**: No dedicated simulator-to-broker-to-collector test exists. Follow-up: Phase 4: implement TEST-020 using isolated Mosquitto and synthetic identities.

### FR-044

**FR-044 — Backup** `MUST`

Definition: `specs/02-functional-requirements.md:231`

lifecycle: **active** | implementation: **partial** | verification: **manual**

AC: AC-040, AC-040a
TEST: TEST-031
Incoming links: none
Features: none

Backup export/integrity/gzip and restore procedures mapped; pruning retention and signing-key exclusion are not demonstrated by mapping.

- Source: `scripts/backup_sqlite.sh`
- Source: `scripts/restic_iot_backup.sh`
- Manual procedure/contract: `docs/backup-runbook.md` / ## Restore Check
- Manual procedure/contract: `docs/backup-runbook.md` / ### Restore Test
- Manual procedure/contract: `docs/operations-runbook.md` / ## Backup Check
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **missing-implementation**: Mapped SQLite backup script has no retention-count pruning despite normative local backup retention. Follow-up: Phase 2: disposition backup policy; separate approved implementation task for retention, never prune telemetry rows.

### FR-045

**FR-045 — Device retirement** `SHOULD` *(gap found in implementation review)*

Definition: `specs/02-functional-requirements.md:239`

lifecycle: **active** | implementation: **partial** | verification: **mixed**

AC: none
TEST: none
Incoming links: none
Features: none

Retired-device ignore filtering is implemented; full scripted credential revocation/registry/mapping lifecycle is not established.

- Source: `app/iot_home/collector.py` :: `main.on_message`
- Source: `app/iot_home/dashboard.py` :: `visible_rows`
- Source: `app/iot_home/retired_devices.py` :: `load_retired_devices`
- Available pytest: `tests/test_collector.py::test_main_ignores_retired_devices` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_dashboard.py::test_dashboard_read_routes_hide_retired_devices` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Manual procedure/contract: `docs/operations-runbook.md` / ## Add Or Replace A Sensor
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **missing-implementation**: Ignore list exists, but no complete scripted broker revocation plus mapping/registry retirement flow was located. Follow-up: Phase 2: reconcile retirement contract and schedule separately approved tooling work.
- OPEN **missing-mapping**: No established normative AC, TESTS link for this definition. Available code/tests are separately listed; do not invent a criterion. Follow-up: Phase 2: add or explicitly link feature-specific AC/TEST contract after policy review.

### FR-046

**FR-046 — Fleet version reconciliation** `MAY` *(added 2026-07-05,

Definition: `specs/02-functional-requirements.md:248`

lifecycle: **active** | implementation: **implemented** | verification: **mixed**

AC: AC-045
TEST: TEST-043
Incoming links: none
Features: none

Unit tests cover recording/cooldown and no collector command authority, not an OTA release result.

- Source: `app/iot_home/collector.py` :: `maybe_record_deployment`
- Source: `app/iot_home/db.py` :: `recent_deployment_attempt_exists`
- Source: `app/iot_home/db.py` :: `record_deployment_attempt`
- Available pytest: `tests/test_collector_deployment.py::test_mismatch_records_attempt_for_operator_action` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_collector_deployment.py::test_recent_attempt_suppresses_duplicate_deployment` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Manual procedure/contract: `docs/decision-record.md` / ## DR-022: Keep MQTT OTA Publication Operator-Only
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### NFR-001

**NFR-001 — Fleet scale** `MUST`

Definition: `specs/03-non-functional-requirements.md:3`

lifecycle: **active** | implementation: **unknown** | verification: **unverified**

AC: none
TEST: none
Incoming links: none
Features: none

Candidate measurement sites only. No 50-device/minimum-interval load, resource envelope, or 90-day latency measurement located.

- Source: `app/iot_home/collector.py` :: `main`
- Source: `app/iot_home/dashboard.py` :: `Handler.do_GET`
- Recorded evidence: none
- OPEN **insufficient-evidence**: No executable verification or precise manual procedure registered. This is not proof that the feature is absent. Follow-up: Phase 4: establish a suitable verification method and versioned result.
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **insufficient-evidence**: No versioned target-hardware load/resource/latency measurements registered. Follow-up: Phase 4: define isolated performance procedure and record exact dataset/artifact/environment.

### NFR-002

**NFR-002 — Hub hardware envelope** `MUST`

Definition: `specs/03-non-functional-requirements.md:8`

lifecycle: **active** | implementation: **unknown** | verification: **unverified**

AC: none
TEST: none
Incoming links: none
Features: none

Candidate measurement sites only. No 50-device/minimum-interval load, resource envelope, or 90-day latency measurement located.

- Source: `app/iot_home/collector.py` :: `main`
- Source: `app/iot_home/dashboard.py` :: `Handler.do_GET`
- Recorded evidence: none
- OPEN **insufficient-evidence**: No executable verification or precise manual procedure registered. This is not proof that the feature is absent. Follow-up: Phase 4: establish a suitable verification method and versioned result.
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **insufficient-evidence**: No versioned target-hardware load/resource/latency measurements registered. Follow-up: Phase 4: define isolated performance procedure and record exact dataset/artifact/environment.

### NFR-003

**NFR-003 — Dashboard latency** `SHOULD`

Definition: `specs/03-non-functional-requirements.md:13`

lifecycle: **active** | implementation: **unknown** | verification: **unverified**

AC: none
TEST: none
Incoming links: none
Features: none

Candidate measurement sites only. No 50-device/minimum-interval load, resource envelope, or 90-day latency measurement located.

- Source: `app/iot_home/collector.py` :: `main`
- Source: `app/iot_home/dashboard.py` :: `Handler.do_GET`
- Recorded evidence: none
- OPEN **insufficient-evidence**: No executable verification or precise manual procedure registered. This is not proof that the feature is absent. Follow-up: Phase 4: establish a suitable verification method and versioned result.
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **insufficient-evidence**: No versioned target-hardware load/resource/latency measurements registered. Follow-up: Phase 4: define isolated performance procedure and record exact dataset/artifact/environment.

### NFR-004

**NFR-004 — Offline autonomy** `MUST`

Definition: `specs/03-non-functional-requirements.md:17`

lifecycle: **active** | implementation: **unknown** | verification: **manual**

AC: none
TEST: none
Incoming links: none
Features: none

Weather is optional but internet access exists; full internet-down collection/config/OTA autonomy drill not established.

- Source: `app/iot_home/collector.py` :: `main`
- Source: `app/iot_home/weather.py` :: `fetch_weather_temperature_f`
- Manual procedure/contract: `docs/operations-runbook.md` / ## Common Recovery
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### NFR-005

**NFR-005 — Crash-only services** `MUST`

Definition: `specs/03-non-functional-requirements.md:21`

lifecycle: **active** | implementation: **partial** | verification: **automated**

AC: AC-043
TEST: none
Incoming links: none
Features: none

WAL/dedupe and service units mapped. Random-kill under load plus restart scenario is not covered by the dedupe test.

- Source: `app/iot_home/db.py` :: `connect`
- Source: `deploy/systemd/iot-home-collector.service`
- Source: `deploy/systemd/iot-home-dashboard.service`
- Available pytest: `tests/test_db_migrations.py::test_database_unique_index_and_recording_enforce_dedupe_contract` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### NFR-006

**NFR-006 — Device autonomy** `MUST`

Definition: `specs/03-non-functional-requirements.md:26`

lifecycle: **active** | implementation: **unknown** | verification: **manual**

AC: AC-044, AC-044a
TEST: TEST-030
Incoming links: none
Features: none

Device recovery is distinct from the separate relay watchdog. Historical prose reports outage and accelerated safety-reboot exercises; no new hardware run.

- Source: `firmware/src/main.cpp` :: `deviceSafetyRebootDelayMs`
- Source: `firmware/src/main.cpp` :: `maintainRecoveryTimers`
- Source: `firmware/src/main.cpp` :: `maintainWifi`
- Source: `firmware/src/main.cpp` :: `restartForRecovery`
- Manual procedure/contract: `docs/operations-runbook.md` / ## OTA Rollout
- Manual procedure/contract: `docs/progress-log.md` / ## Recovery Firmware Bench Gate
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### NFR-007

**NFR-007 — Data preservation** `MUST`

Definition: `specs/03-non-functional-requirements.md:31`

lifecycle: **active** | implementation: **unknown** | verification: **mixed**

AC: AC-041
TEST: TEST-005
Incoming links: none
Features: none

Temporary-database preservation and capacity assertions exist; they are not a live maintenance pass.

- Source: `app/iot_home/db_maintenance.py` :: `maintain_database`
- Source: `scripts/install_db_maintenance_timer.sh`
- Available pytest: `tests/test_db_maintenance.py::test_maintenance_preserves_rows_and_checks_backup` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_db_maintenance.py::test_maintenance_reports_capacity_and_stale_backup_alerts` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Manual procedure/contract: `docs/operations-runbook.md` / ## Backup Check
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### NFR-008

**NFR-008 — Reproducible deployment** `MUST` `[CHANGE]`

Definition: `specs/03-non-functional-requirements.md:37`

lifecycle: **active** | implementation: **partial** | verification: **unverified**

AC: AC-042
TEST: TEST-032
Incoming links: none
Features: none

Tracked installer/units are still machine-specific rather than parameterized generated templates; no fresh image drill.

- Source: `deploy/systemd/iot-home-collector.service`
- Source: `deploy/systemd/iot-home-dashboard.service`
- Source: `scripts/install_systemd_services.sh`
- Recorded evidence: none
- OPEN **insufficient-evidence**: No executable verification or precise manual procedure registered. This is not proof that the feature is absent. Follow-up: Phase 4: establish a suitable verification method and versioned result.
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **missing-implementation**: Tracked installer/units still contain fixed machine paths/users; no template generator established. Follow-up: Phase 2: record deployment discrepancy and create separately scoped parameterization task.

### NFR-009

**NFR-009 — Maintainability bounds** `MUST` `[CHANGE]`

Definition: `specs/03-non-functional-requirements.md:42`

lifecycle: **active** | implementation: **partial** | verification: **automated**

AC: none
TEST: none
Incoming links: none
Features: none

Stdlib HTTP exists, but large inline HTML/JS remains; separate static UI/shared MQTT helper targets are unmet.

- Source: `app/iot_home/dashboard.py` :: `Handler.do_GET`
- Source: `app/iot_home/dashboard.py` :: `page`
- Available pytest: `tests/test_dashboard.py::test_dashboard_read_routes_and_static_assets` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **missing-implementation**: Dashboard UI is still a large inline page() string, not packaged static assets. Follow-up: Phase 2: record architecture deviation; separate UI extraction task, not Phase 1 behavior changes.

### NFR-010

**NFR-010 — Code quality gates** `MUST`

Definition: `specs/03-non-functional-requirements.md:47`

lifecycle: **active** | implementation: **partial** | verification: **unverified**

AC: none
TEST: TEST-041
Incoming links: none
Features: none

Ruff, coverage floor, native tests and firmware compile gates are configured. clang-format enforcement and push branch policy are not fully aligned; current mapping is not a CI execution.

- Source: `.github/workflows/ci.yml`
- Source: `pyproject.toml`
- Recorded evidence: none
- OPEN **insufficient-evidence**: No executable verification or precise manual procedure registered. This is not proof that the feature is absent. Follow-up: Phase 4: establish a suitable verification method and versioned result.
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **missing-implementation**: No clang-format CI step present in the tracked workflow. Follow-up: Phase 5: reconcile formatting policy and add approved enforcement.

### NFR-011

**NFR-011 — Observability** `SHOULD`

Definition: `specs/03-non-functional-requirements.md:51`

lifecycle: **active** | implementation: **partial** | verification: **unverified**

AC: none
TEST: none
Incoming links: none
Features: none

Timestamped logging exists; structured-event completeness and secret-free exception details not exhaustively reviewed.

- Source: `app/iot_home/collector.py` :: `main`
- Source: `app/iot_home/dashboard.py` :: `Handler.log_message`
- Recorded evidence: none
- OPEN **insufficient-evidence**: No executable verification or precise manual procedure registered. This is not proof that the feature is absent. Follow-up: Phase 4: establish a suitable verification method and versioned result.
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### NFR-012

**NFR-012 — Firmware footprint** `SHOULD`

Definition: `specs/03-non-functional-requirements.md:56`

lifecycle: **active** | implementation: **unknown** | verification: **unverified**

AC: none
TEST: none
Incoming links: none
Features: none

Pinned firmware configuration/build metadata source mapped; image size, all library constraints and upgrade decision policy need per-candidate verification.

- Source: `firmware/platformio.ini`
- Recorded evidence: none
- OPEN **insufficient-evidence**: No executable verification or precise manual procedure registered. This is not proof that the feature is absent. Follow-up: Phase 4: establish a suitable verification method and versioned result.
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### NFR-013

**NFR-013 — Time and units** `MUST`

Definition: `specs/03-non-functional-requirements.md:60`

lifecycle: **active** | implementation: **partial** | verification: **automated**

AC: none
TEST: none
Incoming links: none
Features: none

API UTC normalization has tests, but persisted SQLite CURRENT_TIMESTAMP values use SQLite format rather than universal Z-suffixed ISO strings.

- Source: `app/iot_home/dashboard.py` :: `row_to_dict`
- Source: `app/iot_home/db.py` :: `record_telemetry`
- Source: `app/iot_home/weather.py` :: `format_utc`
- Source: `firmware/src/main.cpp` :: `isoTimestamp`
- Available pytest: `tests/test_dashboard.py::test_dashboard_helpers_normalize_dates_queries_and_addresses` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **policy-ambiguity**: Normative all-persisted-Z wording differs from SQLite CURRENT_TIMESTAMP storage and API normalization. Follow-up: Phase 2: decide persistence versus wire timestamp contract without silently weakening it.

### NFR-014

**NFR-014 — Documentation currency** `SHOULD`

Definition: `specs/03-non-functional-requirements.md:65`

lifecycle: **active** | implementation: **unknown** | verification: **unverified**

AC: none
TEST: none
Incoming links: none
Features: none

Spec-first convention documented; enforcement across every externally observable change is not established.

- Source: `specs/README.md`
- Recorded evidence: none
- OPEN **insufficient-evidence**: No executable verification or precise manual procedure registered. This is not proof that the feature is absent. Follow-up: Phase 4: establish a suitable verification method and versioned result.
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### SEC-001

**SEC-001 — TLS-only MQTT** `MUST` `[CHANGE]`

Definition: `specs/04-security-requirements.md:19`

lifecycle: **active** | implementation: **partial** | verification: **mixed**

AC: AC-034
TEST: TEST-033
Incoming links: none
Features: acl

ACL matrix launches an isolated authenticated real Mosquitto; it is not collector ingest, physical TLS verification, or proof every deployed listener/device has migrated.

- Source: `deploy/mosquitto/iot-home-per-device.acl`
- Source: `scripts/configure_mosquitto_tls_acl.sh`
- Available pytest: `tests/test_mqtt_acl.py::test_broker_acl_matrix_enforces_device_collector_and_admin_roles` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_mqtt_acl.py::test_tls_installer_uses_tested_acl_without_replacing_interim_acl` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Manual procedure/contract: `docs/security-hardening.md` / ## MQTT TLS And ACLs
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **insufficient-evidence**: Target per-device TLS/ACL end-state cannot be inferred from isolated broker/native tests; migration fallback and interim shared listener are documented. Follow-up: Phase 2: distinguish target policy from deployed migration; separate authorization required for fleet migration.

### SEC-002

**SEC-002 — Per-device credentials** `MUST` `[CHANGE]`

Definition: `specs/04-security-requirements.md:33`

lifecycle: **active** | implementation: **partial** | verification: **mixed**

AC: AC-034
TEST: TEST-013, TEST-033
Incoming links: none
Features: acl

Host fake serial and native typed-profile tests do not prove radio TLS or fleet migration; compiled shared migration fallback remains.

- Source: `app/iot_home/provision_mqtt.py` :: `build_profile`
- Source: `app/iot_home/provision_mqtt.py` :: `provision`
- Source: `app/iot_home/provision_mqtt.py` :: `read_password_file`
- Source: `firmware/lib/mqtt_provisioning/mqtt_provisioning.cpp` :: `parse_profile`
- Source: `firmware/src/main.cpp` :: `clearMqttProfile`
- Source: `firmware/src/main.cpp` :: `storeMqttProfile`
- Source: `scripts/add_mqtt_device_user.sh`
- Available pytest: `tests/test_provision_mqtt.py::test_password_file_requires_private_permissions` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_provision_mqtt.py::test_profile_json_is_typed_bounded_and_secret_is_not_in_repr` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_provision_mqtt.py::test_provision_waits_for_ready_and_sends_one_secret_bearing_command` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available native: `native` / `firmware/test/test_mqtt_provisioning/test_main.cpp` :: `test_tls_and_ca_are_required`
- Available native: `native` / `firmware/test/test_mqtt_provisioning/test_main.cpp` :: `test_username_must_equal_device_identity`
- Available native: `native` / `firmware/test/test_mqtt_provisioning/test_main.cpp` :: `test_valid_tls_profile_parses`
- Manual procedure/contract: `docs/operations-runbook.md` / ## USB Per-Device MQTT TLS Provisioning
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **insufficient-evidence**: Target per-device TLS/ACL end-state cannot be inferred from isolated broker/native tests; migration fallback and interim shared listener are documented. Follow-up: Phase 2: distinguish target policy from deployed migration; separate authorization required for fleet migration.

### SEC-003

**SEC-003 — Topic ACLs on every listener** `MUST` `[CHANGE]`

Definition: `specs/04-security-requirements.md:47`

lifecycle: **active** | implementation: **partial** | verification: **mixed**

AC: AC-033
TEST: TEST-023
Incoming links: none
Features: acl

ACL matrix launches an isolated authenticated real Mosquitto; it is not collector ingest, physical TLS verification, or proof every deployed listener/device has migrated.

- Source: `deploy/mosquitto/iot-home-per-device.acl`
- Source: `scripts/configure_mosquitto_tls_acl.sh`
- Available pytest: `tests/test_mqtt_acl.py::test_broker_acl_matrix_enforces_device_collector_and_admin_roles` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_mqtt_acl.py::test_tls_installer_uses_tested_acl_without_replacing_interim_acl` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Manual procedure/contract: `docs/security-hardening.md` / ## MQTT TLS And ACLs
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **insufficient-evidence**: Target per-device TLS/ACL end-state cannot be inferred from isolated broker/native tests; migration fallback and interim shared listener are documented. Follow-up: Phase 2: distinguish target policy from deployed migration; separate authorization required for fleet migration.

### SEC-004

**SEC-004 — Broker hygiene** `SHOULD`

Definition: `specs/04-security-requirements.md:65`

lifecycle: **active** | implementation: **unknown** | verification: **mixed**

AC: none
TEST: TEST-023
Incoming links: none
Features: acl

ACL matrix launches an isolated authenticated real Mosquitto; it is not collector ingest, physical TLS verification, or proof every deployed listener/device has migrated.

- Source: `deploy/mosquitto/iot-home-per-device.acl`
- Source: `scripts/configure_mosquitto_tls_acl.sh`
- Available pytest: `tests/test_mqtt_acl.py::test_broker_acl_matrix_enforces_device_collector_and_admin_roles` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_mqtt_acl.py::test_tls_installer_uses_tested_acl_without_replacing_interim_acl` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Manual procedure/contract: `docs/security-hardening.md` / ## MQTT TLS And ACLs
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **missing-mapping**: No established normative AC link for this definition. Available code/tests are separately listed; do not invent a criterion. Follow-up: Phase 2: add or explicitly link feature-specific AC/TEST contract after policy review.

### SEC-005

**SEC-005 — Signed firmware only** `MUST` (R4)

Definition: `specs/04-security-requirements.md:71`

lifecycle: **active** | implementation: **unknown** | verification: **mixed**

AC: none
TEST: TEST-012, TEST-030
Incoming links: none
Features: none

Native signature validators are injected fakes: ordering and rejection tests are not independent cryptographic verification.

- Source: `firmware/lib/ota_manifest/ota_manifest.cpp` :: `validate_download`
- Source: `firmware/lib/ota_manifest/ota_manifest.cpp` :: `validate_preflight`
- Source: `firmware/src/main.cpp` :: `applyCommandPayload`
- Source: `firmware/src/main.cpp` :: `otaMetadataSignatureValid`
- Source: `firmware/src/main.cpp` :: `otaSignatureValid`
- Source: `firmware/src/main.cpp` :: `performOtaUpdate`
- Available native: `native` / `firmware/test/test_ota_manifest/test_main.cpp` :: `test_download_gate_order_is_length_then_sha_then_signature`
- Available native: `native` / `firmware/test/test_ota_manifest/test_main.cpp` :: `test_preflight_gate_order_stops_before_signature_when_earlier_gate_fails`
- Manual procedure/contract: `docs/operations-runbook.md` / ## OTA Rollout
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **missing-mapping**: No established normative AC link for this definition. Available code/tests are separately listed; do not invent a criterion. Follow-up: Phase 2: add or explicitly link feature-specific AC/TEST contract after policy review.

### SEC-006

**SEC-006 — Anti-rollback** `MUST` (R4) `[CHANGE]` *(updated 2026-07-05)*

Definition: `specs/04-security-requirements.md:76`

lifecycle: **active** | implementation: **unknown** | verification: **mixed**

AC: AC-032
TEST: TEST-012, TEST-030
Incoming links: none
Features: none

Native signature validators are injected fakes: ordering and rejection tests are not independent cryptographic verification.

- Source: `firmware/lib/ota_manifest/ota_manifest.cpp` :: `validate_download`
- Source: `firmware/lib/ota_manifest/ota_manifest.cpp` :: `validate_preflight`
- Source: `firmware/src/main.cpp` :: `applyCommandPayload`
- Source: `firmware/src/main.cpp` :: `otaMetadataSignatureValid`
- Source: `firmware/src/main.cpp` :: `otaSignatureValid`
- Source: `firmware/src/main.cpp` :: `performOtaUpdate`
- Available native: `native` / `firmware/test/test_ota_manifest/test_main.cpp` :: `test_download_gate_order_is_length_then_sha_then_signature`
- Available native: `native` / `firmware/test/test_ota_manifest/test_main.cpp` :: `test_preflight_gate_order_stops_before_signature_when_earlier_gate_fails`
- Manual procedure/contract: `docs/operations-runbook.md` / ## OTA Rollout
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### SEC-007

**SEC-007 — Signing key custody** `MUST`

Definition: `specs/04-security-requirements.md:85`

lifecycle: **active** | implementation: **unknown** | verification: **manual**

AC: none
TEST: none
Incoming links: none
Features: none

Key path/handling procedures mapped without opening any key or environment. Key rotation rehearsal and off-site exclusion remain unverified.

- Source: `.gitignore`
- Source: `app/iot_home/publish_ota.py` :: `sign_firmware`
- Source: `scripts/restic_iot_backup.sh`
- Manual procedure/contract: `docs/backup-runbook.md` / ### Security Notes
- Manual procedure/contract: `docs/security-hardening.md` / ## Signed OTA
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **missing-mapping**: No established normative AC, TESTS link for this definition. Available code/tests are separately listed; do not invent a criterion. Follow-up: Phase 2: add or explicitly link feature-specific AC/TEST contract after policy review.

### SEC-008

**SEC-008 — Device secret hygiene** `MUST`

Definition: `specs/04-security-requirements.md:91`

lifecycle: **active** | implementation: **unknown** | verification: **mixed**

AC: none
TEST: TEST-013
Incoming links: none
Features: none

Definition inventoried; implementation and verification scope not investigated beyond explicit references.

- Source: `.gitignore`
- Source: `app/iot_home/provision_mqtt.py` :: `read_password_file`
- Source: `firmware/include/secrets.sample.h`
- Available pytest: `tests/test_provision_mqtt.py::test_password_file_requires_private_permissions` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_provision_mqtt.py::test_provision_waits_for_ready_and_sends_one_secret_bearing_command` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Manual procedure/contract: `docs/operations-runbook.md` / ## USB Per-Device MQTT TLS Provisioning
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **missing-mapping**: No established normative AC link for this definition. Available code/tests are separately listed; do not invent a criterion. Follow-up: Phase 2: add or explicitly link feature-specific AC/TEST contract after policy review.

### SEC-009

**SEC-009 — Dashboard authentication** `MUST`

Definition: `specs/04-security-requirements.md:102`

lifecycle: **active** | implementation: **implemented** | verification: **automated**

AC: AC-014, AC-016
TEST: TEST-021
Incoming links: none
Features: none

HTTP auth and explicit unauthenticated-read deployment option mapped, not live credential inspection.

- Source: `app/iot_home/dashboard.py` :: `Handler.do_POST`
- Source: `app/iot_home/dashboard.py` :: `basic_request_authorized`
- Source: `app/iot_home/dashboard.py` :: `main`
- Available pytest: `tests/test_dashboard.py::test_basic_auth_uses_configured_credentials` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_dashboard.py::test_dashboard_read_auth_floorplan_error_and_empty_system` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_dashboard.py::test_location_writes_require_auth_and_preserve_concurrent_updates` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_dashboard.py::test_main_requires_firmware_key_and_admin_credentials` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### SEC-010

**SEC-010 — Path traversal defense** `MUST`

Definition: `specs/04-security-requirements.md:121`

lifecycle: **active** | implementation: **partial** | verification: **automated**

AC: AC-015
TEST: TEST-021
Incoming links: none
Features: none

HTTP fixture exercises real local handler; exact symlink-escape scenario is not currently covered.

- Source: `app/iot_home/dashboard.py` :: `Handler.serve_firmware`
- Source: `app/iot_home/dashboard.py` :: `Handler.serve_static_file`
- Available pytest: `tests/test_dashboard.py::test_dashboard_read_routes_and_static_assets` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_dashboard.py::test_firmware_route_requires_correct_capability_key` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **missing-test**: Dedicated real HTTP symlink escape and full encoded traversal corpus are not present in collected tests. Follow-up: Phase 4: add filesystem symlink and encoded traversal regression cases; do not assume vulnerability.

### SEC-011

**SEC-011 — Output encoding** `MUST`

Definition: `specs/04-security-requirements.md:127`

lifecycle: **active** | implementation: **partial** | verification: **unverified**

AC: AC-013
TEST: none
Incoming links: none
Features: none

Page text APIs/source are mapped; malicious-location browser execution/encoding scenario is not established by existing string-presence tests.

- Source: `app/iot_home/dashboard.py` :: `page`
- Recorded evidence: none
- OPEN **insufficient-evidence**: No executable verification or precise manual procedure registered. This is not proof that the feature is absent. Follow-up: Phase 4: establish a suitable verification method and versioned result.
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **missing-mapping**: No established normative TESTS link for this definition. Available code/tests are separately listed; do not invent a criterion. Follow-up: Phase 2: add or explicitly link feature-specific AC/TEST contract after policy review.
- OPEN **missing-test**: No rendered malicious-location/XSS browser scenario identified. Follow-up: Phase 4: pin literal rendering in browser without public/live inputs.

### SEC-012

**SEC-012 — Input bounds** `MUST`

Definition: `specs/04-security-requirements.md:132`

lifecycle: **active** | implementation: **partial** | verification: **automated**

AC: AC-012
TEST: TEST-001, TEST-021
Incoming links: none
Features: none

HTTP input bounds have tests. Collector device IDs are not checked against the specified regex.

- Source: `app/iot_home/collector.py` :: `validate_status`
- Source: `app/iot_home/collector.py` :: `validate_telemetry`
- Source: `app/iot_home/dashboard.py` :: `Handler.do_POST`
- Source: `app/iot_home/dashboard.py` :: `query_int`
- Available pytest: `tests/test_dashboard.py::test_location_write_rejects_invalid_requests[-0]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_dashboard.py::test_location_write_rejects_invalid_requests[[]-None]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_dashboard.py::test_location_write_rejects_invalid_requests[not-json-None]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_dashboard.py::test_location_write_rejects_invalid_requests[xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx-4097]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_dashboard.py::test_location_write_rejects_invalid_requests[{"deviceId": "esp32-test", "location": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"}-None]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_dashboard.py::test_location_write_rejects_invalid_requests[{"deviceId": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "location": "Room"}-None]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_dashboard.py::test_location_write_rejects_invalid_requests[{"deviceId":"","location":"Room"}-None]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_dashboard.py::test_location_write_rejects_invalid_requests[{}-invalid]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_db.py::test_reading_history_bounds_limit_and_hours` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **missing-implementation**: Collector validators do not enforce ^esp32-[0-9a-f]{12}$ for telemetry or status. Follow-up: Phase 3: validate IDs before persistence/mapping/retirement/deployment handling.
- OPEN **missing-test**: Current collector tests do not assert rejection of all malformed ID shapes/types. Follow-up: Phase 3: table-driven synthetic ID tests, including subsequent valid messages.

### SEC-013

**SEC-013 — SQL safety** `MUST`

Definition: `specs/04-security-requirements.md:140`

lifecycle: **active** | implementation: **unknown** | verification: **unverified**

AC: none
TEST: none
Incoming links: none
Features: none

Parameterized value statements inspected at ingest/query sites; blanket prohibition also covers controlled migration/schema interpolation, requiring explicit review rather than declaring compliance.

- Source: `app/iot_home/db.py` :: `reading_history`
- Source: `app/iot_home/db.py` :: `record_status`
- Source: `app/iot_home/db.py` :: `record_telemetry`
- Recorded evidence: none
- OPEN **insufficient-evidence**: No executable verification or precise manual procedure registered. This is not proof that the feature is absent. Follow-up: Phase 4: establish a suitable verification method and versioned result.
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **missing-mapping**: No established normative AC, TESTS link for this definition. Available code/tests are separately listed; do not invent a criterion. Follow-up: Phase 2: add or explicitly link feature-specific AC/TEST contract after policy review.

### SEC-014

**SEC-014 — Public-repo privacy** `MUST`

Definition: `specs/04-security-requirements.md:144`

lifecycle: **active** | implementation: **unknown** | verification: **mixed**

AC: none
TEST: TEST-042
Incoming links: none
Features: none

Hash-only identifier scan and history acceptance decision mapped; this mapping is not a fresh secret scan or review of all history.

- Source: `.github/workflows/ci.yml`
- Source: `scripts/check_public_identifiers.py` :: `scan`
- Available pytest: `tests/test_public_identifier_scan.py::test_identifier_baseline_contains_hashes_not_matched_values` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_public_identifier_scan.py::test_identifier_scan_reports_kind_without_exposing_match` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Manual procedure/contract: `docs/decision-record.md` / ## DR-021: Preserve Existing Git History and Block New Identifier Residue
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **missing-mapping**: No established normative AC link for this definition. Available code/tests are separately listed; do not invent a criterion. Follow-up: Phase 2: add or explicitly link feature-specific AC/TEST contract after policy review.

### SEC-015

**SEC-015 — JSON construction on device** `SHOULD` `[CHANGE]`

Definition: `specs/04-security-requirements.md:151`

lifecycle: **active** | implementation: **unknown** | verification: **mixed**

AC: none
TEST: TEST-012
Incoming links: none
Features: none

ArduinoJson parser/construction entry points mapped. Full runtime JSON paths need candidate bench evidence; no source ref implies fleet deployment.

- Source: `firmware/lib/ota_manifest/ota_manifest.cpp` :: `parse`
- Source: `firmware/src/main.cpp` :: `applyConfigPayload`
- Source: `firmware/src/main.cpp` :: `publishTelemetry`
- Available native: `native` / `firmware/test/test_ota_manifest/test_main.cpp` :: `test_parser_rejects_invalid_json_root_and_key_confusion`
- Manual procedure/contract: `docs/operations-runbook.md` / ## OTA Rollout
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **missing-mapping**: No established normative AC link for this definition. Available code/tests are separately listed; do not invent a criterion. Follow-up: Phase 2: add or explicitly link feature-specific AC/TEST contract after policy review.

### SEC-016

**SEC-016 — Firmware download capability key** `MUST` *(added 2026-07-02)*

Definition: `specs/04-security-requirements.md:163`

lifecycle: **active** | implementation: **implemented** | verification: **automated**

AC: AC-017
TEST: TEST-021
Incoming links: none
Features: none

Definition inventoried; implementation and verification scope not investigated beyond explicit references.

- Source: `app/iot_home/dashboard.py` :: `Handler.log_message`
- Source: `app/iot_home/dashboard.py` :: `firmware_request_authorized`
- Source: `app/iot_home/publish_ota.py` :: `firmware_download_url`
- Available pytest: `tests/test_dashboard.py::test_dashboard_access_log_redacts_query_string` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_dashboard.py::test_firmware_route_requires_correct_capability_key` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_publish_ota.py::test_firmware_download_url_requires_and_encodes_key` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### TECH-001

**TECH-001 — Language & runtime** `MUST`

Definition: `specs/05-technical-requirements.md:5`

lifecycle: **active** | implementation: **partial** | verification: **unverified**

AC: none
TEST: none
Incoming links: none
Features: none

Python packaging and paho are declared; cryptography runtime dependency and signing backend target are not implemented as specified.

- Source: `app/iot_home/publish_ota.py` :: `sign_firmware`
- Source: `pyproject.toml`
- Recorded evidence: none
- OPEN **insufficient-evidence**: No executable verification or precise manual procedure registered. This is not proof that the feature is absent. Follow-up: Phase 4: establish a suitable verification method and versioned result.
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### TECH-002

**TECH-002 — Dependency budget** `MUST`

Definition: `specs/05-technical-requirements.md:9`

lifecycle: **active** | implementation: **partial** | verification: **unverified**

AC: none
TEST: TEST-004
Incoming links: none
Features: none

Python packaging and paho are declared; cryptography runtime dependency and signing backend target are not implemented as specified.

- Source: `app/iot_home/publish_ota.py` :: `sign_firmware`
- Source: `pyproject.toml`
- Recorded evidence: none
- OPEN **insufficient-evidence**: No executable verification or precise manual procedure registered. This is not proof that the feature is absent. Follow-up: Phase 4: establish a suitable verification method and versioned result.
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **missing-implementation**: Runtime signs with openssl subprocess and pyproject declares paho only, not normative cryptography. Follow-up: Phase 2: disposition dependency/backend mismatch; Phase 4 strengthens crypto tests without unapproved runtime rewrite.

### TECH-003

**TECH-003 — Storage** `MUST`

Definition: `specs/05-technical-requirements.md:14`

lifecycle: **active** | implementation: **partial** | verification: **automated**

AC: none
TEST: TEST-006
Incoming links: none
Features: none

WAL and migrations mapped. Dashboard connections are writable and management writes exist, so read-only-reader/single-writer target needs reconciliation.

- Source: `app/iot_home/dashboard.py` :: `Handler.do_GET`
- Source: `app/iot_home/db.py` :: `apply_migrations`
- Source: `app/iot_home/db.py` :: `connect`
- Available pytest: `tests/test_db_migrations.py::test_fresh_database_migrates_to_current_and_is_idempotent` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **policy-ambiguity**: Read-only reader/single-writer wording differs from dashboard migration/management writes. Follow-up: Phase 2: clarify ownership and connection policy before refactor.

### TECH-004

**TECH-004 — Web server** `MUST`

Definition: `specs/05-technical-requirements.md:18`

lifecycle: **active** | implementation: **partial** | verification: **automated**

AC: none
TEST: none
Incoming links: none
Features: none

Stdlib HTTP exists, but large inline HTML/JS remains; separate static UI/shared MQTT helper targets are unmet.

- Source: `app/iot_home/dashboard.py` :: `Handler.do_GET`
- Source: `app/iot_home/dashboard.py` :: `page`
- Available pytest: `tests/test_dashboard.py::test_dashboard_read_routes_and_static_assets` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **missing-implementation**: Dashboard UI is still a large inline page() string, not packaged static assets. Follow-up: Phase 2: record architecture deviation; separate UI extraction task, not Phase 1 behavior changes.

### TECH-005

**TECH-005 — Service management** `MUST`

Definition: `specs/05-technical-requirements.md:24`

lifecycle: **active** | implementation: **partial** | verification: **unverified**

AC: none
TEST: TEST-032
Incoming links: none
Features: none

Tracked installer/units are still machine-specific rather than parameterized generated templates; no fresh image drill.

- Source: `deploy/systemd/iot-home-collector.service`
- Source: `deploy/systemd/iot-home-dashboard.service`
- Source: `scripts/install_systemd_services.sh`
- Recorded evidence: none
- OPEN **insufficient-evidence**: No executable verification or precise manual procedure registered. This is not proof that the feature is absent. Follow-up: Phase 4: establish a suitable verification method and versioned result.
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **missing-implementation**: Tracked installer/units still contain fixed machine paths/users; no template generator established. Follow-up: Phase 2: record deployment discrepancy and create separately scoped parameterization task.

### TECH-006

**TECH-006 — Broker** `MUST`

Definition: `specs/05-technical-requirements.md:30`

lifecycle: **active** | implementation: **unknown** | verification: **mixed**

AC: none
TEST: none
Incoming links: none
Features: none

ACL matrix launches an isolated authenticated real Mosquitto; it is not collector ingest, physical TLS verification, or proof every deployed listener/device has migrated.

- Source: `deploy/mosquitto/iot-home-per-device.acl`
- Source: `scripts/configure_mosquitto_tls_acl.sh`
- Available pytest: `tests/test_mqtt_acl.py::test_broker_acl_matrix_enforces_device_collector_and_admin_roles` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_mqtt_acl.py::test_tls_installer_uses_tested_acl_without_replacing_interim_acl` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Manual procedure/contract: `docs/security-hardening.md` / ## MQTT TLS And ACLs
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### TECH-010

**TECH-010 — Platform pinning** `MUST` `[CHANGE]`

Definition: `specs/05-technical-requirements.md:36`

lifecycle: **active** | implementation: **unknown** | verification: **unverified**

AC: none
TEST: TEST-041
Incoming links: none
Features: none

Pinned firmware configuration/build metadata source mapped; image size, all library constraints and upgrade decision policy need per-candidate verification.

- Source: `firmware/platformio.ini`
- Recorded evidence: none
- OPEN **insufficient-evidence**: No executable verification or precise manual procedure registered. This is not proof that the feature is absent. Follow-up: Phase 4: establish a suitable verification method and versioned result.
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### TECH-011

**TECH-011 — Libraries** `MUST`

Definition: `specs/05-technical-requirements.md:42`

lifecycle: **active** | implementation: **partial** | verification: **unverified**

AC: none
TEST: TEST-041
Incoming links: none
Features: none

Pinned firmware configuration/build metadata source mapped; image size, all library constraints and upgrade decision policy need per-candidate verification.

- Source: `firmware/platformio.ini`
- Recorded evidence: none
- OPEN **insufficient-evidence**: No executable verification or precise manual procedure registered. This is not proof that the feature is absent. Follow-up: Phase 4: establish a suitable verification method and versioned result.
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### TECH-012

**TECH-012 — Crypto APIs** `MUST` `[CHANGE]`

Definition: `specs/05-technical-requirements.md:48`

lifecycle: **active** | implementation: **unknown** | verification: **unverified**

AC: none
TEST: TEST-012, TEST-041
Incoming links: none
Features: none

Version-wrapper crypto entry points mapped; IDF watchdog API portability needs platform-upgrade verification, not inferred from one build.

- Source: `firmware/src/main.cpp` :: `otaMetadataSignatureValid`
- Source: `firmware/src/main.cpp` :: `otaSignatureValid`
- Recorded evidence: none
- OPEN **insufficient-evidence**: No executable verification or precise manual procedure registered. This is not proof that the feature is absent. Follow-up: Phase 4: establish a suitable verification method and versioned result.
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### TECH-013

**TECH-013 — Testable firmware layout** `SHOULD`

Definition: `specs/05-technical-requirements.md:58`

lifecycle: **active** | implementation: **unknown** | verification: **automated**

AC: none
TEST: TEST-010
Incoming links: none
Features: none

Definition inventoried; implementation and verification scope not investigated beyond explicit references.

- Source: `firmware/lib/mqtt_provisioning/mqtt_provisioning.cpp`
- Source: `firmware/lib/ota_manifest/ota_manifest.cpp`
- Source: `firmware/lib/sensor_core/sensor_core.cpp`
- Available native: `native` / `firmware/test/test_ota_manifest/test_main.cpp` :: `test_parser_accepts_typed_manifest_and_decodes_json_escapes`
- Available native: `native` / `firmware/test/test_sensor_core/test_main.cpp` :: `test_median_handles_odd_even_and_invalid_counts`
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### TECH-014

**TECH-014 — Build metadata** `MUST`

Definition: `specs/05-technical-requirements.md:63`

lifecycle: **active** | implementation: **unknown** | verification: **unverified**

AC: none
TEST: TEST-041
Incoming links: none
Features: none

Pinned firmware configuration/build metadata source mapped; image size, all library constraints and upgrade decision policy need per-candidate verification.

- Source: `firmware/platformio.ini`
- Recorded evidence: none
- OPEN **insufficient-evidence**: No executable verification or precise manual procedure registered. This is not proof that the feature is absent. Follow-up: Phase 4: establish a suitable verification method and versioned result.
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### TECH-020

**TECH-020 — CI pipeline** `MUST` `[CHANGE]`

Definition: `specs/05-technical-requirements.md:69`

lifecycle: **active** | implementation: **unknown** | verification: **unverified**

AC: none
TEST: TEST-040, TEST-041
Incoming links: none
Features: none

Ruff, coverage floor, native tests and firmware compile gates are configured. clang-format enforcement and push branch policy are not fully aligned; current mapping is not a CI execution.

- Source: `.github/workflows/ci.yml`
- Source: `pyproject.toml`
- Recorded evidence: none
- OPEN **insufficient-evidence**: No executable verification or precise manual procedure registered. This is not proof that the feature is absent. Follow-up: Phase 4: establish a suitable verification method and versioned result.
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### TECH-021

**TECH-021 — Reproducible firmware builds** `SHOULD`

Definition: `specs/05-technical-requirements.md:82`

lifecycle: **active** | implementation: **missing** | verification: **unverified**

AC: none
TEST: none
Incoming links: none
Features: none

Workflow archives Python coverage, not firmware.bin plus digest per commit.

- Source: `.github/workflows/ci.yml`
- Recorded evidence: none
- OPEN **insufficient-evidence**: No executable verification or precise manual procedure registered. This is not proof that the feature is absent. Follow-up: Phase 4: establish a suitable verification method and versioned result.
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **missing-implementation**: No firmware binary/SHA artifact upload exists in tracked workflow. Follow-up: Phase 5: archive clean CI/sample build with retention/privacy labels; not production-signed evidence.

### TECH-022

**TECH-022 — No deploy from laptops** `SHOULD`

Definition: `specs/05-technical-requirements.md:86`

lifecycle: **active** | implementation: **unknown** | verification: **manual**

AC: none
TEST: TEST-043
Incoming links: none
Features: none

Operator hub staging procedure is documented; not proof all historical staging occurred on the hub.

- Source: `app/iot_home/publish_ota.py` :: `stage_firmware`
- Manual procedure/contract: `docs/operations-runbook.md` / ## OTA Rollout
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### TEST-001

**TEST-001 — Collector validation** `MUST`

Definition: `specs/09-testing-strategy.md:8`

lifecycle: **active** | implementation: **partial** | verification: **automated**

AC: none
TEST: none
Incoming links: AC-004, AC-006, AC-009, API-010, API-011, FR-020, FR-021, FR-022, SEC-012
Features: none

Service test uses a fake MQTT client. Current validation covers required fields/ranges/seq, not topic identity or the SEC-012 ID regex.

- Source: `app/iot_home/collector.py` :: `main.on_connect`
- Source: `app/iot_home/collector.py` :: `main.on_message`
- Source: `app/iot_home/collector.py` :: `validate_status`
- Source: `app/iot_home/collector.py` :: `validate_telemetry`
- Available pytest: `tests/test_collector.py::test_main_processes_messages_reconnects_and_samples_temperature` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_collector.py::test_validate_status_rejects_invalid_payloads[payload0-missing status field]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_collector.py::test_validate_status_rejects_invalid_payloads[payload1-invalid]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_collector.py::test_validate_telemetry_accepts_range_edges` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_collector.py::test_validate_telemetry_rejects_invalid_payloads[payload0-missing telemetry fields]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_collector.py::test_validate_telemetry_rejects_invalid_payloads[payload1-temperature out of range]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_collector.py::test_validate_telemetry_rejects_invalid_payloads[payload2-humidity out of range]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_collector.py::test_validate_telemetry_rejects_invalid_payloads[payload3-could not convert]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_collector.py::test_validate_telemetry_rejects_invalid_payloads[payload4-missing telemetry fields: seq]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_collector.py::test_validate_telemetry_rejects_invalid_payloads[payload5-invalid telemetry seq]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **missing-implementation**: Collector handler does not enforce topic/payload identity equality. Follow-up: Phase 3: add mismatch/malformed topic rejection before all writes with synthetic fixtures.
- OPEN **missing-test**: No collected test currently asserts rejection of topic/payload mismatch. Follow-up: Phase 3: add identity regression cases to collector tests.

### TEST-002

**TEST-002 — Persistence & dedupe** `MUST`

Definition: `specs/09-testing-strategy.md:13`

lifecycle: **active** | implementation: **implemented** | verification: **automated**

AC: none
TEST: none
Incoming links: AC-005, AC-008, API-021, API-022, DATA-001, DATA-002, DATA-004, FR-015, FR-023, FR-024
Features: dedupe

Covers dedupe, sentinel exemption, and lossless legacy duplicate handling at the SQLite boundary; not real MQTT redelivery.

- Source: `app/iot_home/db.py` :: `record_telemetry`
- Source: `app/iot_home/migrations/002_readings_dedupe.sql`
- Available pytest: `tests/test_db.py::test_record_telemetry_dedupes_repeated_device_seq_datetime` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_db_migrations.py::test_database_unique_index_and_recording_enforce_dedupe_contract` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_db_migrations.py::test_version_one_migration_preserves_legacy_duplicates_and_indexes_canonical_row` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### TEST-003

**TEST-003 — Location & floorplan config** `MUST`

Definition: `specs/09-testing-strategy.md:18`

lifecycle: **active** | implementation: **implemented** | verification: **automated**

AC: none
TEST: none
Incoming links: API-023, API-024, DATA-003, FR-025, FR-035
Features: none

Definition inventoried; implementation and verification scope not investigated beyond explicit references.

- Source: `app/iot_home/floorplan.py` :: `load_floorplan`
- Source: `app/iot_home/locations.py` :: `load_locations`
- Available pytest: `tests/test_floorplan.py::test_load_floorplan_rejects_invalid_shapes[payload0-must contain a JSON object]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_floorplan.py::test_load_floorplan_rejects_invalid_shapes[payload1-zones must be a list]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_floorplan.py::test_load_floorplan_rejects_invalid_shapes[payload2-location must be]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_floorplan.py::test_load_floorplan_rejects_invalid_shapes[payload3-x must be a number]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_locations.py::test_load_locations_rejects_non_string_values` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### TEST-004

**TEST-004 — OTA staging** `MUST` (R4)

Definition: `specs/09-testing-strategy.md:22`

lifecycle: **active** | implementation: **partial** | verification: **automated**

AC: none
TEST: none
Incoming links: API-013, API-014, DATA-008, FR-040, TECH-002
Features: none

Staging/signing tests mock subprocess/signature helpers; no real independent ECDSA verification. Runtime signing uses openssl rather than normative cryptography library.

- Source: `app/iot_home/publish_ota.py` :: `sha256_file`
- Source: `app/iot_home/publish_ota.py` :: `sign_firmware`
- Source: `app/iot_home/publish_ota.py` :: `sign_metadata`
- Source: `app/iot_home/publish_ota.py` :: `stage_firmware`
- Available pytest: `tests/test_publish_ota.py::test_main_stages_and_optionally_publishes` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_publish_ota.py::test_sha256_file_hashes_complete_binary` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_publish_ota.py::test_signing_helpers_invoke_openssl_and_return_hex` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_publish_ota.py::test_stage_firmware_copies_binary_and_writes_manifest` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **missing-test**: Existing signing/staging tests mock signing; signature validity under independent public-key verification is untested. Follow-up: Phase 4: disposable key and real staged image/metadata verification with tamper and wrong-key cases.

### TEST-005

**TEST-005 — Preservation maintenance** `MUST`

Definition: `specs/09-testing-strategy.md:27`

lifecycle: **active** | implementation: **implemented** | verification: **mixed**

AC: none
TEST: none
Incoming links: AC-041, DATA-005, NFR-007
Features: none

Temporary-database preservation and capacity assertions exist; they are not a live maintenance pass.

- Source: `app/iot_home/db_maintenance.py` :: `maintain_database`
- Source: `scripts/install_db_maintenance_timer.sh`
- Available pytest: `tests/test_db_maintenance.py::test_maintenance_preserves_rows_and_checks_backup` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_db_maintenance.py::test_maintenance_reports_capacity_and_stale_backup_alerts` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Manual procedure/contract: `docs/operations-runbook.md` / ## Backup Check
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### TEST-006

**TEST-006 — Migrations** `MUST`

Definition: `specs/09-testing-strategy.md:32`

lifecycle: **active** | implementation: **implemented** | verification: **automated**

AC: none
TEST: none
Incoming links: DATA-006, TECH-003
Features: none

Definition inventoried; implementation and verification scope not investigated beyond explicit references.

- Source: `app/iot_home/db.py` :: `apply_migrations`
- Source: `app/iot_home/db.py` :: `validate_schema`
- Available pytest: `tests/test_db_migrations.py::test_concurrent_start_skips_migration_completed_while_waiting_for_lock` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_db_migrations.py::test_failed_legacy_adoption_rolls_back_version_and_created_tables` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_db_migrations.py::test_fresh_database_migrates_to_current_and_is_idempotent` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_db_migrations.py::test_migration_rejects_database_from_newer_schema` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### TEST-007

**TEST-007 — Dashboard presentation contract** `SHOULD` (R5)

Definition: `specs/09-testing-strategy.md:38`

lifecycle: **active** | implementation: **partial** | verification: **automated**

AC: none
TEST: none
Incoming links: AC-018, FR-030, FR-032
Features: dashboard

String contract assertions only; no rendered JS interaction test registered.

- Source: `app/iot_home/dashboard.py` :: `page`
- Available pytest: `tests/test_dashboard.py::test_dashboard_page_keeps_attic_and_thermal_sorting_contract` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### TEST-010

**TEST-010 — Filter logic** `MUST`

Definition: `specs/09-testing-strategy.md:46`

lifecycle: **active** | implementation: **implemented** | verification: **automated**

AC: none
TEST: none
Incoming links: AC-002, FR-003, FR-004, FR-005, TECH-013
Features: none

Pure filter plausibility boundary assertions are available. Native state-machine tests cover candidate confirmation, not physical DHT22 behavior.

- Source: `firmware/lib/sensor_core/sensor_core.cpp` :: `SensorFilter::accept`
- Source: `firmware/lib/sensor_core/sensor_core.cpp` :: `SensorFilter::filtered_reading`
- Available native: `native` / `firmware/test/test_sensor_core/test_main.cpp` :: `test_filter_enforces_plausibility_bounds`
- Available native: `native` / `firmware/test/test_sensor_core/test_main.cpp` :: `test_filter_reports_window_medians_and_resets`
- Available native: `native` / `firmware/test/test_sensor_core/test_main.cpp` :: `test_filter_requires_three_consistent_outliers`
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### TEST-011

**TEST-011 — Publish policy** `MUST`

Definition: `specs/09-testing-strategy.md:50`

lifecycle: **active** | implementation: **implemented** | verification: **automated**

AC: none
TEST: none
Incoming links: FR-006
Features: none

Definition inventoried; implementation and verification scope not investigated beyond explicit references.

- Source: `firmware/lib/sensor_core/sensor_core.cpp` :: `PublishPolicy::should_publish`
- Available native: `native` / `firmware/test/test_sensor_core/test_main.cpp` :: `test_publish_policy_handles_initial_interval_and_confirmed_change`
- Available native: `native` / `firmware/test/test_sensor_core/test_main.cpp` :: `test_publish_policy_resets_confirmation_after_small_change`
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### TEST-012

**TEST-012 — Manifest validation** `MUST` (R4)

Definition: `specs/09-testing-strategy.md:54`

lifecycle: **active** | implementation: **implemented** | verification: **automated**

AC: none
TEST: none
Incoming links: API-013, FR-010, FR-011, FR-012, SEC-005, SEC-006, SEC-015, TECH-012
Features: none

Download/flash/signature adapters are fakes as allowed by the native test contract.

- Source: `firmware/lib/ota_manifest/ota_manifest.cpp` :: `parse`
- Source: `firmware/lib/ota_manifest/ota_manifest.cpp` :: `validate_download`
- Available native: `native` / `firmware/test/test_ota_manifest/test_main.cpp` :: `test_download_gate_order_is_length_then_sha_then_signature`
- Available native: `native` / `firmware/test/test_ota_manifest/test_main.cpp` :: `test_parser_rejects_invalid_json_root_and_key_confusion`
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### TEST-013

**TEST-013 — MQTT provisioning profile validation** `MUST`

Definition: `specs/09-testing-strategy.md:64`

lifecycle: **active** | implementation: **implemented** | verification: **mixed**

AC: none
TEST: none
Incoming links: API-034, FR-042, SEC-002, SEC-008
Features: acl

Host fake serial and native typed-profile tests do not prove radio TLS or fleet migration; compiled shared migration fallback remains.

- Source: `app/iot_home/provision_mqtt.py` :: `build_profile`
- Source: `app/iot_home/provision_mqtt.py` :: `provision`
- Source: `app/iot_home/provision_mqtt.py` :: `read_password_file`
- Source: `firmware/lib/mqtt_provisioning/mqtt_provisioning.cpp` :: `parse_profile`
- Source: `firmware/src/main.cpp` :: `clearMqttProfile`
- Source: `firmware/src/main.cpp` :: `storeMqttProfile`
- Source: `scripts/add_mqtt_device_user.sh`
- Available pytest: `tests/test_provision_mqtt.py::test_password_file_requires_private_permissions` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_provision_mqtt.py::test_profile_json_is_typed_bounded_and_secret_is_not_in_repr` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_provision_mqtt.py::test_provision_waits_for_ready_and_sends_one_secret_bearing_command` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available native: `native` / `firmware/test/test_mqtt_provisioning/test_main.cpp` :: `test_tls_and_ca_are_required`
- Available native: `native` / `firmware/test/test_mqtt_provisioning/test_main.cpp` :: `test_username_must_equal_device_identity`
- Available native: `native` / `firmware/test/test_mqtt_provisioning/test_main.cpp` :: `test_valid_tls_profile_parses`
- Manual procedure/contract: `docs/operations-runbook.md` / ## USB Per-Device MQTT TLS Provisioning
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### TEST-020

**TEST-020 — End-to-end ingest** `MUST`

Definition: `specs/09-testing-strategy.md:74`

lifecycle: **active** | implementation: **partial** | verification: **automated**

AC: none
TEST: none
Incoming links: AC-003, AC-004, AC-005, AC-007, API-001, FR-007, FR-008, FR-020, FR-021, FR-023, FR-024, FR-043
Features: dedupe

Related fake-client unit coverage only; this is NOT the required isolated real broker + collector + simulator integration.

- Source: `app/iot_home/collector.py` :: `main`
- Source: `app/iot_home/simulator.py` :: `main`
- Available pytest: `tests/test_collector.py::test_main_processes_messages_reconnects_and_samples_temperature` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **missing-test**: No executable real broker/collector/simulator ingest + LWT + replay-dedupe scenario located. ACL matrix does not exercise ingest. Follow-up: Phase 4: add bounded-wait isolated broker E2E without production endpoints.

### TEST-021

**TEST-021 — HTTP handler security** `MUST`

Definition: `specs/09-testing-strategy.md:79`

lifecycle: **active** | implementation: **partial** | verification: **automated**

AC: none
TEST: none
Incoming links: AC-012, AC-014, AC-015, AC-016, AC-017, API-025, API-026, API-027, FR-037, SEC-009, SEC-010, SEC-012, SEC-016
Features: dashboard

Real local HTTP fixture covers portions, not complete encoded/doubled/symlink corpus or every path-disclosure case.

- Source: `app/iot_home/dashboard.py` :: `Handler.do_GET`
- Source: `app/iot_home/dashboard.py` :: `Handler.serve_static_file`
- Available pytest: `tests/test_dashboard.py::test_dashboard_read_routes_and_static_assets` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_dashboard.py::test_firmware_route_requires_correct_capability_key` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_dashboard.py::test_location_write_rejects_invalid_requests[-0]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_dashboard.py::test_location_write_rejects_invalid_requests[[]-None]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_dashboard.py::test_location_write_rejects_invalid_requests[not-json-None]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_dashboard.py::test_location_write_rejects_invalid_requests[xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx-4097]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_dashboard.py::test_location_write_rejects_invalid_requests[{"deviceId": "esp32-test", "location": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"}-None]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_dashboard.py::test_location_write_rejects_invalid_requests[{"deviceId": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "location": "Room"}-None]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_dashboard.py::test_location_write_rejects_invalid_requests[{"deviceId":"","location":"Room"}-None]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_dashboard.py::test_location_write_rejects_invalid_requests[{}-invalid]` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **missing-test**: Dedicated real HTTP symlink escape and full encoded traversal corpus are not present in collected tests. Follow-up: Phase 4: add filesystem symlink and encoded traversal regression cases; do not assume vulnerability.

### TEST-022

**TEST-022 — API contract** `MUST`

Definition: `specs/09-testing-strategy.md:84`

lifecycle: **active** | implementation: **partial** | verification: **automated**

AC: none
TEST: none
Incoming links: AC-010, AC-011, API-021, API-022, API-023, FR-030, FR-031, FR-032, FR-035
Features: dashboard

Response assertions exist, but normative golden-file JSON contract fixtures have not been located.

- Source: `app/iot_home/dashboard.py` :: `Handler.do_GET`
- Available pytest: `tests/test_dashboard.py::test_dashboard_read_routes_and_static_assets` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **missing-test**: No golden-file API schema fixture set located; present assertions are partial contract checks. Follow-up: Phase 4: cover promised JSON shapes without conflating route availability with schema coverage.

### TEST-023

**TEST-023 — Broker ACL matrix** `SHOULD`

Definition: `specs/09-testing-strategy.md:88`

lifecycle: **active** | implementation: **implemented** | verification: **mixed**

AC: none
TEST: none
Incoming links: AC-033, SEC-003, SEC-004
Features: acl

ACL matrix launches an isolated authenticated real Mosquitto; it is not collector ingest, physical TLS verification, or proof every deployed listener/device has migrated.

- Source: `deploy/mosquitto/iot-home-per-device.acl`
- Source: `scripts/configure_mosquitto_tls_acl.sh`
- Available pytest: `tests/test_mqtt_acl.py::test_broker_acl_matrix_enforces_device_collector_and_admin_roles` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_mqtt_acl.py::test_tls_installer_uses_tested_acl_without_replacing_interim_acl` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Manual procedure/contract: `docs/security-hardening.md` / ## MQTT TLS And ACLs
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### TEST-030

**TEST-030 — Release bench checklist** `MUST`

Definition: `specs/09-testing-strategy.md:98`

lifecycle: **active** | implementation: **unknown** | verification: **manual**

AC: none
TEST: none
Incoming links: AC-001, AC-020, AC-021, AC-030, AC-031, AC-032, AC-040, AC-040a, AC-044, AC-044a, FR-002, FR-009, FR-010, FR-011, FR-012, FR-013, FR-014, FR-040, NFR-006, SEC-005, SEC-006
Features: none

Release/rollout procedure is manual. Current publisher does not print the complete bench-to-batch rule; hardware gate remains operator responsibility.

- Source: `app/iot_home/publish_ota.py` :: `main`
- Manual procedure/contract: `docs/operations-runbook.md` / ## OTA Rollout
- Recorded evidence: release-2026080703-reported-bench
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### TEST-031

**TEST-031 — Restore drill** `MUST`

Definition: `specs/09-testing-strategy.md:109`

lifecycle: **active** | implementation: **unknown** | verification: **manual**

AC: none
TEST: none
Incoming links: AC-040, AC-040a, DATA-007, FR-044
Features: none

Backup export/integrity/gzip and restore procedures mapped; pruning retention and signing-key exclusion are not demonstrated by mapping.

- Source: `scripts/backup_sqlite.sh`
- Source: `scripts/restic_iot_backup.sh`
- Manual procedure/contract: `docs/backup-runbook.md` / ## Restore Check
- Manual procedure/contract: `docs/backup-runbook.md` / ### Restore Test
- Manual procedure/contract: `docs/operations-runbook.md` / ## Backup Check
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### TEST-032

**TEST-032 — Fresh-install drill** `SHOULD`

Definition: `specs/09-testing-strategy.md:115`

lifecycle: **active** | implementation: **partial** | verification: **unverified**

AC: none
TEST: none
Incoming links: AC-042, NFR-008, TECH-005
Features: none

Tracked installer/units are still machine-specific rather than parameterized generated templates; no fresh image drill.

- Source: `deploy/systemd/iot-home-collector.service`
- Source: `deploy/systemd/iot-home-dashboard.service`
- Source: `scripts/install_systemd_services.sh`
- Recorded evidence: none
- OPEN **insufficient-evidence**: No executable verification or precise manual procedure registered. This is not proof that the feature is absent. Follow-up: Phase 4: establish a suitable verification method and versioned result.
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.
- OPEN **missing-implementation**: Tracked installer/units still contain fixed machine paths/users; no template generator established. Follow-up: Phase 2: record deployment discrepancy and create separately scoped parameterization task.

### TEST-033

**TEST-033 — Per-device TLS bench migration** `MUST`

Definition: `specs/09-testing-strategy.md:119`

lifecycle: **active** | implementation: **unknown** | verification: **manual**

AC: none
TEST: none
Incoming links: AC-034, FR-042, SEC-001, SEC-002
Features: acl

Physical TLS/profile migration checklist must identify exact candidate and preserve fallback/rollback state; no new device operation.

- Source: `app/iot_home/provision_mqtt.py` :: `provision`
- Source: `firmware/src/main.cpp` :: `loadMqttSettings`
- Manual procedure/contract: `docs/operations-runbook.md` / ## USB Per-Device MQTT TLS Provisioning
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### TEST-040

**TEST-040 — Coverage gate** `MUST`

Definition: `specs/09-testing-strategy.md:133`

lifecycle: **active** | implementation: **implemented** | verification: **unverified**

AC: none
TEST: none
Incoming links: TECH-020
Features: none

Ruff, coverage floor, native tests and firmware compile gates are configured. clang-format enforcement and push branch policy are not fully aligned; current mapping is not a CI execution.

- Source: `.github/workflows/ci.yml`
- Source: `pyproject.toml`
- Recorded evidence: none
- OPEN **insufficient-evidence**: No executable verification or precise manual procedure registered. This is not proof that the feature is absent. Follow-up: Phase 4: establish a suitable verification method and versioned result.
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### TEST-041

**TEST-041 — Static analysis** `MUST`

Definition: `specs/09-testing-strategy.md:145`

lifecycle: **active** | implementation: **unknown** | verification: **unverified**

AC: none
TEST: none
Incoming links: NFR-010, TECH-010, TECH-011, TECH-012, TECH-014, TECH-020
Features: none

Ruff, coverage floor, native tests and firmware compile gates are configured. clang-format enforcement and push branch policy are not fully aligned; current mapping is not a CI execution. Baseline PlatformIO check returned exit 0/PASSED but emitted one HIGH cppcheck preprocessing error in ArduinoJson Polyfills; static-analysis result is qualified/limited, not clean.

- Source: `.github/workflows/ci.yml`
- Source: `pyproject.toml`
- Recorded evidence: none
- OPEN **insufficient-evidence**: No executable verification or precise manual procedure registered. This is not proof that the feature is absent. Follow-up: Phase 4: establish a suitable verification method and versioned result.
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### TEST-042

**TEST-042 — Secret/identifier scan** `MUST`

Definition: `specs/09-testing-strategy.md:150`

lifecycle: **active** | implementation: **implemented** | verification: **mixed**

AC: none
TEST: none
Incoming links: SEC-014
Features: none

Hash-only identifier scan and history acceptance decision mapped; this mapping is not a fresh secret scan or review of all history.

- Source: `.github/workflows/ci.yml`
- Source: `scripts/check_public_identifiers.py` :: `scan`
- Available pytest: `tests/test_public_identifier_scan.py::test_identifier_baseline_contains_hashes_not_matched_values` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Available pytest: `tests/test_public_identifier_scan.py::test_identifier_scan_reports_kind_without_exposing_match` — Mapped assertions only; not the complete normative contract, and not an execution result.
- Manual procedure/contract: `docs/decision-record.md` / ## DR-021: Preserve Existing Git History and Block New Identifier Residue
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

### TEST-043

**TEST-043 — Rollout safety rule** `MUST`

Definition: `specs/09-testing-strategy.md:154`

lifecycle: **active** | implementation: **partial** | verification: **manual**

AC: none
TEST: none
Incoming links: AC-009a, AC-032a, AC-045, FR-016, FR-046, TECH-022
Features: none

Release/rollout procedure is manual. Current publisher does not print the complete bench-to-batch rule; hardware gate remains operator responsibility.

- Source: `app/iot_home/publish_ota.py` :: `main`
- Manual procedure/contract: `docs/operations-runbook.md` / ## OTA Rollout
- Recorded evidence: none
- OPEN **insufficient-evidence**: No recorded execution establishes this complete requirement for the current dirty working tree; available checks cover only their declared scope. Follow-up: Phase 4: record exact candidate, command/procedure, outcome and scope before claiming acceptance.

## Recorded evidence

### release-2026080703-reported-bench

Scope: **historical**; outcome: **reported-pass**
Date: 2026-08-08; commit: `37d6ba540a12d834ddf25ce66d1824281795d166`
Artifact: `sha256:76ff6464c2189c029b6bcf57bd660b553b3d8b0fdef90075cdbf8929bd75cf91`
Dirty-tree SHA-256: `none`
Command/procedure: `manual checklist TEST-030 (release execution reported in specs/09-testing-strategy.md)`
Versioned historical narrative reports build 2026080703 signed OTA success, cadence soak, config apply/reject/restore, rollback and bad signature rejection. Raw bench command transcript is not registered; unchanged recovery reused earlier evidence. This is not a complete new TEST-030 run and does not verify this working tree.

Versioned historical narrative reports build 2026080703 signed OTA success, cadence soak, config apply/reject/restore, rollback and bad signature rejection. Raw bench command transcript is not registered; unchanged recovery reused earlier evidence. This is not a complete new TEST-030 run and does not verify this working tree.

- Source: `specs/08-acceptance-criteria.md`
- Source: `specs/09-testing-strategy.md`
- Recorded evidence: none

## Mapping provenance

Mapping-review file snapshots, not product execution evidence. SHA256 covers each referenced file; historical execution has separate commit/artifact provenance. Dirty app/test/docs references deliberately remain local observations.

Review base commit: `f390e0b8aa5f1cc176e0e1596f56f5aadec0d6f1`
Pre-phase tracked diff SHA-256: `64010e17db4abd7dc2ecafe4c2467f83b03964b5626dde0f67fd94074dc0610c`

Snapshots identify reviewed files; they are not pass records and are not
automatically refreshed on generation. Later edits require mapping review.

- `.github/workflows/ci.yml` — SHA-256 `d3975d16d681929c52870d661bd2098948db6e2281e4a955debe2e9c10510bfd`
- `.gitignore` — SHA-256 `1086285a4272d7938750be40d77c47f2b676c0ba9bb322510facaae35f247a60`
- `app/iot_home/collector.py` — SHA-256 `076e9f8bc0d14bb318071a7faafe4ad82be95c00742f4ed434384adbd3296f8b`
- `app/iot_home/dashboard.py` — SHA-256 `f86ba51764756b776c3be06a82d32cd8503b3c29709631dc3d4c4a455fc9a607`
- `app/iot_home/db.py` — SHA-256 `1ffcae2a63e1b063f38bf01ccda0653f9c451b75d28616b4f91f40fb50e7b1b9`
- `app/iot_home/db_maintenance.py` — SHA-256 `ba96dee3f0396a32936e5348926cb3a2db996863853ce40312282f43f69a13a7`
- `app/iot_home/floorplan.py` — SHA-256 `e903628bc066934cd0822b080c344a41addc5617b18c720b8bea865cb3928cd5`
- `app/iot_home/locations.py` — SHA-256 `4c81d69c29cfe2c9aec2118a8c75212c299c2077fbabde06a271b0f15aca4c5f`
- `app/iot_home/migrations/002_readings_dedupe.sql` — SHA-256 `258710d3506be7f53bc5880504824c73a904bc9e7bf54cafccd51f0f3da22793`
- `app/iot_home/mqtt_schema.py` — SHA-256 `67a2f82b94e3e46981bbb0cc03119843878c61b2a66824de2419cabd0a953d75`
- `app/iot_home/post_reboot_check.py` — SHA-256 `40d461a8e20b0094a848900f6de281ab3bc359f3646312c096ef1c9336b7e0bc`
- `app/iot_home/provision_mqtt.py` — SHA-256 `53e1d907ac801cc0cb9e3d6cd196a5b38031cb9987aef6cfd772bfe814f5a5fb`
- `app/iot_home/publish_config.py` — SHA-256 `421cf7cf9e3a3c963e33e07ce8fa7215bc49e0aff528c4e43e30401915b2b10f`
- `app/iot_home/publish_ota.py` — SHA-256 `49f51a4126b03cbd3411568f2ab5de80b3e3698138390751cc80e7c8b4d2cc48`
- `app/iot_home/retired_devices.py` — SHA-256 `e2142cf61849678b9e29b7a69795223564d1acc6583fb50e2db805dc6497bf9e`
- `app/iot_home/simulator.py` — SHA-256 `a28cc2798cdf2090533caf0e692be5b2ec0c1cb7467b1832e7c387af4f838531`
- `app/iot_home/weather.py` — SHA-256 `6ef966d30dd2c4b269513eefb79650b0d4ba7d0d256297e5cd056d7de888fdc3`
- `deploy/mosquitto/iot-home-per-device.acl` — SHA-256 `a83d45d585ddfd4318842c8e80065225798774d7d24f0acbcf9ec8689e2a7f8a`
- `deploy/systemd/iot-home-collector.service` — SHA-256 `eda150919eff47f20568ee011d2d52728ed1d7e2cc597d39a812f7401d0b6109`
- `deploy/systemd/iot-home-dashboard.service` — SHA-256 `774ba32c295bbdf0679a55830b3cc5eb88ec04b354b3807d8034b4a56b5ff9ff`
- `docs/backup-runbook.md` — SHA-256 `d7ce2c782ddf913905410dad7df22897d48675ce79fba4e09301e8106ec780fc`
- `docs/decision-record.md` — SHA-256 `c97c7894fa9dab7dfb325269b39c2bfa456f9a2a7e33fde21e74a6a6c27a4514`
- `docs/operations-runbook.md` — SHA-256 `a132c0bc35483dbcbb9f369dd8ae833a4dfa436a696468946637af39dbc2ec11`
- `docs/progress-log.md` — SHA-256 `764b2f546e7f55366c68d9064777d4c41b81232d37f5b72f8f1a08e25eda0e11`
- `docs/security-hardening.md` — SHA-256 `844602ffcc9a12c8c1b41ae996912c8ec613f6b166ed0ffe9532816c1e942cc4`
- `firmware/include/secrets.sample.h` — SHA-256 `f87d44b59f6e7a22326b2884484df95dd88f30b2b6e6473f21a78750ae7d4144`
- `firmware/lib/mqtt_provisioning/mqtt_provisioning.cpp` — SHA-256 `3ca214b819738555c5e04a1a49399033d36f69d510284ac40c2918df01582313`
- `firmware/lib/ota_manifest/ota_manifest.cpp` — SHA-256 `95f0edc54e2bdc7bcc993bcfda97e4ecac206a4c10b14da3c10b5993d7b3c185`
- `firmware/lib/sensor_core/sensor_core.cpp` — SHA-256 `5779ed63b8372a1695959b7ed6570698a51ed55a8e997f02c305815e22a5009e`
- `firmware/platformio.ini` — SHA-256 `6734c36097b3de0afbf31d6e24876ed21cc2dd7b45314f98290a2492443d868a`
- `firmware/src/main.cpp` — SHA-256 `c3662206a56e3b2ddab530cab715c86555f7a8944ad780e5ed16ef85f8654ff7`
- `firmware/test/test_mqtt_provisioning/test_main.cpp` — SHA-256 `2793e67c47d544486a9a93b08e69f3cc149e468fea62d3e8383b5839d93f679d`
- `firmware/test/test_ota_manifest/test_main.cpp` — SHA-256 `041e65cfff526c9bdc80e6cf45292da736ae5c974b364da076f8698c9b5a8a04`
- `firmware/test/test_sensor_core/test_main.cpp` — SHA-256 `b2f83fcb81b2939e969184693f80adfe581c7dc6e2e369de1e5362290bebd6c7`
- `pyproject.toml` — SHA-256 `4374cab2a911d920d3513771c21e758d5d72be50fbbb332cb54e7d389d52879c`
- `scripts/add_mqtt_device_user.sh` — SHA-256 `86a51cd66992cebbdcc301a14bb6f26d016360140eb3a28bba7bda29687e7969`
- `scripts/backup_sqlite.sh` — SHA-256 `60b08ccdcd31a61931f8d8af597a23f0d23435263f9037a65a86afda71d8112f`
- `scripts/check_public_identifiers.py` — SHA-256 `e4a7cc3a8dd91a75377707c9645530153befb35a1b5b24e57539b930dec7d434`
- `scripts/configure_mosquitto_tls_acl.sh` — SHA-256 `a9e31a8902f98d57636b1e2eca608ea3d58e1aa502580d504bd899996e45557d`
- `scripts/install_db_maintenance_timer.sh` — SHA-256 `e28323dfd1e9e8675ae881a35f40aaf24b0b3bf610691a10319be441e989ca39`
- `scripts/install_systemd_services.sh` — SHA-256 `6b785cb944c8c36f6b73b29271816f03e0ec26e35e4ca285060343363fabcd2f`
- `scripts/restic_iot_backup.sh` — SHA-256 `0d4618c507f320ab193d66bb3ac2eecaad2065c22c189b2baaa7a5b5034be44e`
- `specs/02-functional-requirements.md` — SHA-256 `7d37ae50dde8a5870c55a4d70d18a19ead1eced5d836e4fef13167bd89b031b2`
- `specs/03-non-functional-requirements.md` — SHA-256 `5c01c2a25effa902cec8b9565419b0a5454d617b96ac37b24a1e192c0f5d58f5`
- `specs/04-security-requirements.md` — SHA-256 `2a3d34795029bade5cd7785638e78516a96231fb479bef1476aa986e500522c7`
- `specs/05-technical-requirements.md` — SHA-256 `20cdb8c10079eea9bce104ba1b786015f938197ed0da12a4bc80e8f7c5c3ded7`
- `specs/06-data-requirements.md` — SHA-256 `f0a16b7c51fbb8c773bdbe921186783f8fc7c2b454b1c204154f268f6251726d`
- `specs/07-api-interface-requirements.md` — SHA-256 `e27f08ff7107a6675929cc15e0117716e6d95a62501399086faf0846cc9f451e`
- `specs/08-acceptance-criteria.md` — SHA-256 `2c7848d936532c65319bedcea5c04d9ffbda8027b44c67bd2f2da7d7a42b390e`
- `specs/09-testing-strategy.md` — SHA-256 `97e95423a78404e5df2947b02df76b1c775c9c94343702b8cfb3f6b97a8a0235`
- `specs/README.md` — SHA-256 `ea31b271f48b767fe380d432308f16393333537eb0d71fa2c51d35a2812ba819`
- `tests/test_collector.py` — SHA-256 `131d19094bc4acffc00d650452ae0472528a396a890674a312a25af1f4061a92`
- `tests/test_collector_deployment.py` — SHA-256 `78ad64b6df35151b4d6ebd2376afa5bef87452b63a4df5368297202b186da028`
- `tests/test_dashboard.py` — SHA-256 `a358b482723136f93dbf92b78bbb157cbf0e8ff1a94cb4027e02b366e1d90560`
- `tests/test_db.py` — SHA-256 `2f65d720104c85ab698136fb4310f6d2c07907aff6fc87fbc0ea0dc3f213b537`
- `tests/test_db_maintenance.py` — SHA-256 `6f0a587275326c363f82696e3613d616d511e363a44fef4e84bc73438a221cc5`
- `tests/test_db_migrations.py` — SHA-256 `b07c4b2834b059f346c11d44bb4bba3b570e6e31ed2fe56d2b3ac966932842a1`
- `tests/test_floorplan.py` — SHA-256 `23348368f14e670a779a2c6079afb13ae6bc92f8743d48aed74a3e22c87c2e4e`
- `tests/test_locations.py` — SHA-256 `8c9376bcaf0f21c6b4bd5035eec50a1f6207e997e35887661d2c1215a4f664ff`
- `tests/test_mqtt_acl.py` — SHA-256 `4602f7b034be79d0e6d4944ebe513f17fa85d23c3013b2b31817228a7816eb54`
- `tests/test_pi_watchdog.py` — SHA-256 `93acd3604cf17cb311ce2304ae89c5149e7f506204925c6d0a0c0502b8e9391a`
- `tests/test_post_reboot_check.py` — SHA-256 `e29355c945889540ba3db398a65add3e8e8c4b184321aa60231e817a21e9ff10`
- `tests/test_provision_mqtt.py` — SHA-256 `8d555910f19b2e8a2f721c60c26bdb404603128e2171c1a46149047969d925cb`
- `tests/test_public_identifier_scan.py` — SHA-256 `d81c5f16f62819f64b957afc0a273485a42164effc0fc4ce1146b91a940e1d3f`
- `tests/test_publish_config.py` — SHA-256 `a31d1c5807b122bf3610295cbdd98ac872eda52439a45b0322be4d022584c0e0`
- `tests/test_publish_ota.py` — SHA-256 `bf9a3f15e161659aa08d6759d66346b8d2d2d87db3cdf2b532fb3707ce01de41`
- `tools/pi_watchdog.py` — SHA-256 `efc6023003653844395e23ea59dc4ab96ae82a953587854a368c5eea20d5f8d5`
