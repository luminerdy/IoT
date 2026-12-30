# 10. Acceptance Criteria (AC)

Given/When/Then criteria per feature area. Each AC lists the requirements it
verifies. An AC passes only when demonstrated by an automated test or a
recorded bench procedure.

## Telemetry pipeline

**AC-001** (FR-002…FR-006)
Given a bench device at stable room conditions, when it runs for 30 minutes,
then it publishes at the report interval (±5 s), publishes early only on a
confirmed ≥ threshold change, and publishes no reading outside plausible
ranges.

*Validated on the `0.1.8-arduinojson` candidate 2026-08-07/08:* after the final
USB-monitor-induced reset, Sunroom Test ran for a clean 60-minute observation
window. Six successive intervals were 600, 600, 600, 601, 600, and 600 seconds;
there were no early publishes, all readings were plausible, every status was
`OK`, and sequence numbers advanced monotonically.

*Final release candidate validation (build `2026080703`):* after signed OTA,
the committed artifact ran for 3,601 seconds with six successive intervals of
600, 600, 600, 600, 601, and 600 seconds. Sequence advanced from 2 through 8,
status remained `OK`, temperatures stayed within 91.8–91.9 F, humidity stayed
within 30.7–32.5%, and there were no early publishes.

**AC-002** (FR-004)
Given a single spurious DHT22 spike ≥ 8 °F, when it is not confirmed by 3
consecutive similar samples, then it never appears in published telemetry
and `numFilteredReadings` increments.

**AC-003** (FR-007, API-001)
Given a fresh MQTT subscriber connecting after telemetry was published, when
it subscribes to the telemetry topic, then it receives **no** retained
telemetry message.

**AC-004** (FR-020, FR-021, FR-023)
Given the collector running, when a valid telemetry message arrives, then a
`readings` row and updated `devices` row exist within 1 s; when a message
with missing fields, out-of-range values, or malformed JSON arrives, then no
row is written, a rejection is logged with reason, and the collector stays up.

**AC-005** (FR-024, DATA-001)
Given a telemetry message delivered twice (QoS-1 redelivery or replay), when
both copies arrive, then exactly one `readings` row exists.

**AC-006** (FR-022)
Given a message on `home/sensors/esp32-aaaaaaaaaaaa/telemetry` whose payload
says `"deviceId": "esp32-bbbbbbbbbbbb"`, then it is rejected and logged.

**AC-007** (FR-008)
Given a device that loses power, when the broker LWT fires, then the
dashboard shows the device offline within 90 s of keepalive expiry.

**AC-008** (FR-015 amendment, FR-024) *(added 2026-07-02)*
Given a device that publishes `seq=1` with the sentinel timestamp, reboots,
and publishes `seq=1` with the sentinel timestamp again, then both readings
are stored — sentinel rows are exempt from de-duplication.

**AC-009** (FR-021) *(added 2026-07-02)*
Given telemetry lacking `seq`, then it is rejected and logged; no row is
written.

**AC-009a** (FR-016) *(added 2026-07-12)*
Given the bench device running the release candidate, when it publishes
telemetry and experiences an MQTT reconnect attempt, then firmware does not
drive the onboard LED. Telemetry and connection status remain observable
through MQTT and the dashboard.

## Dashboard

**AC-010** (FR-030, API-021)
Given the mapped fleet (currently 23 devices) with recent readings, when `/api/latest` is called, then it
returns one entry per device with correct mapped locations, ordered by
location, in < 200 ms.

**AC-011** (FR-031)
Given a device online but silent for longer than `stale-seconds`, then the
UI shows it as stale (amber), distinct from offline (red) and fresh (green).

**AC-012** (FR-032, API-022, SEC-012)
Given `?hours=9999&limit=999999`, then the server clamps to 168 h / 50000
rows and returns 200 — never an error or unbounded query.

**AC-013** (SEC-011)
Given a device whose location string is `<img src=x onerror=alert(1)>`, when
the dashboard renders it, then the string appears as literal text and no
script executes.

**AC-014** (SEC-009)
Given a client without credentials, `POST /api/locations` returns 401 while
read-only dashboard routes remain available only when the explicit
`--allow-unauthenticated-read` deployment option is set. Firmware URLs still
require SEC-016 authorization.

**AC-015** (SEC-010, TEST-021)
Given requests for `/assets/../../etc/passwd`, `%2e%2e` variants, and a
symlink inside the asset dir pointing outside it, then all return 404 and no
out-of-root file content is ever served.

**AC-016** (SEC-009) *(added 2026-07-02)*
Given `DASHBOARD_USERNAME`/`DASHBOARD_PASSWORD` are unset, when the
dashboard is started, then it exits with an error citing SEC-009 because admin
writes cannot be enabled safely. With credentials set, read routes require
authentication unless `--allow-unauthenticated-read` is explicitly supplied.

**AC-017** (SEC-016) *(added 2026-07-02)*
Given a configured `FIRMWARE_DOWNLOAD_KEY`, then `/firmware/…?key=<correct>`
and operator Basic auth each return the image; a wrong or missing key
returns 401; the key comparison is constant-time.

**AC-018** (FR-030, FR-032) *(added 2026-07-10)*
Given current readings for inside, outside, attic, and separate/utility
locations, when the dashboard renders, then device cards are alphabetical by
display location, Latest Readings is hottest-first, and attic locations appear
only in the Attic temperature-history group. The graph scale always includes
75 F and 100 F reference lines while expanding to contain the selected data.

**AC-019** (FR-038, DATA-011) *(added 2026-08-04)*
Given the collector is running on the Pi, then it records CPU temperature at
600-second intervals and `/api/system` exposes the latest value and sample age;
the dashboard displays that value in its header.

**AC-019A** (FR-032, API-024B) *(added 2026-08-21)*
Given an internet weather location is configured, when the collector runs, then
it stores local outside temperature in `system_metrics` every 900 seconds.
When the dashboard refreshes, then `/api/weather` returns the latest stored
sample, `/api/weather/history` returns the selected-window samples, and the
temperature graph displays them as a selectable line in the Outside group.
Given no weather samples exist, then the dashboard remains usable and omits
the weather line.

## Configuration (R3)

**AC-020** (FR-009, API-012)
Given a retained config `{"reportIntervalSeconds": 60}`, when the device
(re)connects, then it applies 60 s, publishes an `applied` response echoing
the active config, and resumes the default when the retained payload is
cleared.

*Validated on final build `2026080703`:* Sunroom Test applied a retained
60-second interval, echoed it in the `applied` response, and then applied the
restored retained defaults with a 600-second interval.

**AC-021** (FR-009)
Given `{"reportIntervalSeconds": 5}` (out of range), then the device rejects
the whole document, keeps its current config, and publishes `rejected` with
a reason.

*Validated on final build `2026080703`:* the device rejected the 5-second
value and reported the unchanged active 600-second interval.

## OTA (R4)

**AC-030** (FR-010, FR-011, FR-040)
Given a staged, signed image and an OTA command to the bench device, then
the device downloads, verifies size + SHA-256 + signature, reports
`downloading → rebooting`, boots the new version, and its next telemetry
shows the new `firmwareVersion`/`buildNumber`.

*Validated on 2026-08-08:* committed artifact `37d6ba5`, build `2026080703`,
reported `downloading → rebooting` and returned with fresh `OK` telemetry on
`0.1.8-arduinojson` / `2026080703`.

**AC-031** (FR-011)
Each of: wrong URL, truncated download, corrupted image (bad SHA), valid
SHA with invalid signature, oversized image — results in `rejected`/`failed`
status with the correct reason, and the device continues running the old
firmware. (Matches the existing Phase-4 bench validation set.)

*Final-candidate regression:* valid signed metadata with a deliberately invalid
firmware signature downloaded the exact artifact, reported
`firmware signature invalid`, did not reboot, and left build `2026080703`
running. Native TEST-012 covers length → SHA → signature ordering; the broader
wrong-URL/truncation/bad-SHA/oversized set remains preserved from Phase 4.

**AC-032** (FR-012, SEC-006)
Given a validly signed manifest whose `buildNumber` ≤ the highest booted
build (NVS high-water mark), then the device rejects it without
downloading, with reason indicating rollback protection.
*Validated upstream 2026-07-04:* the bench device on the anti-rollback
firmware rejected a signed lower-build command with
`firmware rollback rejected`; AC-030/AC-031 equivalents were bench-run
before the 21-device batch rollout.

*Revalidated on final build `2026080703`:* replaying its valid signed manifest
was rejected as `firmware rollback rejected` before download.

**AC-032a** (FR-016, TEST-043) *(added 2026-07-12)*
Given the exact `0.1.5-led-off` binary on the USB bench device, when it remains
online through a full configured report interval, then the next periodic
telemetry arrives without firmware-driven LED activity. A fleet rollout may
proceed only in acknowledged batches, and must pause when any device fails to
reach a terminal OTA state and return online on the target version.

**AC-045** (FR-046, DATA-010) *(added 2026-07-05)*
Given a desired firmware version configured and a device reporting an
older version, then exactly one deployment attempt is recorded per cooldown
window and nothing is published to the command topic. Publishing remains a
separate operator action through the admin-authenticated OTA CLI after the
bench gate.

**AC-033** (SEC-003)
Given a client authenticated with device-A credentials, when it publishes to
device-B's `command` topic, then the broker denies it. The complete TEST-023
matrix also proves device users are confined to their own subtree, the
collector is read-only on telemetry/status, and only admin can write
config/command.

**AC-034** (FR-042, SEC-001, SEC-002, API-034)
Given the USB bench device and an isolated TLS broker with a per-device user,
when a valid profile is provisioned, then the device restarts, reports that NVS
is selected, completes certificate-validated MQTT authentication, and publishes
fresh telemetry only inside its own ACL subtree. An invalid profile leaves the
previous profile unchanged. Clearing the profile restarts the device on its
compiled migration fallback while preserving the OTA anti-rollback high-water
mark.

*Validated on `0.1.9-nvs-tls` build `2026080707` on 2026-08-07/08:* Sunroom
Test published fresh status and telemetry through a pinned-CA TLS listener
using its unique identity and the production ACL. A mismatched identity was
rejected, cross-device publish was denied, and clearing the profile restored
fresh `OK` telemetry through the unchanged production fallback.

*Follow-up fix (2026-08-10):* schema version 2 profiles separate
`mqttConnectHost` from `mqttTlsHostname` so the bench device can connect to the
hub IP while preserving certificate/SNI verification against the broker DNS SAN.

## Operations

**AC-040** (FR-044, DATA-007, TEST-030)
Given the backup script has run, when the newest backup is restored to a
scratch path and queried, then integrity_check returns `ok` and the latest
reading matches production within the backup window.

**AC-040a** (FR-044, DATA-007, TEST-030)
Given the scheduled backup window has passed, when cron logs, the latest
local SQLite archive, and the latest restic snapshot are inspected, then the
local archive predates the restic snapshot, both are current for the day, and
a restored database copy passes `PRAGMA integrity_check`.

**AC-041** (NFR-007, DATA-005)
Given historical readings, deployment attempts, and system metrics, when
scheduled database maintenance runs, then all rows remain present, integrity
checks pass, capacity is reported, and the dashboard/history APIs still work.

**AC-042** (NFR-008)
Given a clean Raspberry Pi OS image and the install docs, when a new
operator follows them with no other sources, then the full stack is running
under systemd with TLS MQTT, ACLs, and an authenticated dashboard, and a
simulated device's telemetry appears on the dashboard.

**AC-043** (NFR-005)
Given `systemctl kill` of collector and dashboard at random points under
simulated load, when they restart, then no data is corrupted or duplicated
and the dashboard recovers without intervention.

**AC-044** (FR-014, NFR-006)
Given the WiFi AP goes down for 20 minutes and comes back, then every bench
device resumes reporting without manual power-cycling.

**AC-044a** (FR-014, NFR-006) *(added 2026-07-24)*
Given a bench device cannot restore WiFi or MQTT for 15 minutes, then it
reboots with `recoveryReason=network_timeout` in its next successful
telemetry. Given a continuously healthy device, it reboots once after its
deterministic 7–8 day interval with `recoveryReason=weekly_safety`. Device
intervals differ by device ID, and neither timer can interrupt synchronous
OTA application.

### Operational checks for AC-008, AC-040, AC-040a and AC-041

An offline status followed by a duplicate must stay offline. A legitimate
append during optimization must pass, while removal from the original ID
range must fail. A gzip containing arbitrary data cannot pass the local
restore check. One inactive required service or an unscheduled maintenance
timer must generate a warning. With relay enabled in simulation, only a
complete uninterrupted target outage with gateway up reaches the threshold.
A maintenance window, bad state or ongoing cooldown must prevent cycling.
