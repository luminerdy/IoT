from __future__ import annotations

import argparse
import base64
import binascii
import hmac
import ipaddress
import json
import mimetypes
import os
import threading
from contextlib import closing
from datetime import UTC, datetime
from html import escape
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlparse

from iot_home.db import (
    DEFAULT_DB_PATH,
    connect,
    init_db,
    latest_monitoring_events,
    latest_readings,
    latest_system_metric,
    reading_history,
    system_metric_history,
)
from iot_home.floorplan import DEFAULT_FLOORPLAN_PATH, load_floorplan
from iot_home.locations import (
    DEFAULT_LOCATIONS_PATH,
    load_locations,
    mapped_location,
    save_locations,
)
from iot_home.retired_devices import DEFAULT_RETIRED_DEVICES_PATH, load_retired_devices
from iot_home.weather import WEATHER_METRIC, format_utc, parse_utc


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Serve the local IoT dashboard.")
    parser.add_argument("--host", default="localhost", help="HTTP bind host.")
    parser.add_argument("--port", type=int, default=8000, help="HTTP bind port.")
    parser.add_argument("--db", type=Path, default=DEFAULT_DB_PATH, help="SQLite database path.")
    parser.add_argument(
        "--locations",
        type=Path,
        default=DEFAULT_LOCATIONS_PATH,
        help="JSON file mapping device IDs to display locations.",
    )
    parser.add_argument(
        "--retired-devices",
        type=Path,
        default=DEFAULT_RETIRED_DEVICES_PATH,
        help="JSON file listing device IDs hidden from read APIs.",
    )
    parser.add_argument(
        "--stale-seconds",
        type=int,
        default=1200,
        help="Mark online devices stale when last_seen is older than this many seconds.",
    )
    parser.add_argument(
        "--firmware-dir",
        type=Path,
        default=Path("data/firmware"),
        help="Directory served under /firmware/ for local OTA downloads.",
    )
    parser.add_argument(
        "--firmware-download-key",
        default=os.getenv("FIRMWARE_DOWNLOAD_KEY"),
        help="Capability key required by firmware download URLs (defaults to FIRMWARE_DOWNLOAD_KEY).",
    )
    parser.add_argument(
        "--username",
        default=os.getenv("DASHBOARD_USERNAME"),
        help="Dashboard write username (defaults to DASHBOARD_USERNAME).",
    )
    parser.add_argument(
        "--password",
        default=os.getenv("DASHBOARD_PASSWORD"),
        help="Dashboard write password (defaults to DASHBOARD_PASSWORD).",
    )
    parser.add_argument(
        "--allow-unauthenticated-read",
        action="store_true",
        help="Allow dashboard pages and read-only APIs without Basic authentication.",
    )
    parser.add_argument(
        "--floorplan",
        type=Path,
        default=DEFAULT_FLOORPLAN_PATH,
        help="JSON file with optional house image URL and dashboard sensor placements.",
    )
    parser.add_argument(
        "--asset-dir",
        type=Path,
        default=Path("data/dashboard-assets"),
        help="Directory served under /dashboard-assets/ for dashboard images.",
    )
    return parser.parse_args()


def weather_unavailable(reason: str) -> dict:
    return {
        "temperatureF": None,
        "sampledAt": None,
        "ageSeconds": None,
        "location": None,
        "source": "Open-Meteo",
        "status": "unavailable",
        "detail": reason,
    }


def weather_row_to_dict(row) -> dict:
    sampled_at = parse_utc(row["created_at"])
    age_seconds = int((datetime.now(UTC) - sampled_at).total_seconds()) if sampled_at else None
    return {
        "temperatureF": row["value"],
        "sampledAt": format_utc(sampled_at),
        "ageSeconds": age_seconds,
        "location": "Local Weather",
        "source": "Open-Meteo",
        "status": "ok",
        "detail": "Weather data by Open-Meteo.com",
    }


def weather_history_row_to_dict(row) -> dict:
    sampled_at = parse_utc(row["created_at"])
    return {
        "temperatureF": row["value"],
        "sampledAt": format_utc(sampled_at),
        "source": "Open-Meteo",
    }


def row_to_dict(row, stale_seconds: int, locations: dict[str, str]) -> dict:
    last_seen = parse_utc(row["last_seen"])
    updated_at = parse_utc(row["updated_at"])
    telemetry_observed_at = parse_utc(row["created_at"])
    observed_at = telemetry_observed_at or updated_at or last_seen
    device_observed_at = updated_at or last_seen
    age_seconds = None
    if observed_at:
        age_seconds = int((datetime.now(UTC) - observed_at).total_seconds())
    device_age_seconds = None
    if device_observed_at:
        device_age_seconds = int((datetime.now(UTC) - device_observed_at).total_seconds())
    is_stale = bool(row["online"]) and age_seconds is not None and age_seconds > stale_seconds

    device_id = row["device_id"]
    recent_seq_resets = row["recent_seq_resets"] or 0
    stability = device_stability(
        online=bool(row["online"]),
        stale=is_stale,
        seq=row["seq"],
        recent_seq_resets=recent_seq_resets,
    )
    sensor_health = sensor_health_status(
        online=bool(row["online"]),
        stale=is_stale,
        read_errors=row["num_read_errors"],
        filtered_readings=row["num_filtered_readings"],
        read_error_delta=row["read_error_delta"],
        filtered_reading_delta=row["filtered_reading_delta"],
    )

    return {
        "deviceId": device_id,
        "location": mapped_location(device_id, row["location"], locations),
        "firmwareVersion": row["firmware_version"],
        "lastSeen": format_utc(last_seen),
        "online": bool(row["online"]),
        "stale": is_stale,
        "ageSeconds": age_seconds,
        "rssi": row["last_rssi"],
        "status": row["last_status"],
        "temperature": row["temperature"],
        "humidity": row["humidity"],
        "sensorType": row["sensor_type"],
        "seq": row["seq"],
        "stability": stability,
        "recentSeqResets": recent_seq_resets,
        "sensorHealth": sensor_health,
        "numReadErrors": row["num_read_errors"],
        "numFilteredReadings": row["num_filtered_readings"],
        "readErrorDelta": row["read_error_delta"],
        "filteredReadingDelta": row["filtered_reading_delta"],
        "updatedAt": format_utc(updated_at),
        "observedAt": format_utc(observed_at),
        "telemetryObservedAt": format_utc(telemetry_observed_at),
        "telemetryAgeSeconds": age_seconds if row["created_at"] else None,
        "deviceObservedAt": format_utc(device_observed_at),
        "deviceAgeSeconds": device_age_seconds,
    }


def device_stability(
    *, online: bool, stale: bool, seq: int | None, recent_seq_resets: int
) -> dict[str, str]:
    if not online:
        return {"state": "offline", "label": "Offline", "detail": "Not reporting"}
    if stale:
        return {"state": "stale", "label": "Stale", "detail": "Last reading is old"}
    if seq is None:
        return {"state": "unknown", "label": "Unknown", "detail": "No sequence data"}
    if recent_seq_resets >= 2:
        return {
            "state": "unstable",
            "label": "Unstable",
            "detail": f"{recent_seq_resets} restarts/24h",
        }
    if seq <= 1:
        return {"state": "watch", "label": "Restarted", "detail": "Latest seq is 1"}
    if recent_seq_resets == 1:
        return {"state": "watch", "label": "Watch", "detail": "1 restart/24h"}
    return {"state": "stable", "label": "Stable", "detail": "No resets/24h"}


def sensor_health_status(
    *,
    online: bool,
    stale: bool,
    read_errors: int | None,
    filtered_readings: int | None,
    read_error_delta: int | None,
    filtered_reading_delta: int | None,
) -> dict[str, str]:
    if not online:
        return {"state": "offline", "label": "Offline", "detail": "Not reporting"}
    if stale:
        return {"state": "stale", "label": "Stale", "detail": "Last reading is old"}
    if read_errors is None and filtered_readings is None:
        return {"state": "unknown", "label": "Unknown", "detail": "No DHT counters"}

    new_read_errors = read_error_delta or 0
    new_filtered = filtered_reading_delta or 0
    if new_read_errors >= 10 or new_filtered >= 3:
        return {
            "state": "fault",
            "label": "Fault",
            "detail": f"+{new_read_errors} read, +{new_filtered} filtered",
        }
    if new_read_errors > 0 or new_filtered > 0:
        return {
            "state": "watch",
            "label": "Watch",
            "detail": f"+{new_read_errors} read, +{new_filtered} filtered",
        }
    return {"state": "ok", "label": "OK", "detail": "No new DHT errors"}


def history_row_to_dict(row, locations: dict[str, str]) -> dict:
    device_id = row["device_id"]
    return {
        "deviceId": device_id,
        "location": mapped_location(device_id, row["location"], locations),
        "temperature": row["temperature"],
        "humidity": row["humidity"],
        "rssi": row["rssi"],
        "status": row["status"],
        "seq": row["seq"],
        "datetime": row["datetime"],
        "createdAt": format_utc(parse_utc(row["created_at"])),
    }


def location_admin_row(row, stale_seconds: int, locations: dict[str, str]) -> dict:
    current = row_to_dict(row, stale_seconds, locations)
    device_id = current["deviceId"]
    return {
        **current,
        "reportedLocation": row["location"],
        "configuredLocation": locations.get(device_id),
    }


def visible_rows(rows: list, retired_devices: set[str]) -> list:
    return [row for row in rows if row["device_id"] not in retired_devices]


def location_payload(
    rows: list,
    stale_seconds: int,
    locations: dict[str, str],
    retired_devices: set[str] | None = None,
) -> dict:
    retired_devices = retired_devices or set()
    rows = visible_rows(rows, retired_devices)
    locations = {
        device_id: location
        for device_id, location in locations.items()
        if device_id not in retired_devices
    }
    mapped_devices = {
        row["deviceId"]
        for row in (location_admin_row(raw_row, stale_seconds, locations) for raw_row in rows)
    }
    devices = [location_admin_row(row, stale_seconds, locations) for row in rows]
    for device_id, location in sorted(locations.items(), key=lambda item: item[1].lower()):
        if device_id not in mapped_devices:
            devices.append(
                {
                    "deviceId": device_id,
                    "location": location,
                    "reportedLocation": None,
                    "configuredLocation": location,
                    "firmwareVersion": None,
                    "lastSeen": None,
                    "online": False,
                    "stale": False,
                    "ageSeconds": None,
                    "rssi": None,
                    "status": "mapped only",
                    "temperature": None,
                    "humidity": None,
                    "sensorType": None,
                    "seq": None,
                    "stability": device_stability(
                        online=False, stale=False, seq=None, recent_seq_resets=0
                    ),
                    "recentSeqResets": 0,
                    "sensorHealth": sensor_health_status(
                        online=False,
                        stale=False,
                        read_errors=None,
                        filtered_readings=None,
                        read_error_delta=None,
                        filtered_reading_delta=None,
                    ),
                    "numReadErrors": None,
                    "numFilteredReadings": None,
                    "readErrorDelta": None,
                    "filteredReadingDelta": None,
                    "updatedAt": None,
                    "observedAt": None,
                    "telemetryObservedAt": None,
                    "telemetryAgeSeconds": None,
                    "deviceObservedAt": None,
                    "deviceAgeSeconds": None,
                }
            )
    return {"locations": locations, "devices": devices}


def monitoring_event_to_dict(row) -> dict:
    details = None
    if row["details_json"]:
        try:
            details = json.loads(row["details_json"])
        except json.JSONDecodeError:
            details = None
    return {
        "id": row["id"],
        "source": row["source"],
        "eventType": row["event_type"],
        "severity": row["severity"],
        "status": row["status"],
        "message": row["message"],
        "details": details,
        "createdAt": format_utc(parse_utc(row["created_at"])),
    }


def valid_client_address(value: str) -> bool:
    client_ip = ipaddress.ip_address(value)
    return client_ip.is_private or client_ip.is_loopback or client_ip.is_link_local


def firmware_request_authorized(provided_key: str | None, configured_key: str | None) -> bool:
    if not provided_key or not configured_key:
        return False
    return hmac.compare_digest(provided_key, configured_key)


def basic_request_authorized(
    authorization: str | None,
    configured_username: str | None,
    configured_password: str | None,
) -> bool:
    if not authorization or not configured_username or not configured_password:
        return False
    scheme, separator, encoded = authorization.partition(" ")
    if not separator or scheme.lower() != "basic":
        return False
    try:
        decoded = base64.b64decode(encoded, validate=True).decode("utf-8")
    except (binascii.Error, UnicodeDecodeError):
        return False
    username, separator, password = decoded.partition(":")
    if not separator:
        return False
    username_matches = hmac.compare_digest(username, configured_username)
    password_matches = hmac.compare_digest(password, configured_password)
    return username_matches and password_matches


def query_int(query: dict[str, list[str]], name: str, default: int) -> int:
    try:
        return int(query.get(name, [str(default)])[0])
    except (TypeError, ValueError):
        return default


def page() -> bytes:
    return b"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>IoT Home Monitor</title>
  <style>
    :root {
      color-scheme: light;
      font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
      background: #f4f6f8;
      color: #17202a;
      --panel: #ffffff;
      --ink-soft: #53616f;
      --line: #dbe2ea;
      --green: #16803f;
      --amber: #b7791f;
      --red: #b42318;
      --blue: #1f6feb;
      --teal: #0f766e;
    }
    * { box-sizing: border-box; }
    html {
      min-height: 100%;
      overflow-x: hidden;
      overflow-y: auto;
    }
    body {
      margin: 0;
      min-width: 320px;
      min-height: 100%;
      overflow-x: hidden;
      overflow-y: auto;
    }
    main {
      width: min(1180px, calc(100% - 32px));
      min-height: 100vh;
      margin: 0 auto;
      padding: 14px 0;
      display: flex;
      flex-direction: column;
      gap: 10px;
      overflow: visible;
    }
    header {
      display: flex;
      justify-content: space-between;
      align-items: flex-end;
      gap: 16px;
      margin-bottom: 0;
    }
    h1 {
      margin: 0;
      font-size: 30px;
      line-height: 1.1;
      font-weight: 750;
      letter-spacing: 0;
    }
    .muted {
      color: var(--ink-soft);
      font-size: 14px;
    }
    .toolbar {
      display: flex;
      align-items: center;
      gap: 12px;
      flex-wrap: wrap;
      justify-content: flex-end;
    }
    .view-tabs {
      display: inline-flex;
      align-items: center;
      gap: 2px;
      min-height: 34px;
      padding: 2px;
      border: 1px solid var(--line);
      border-radius: 8px;
      background: #e9eef4;
    }
    .view-tab {
      min-height: 28px;
      padding: 4px 9px;
      border: 0;
      border-radius: 6px;
      background: transparent;
      color: #24313d;
      font: inherit;
      font-size: 13px;
      cursor: pointer;
      white-space: nowrap;
    }
    .view-tab.active {
      background: #fff;
      color: #174ea6;
      box-shadow: 0 1px 2px rgb(15 23 42 / 0.08);
    }
    .pill {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      min-height: 34px;
      padding: 6px 10px;
      border: 1px solid var(--line);
      border-radius: 999px;
      background: var(--panel);
      color: #24313d;
      font-size: 13px;
      white-space: nowrap;
    }
    .view-status {
      gap: 8px;
    }
    .view-dot {
      width: 8px;
      height: 8px;
      border-radius: 50%;
      background: #9aa7b5;
      flex: 0 0 auto;
    }
    .view-dot.active {
      background: var(--blue);
    }
    .toolbar-button {
      min-height: 34px;
      padding: 6px 10px;
      border: 1px solid var(--line);
      border-radius: 999px;
      background: var(--panel);
      color: #24313d;
      font: inherit;
      font-size: 13px;
      cursor: pointer;
      white-space: nowrap;
    }
    .toolbar-button[aria-pressed="true"] {
      border-color: #9db7d8;
      background: #eaf2ff;
      color: #174ea6;
    }
    .toolbar-button.primary {
      border-color: #9db7d8;
      background: #174ea6;
      color: #fff;
    }
    .grid {
      display: grid;
      gap: 14px;
    }
    .summary {
      grid-template-columns: repeat(4, minmax(0, 1fr));
      margin-bottom: 0;
      flex: 0 0 auto;
    }
    .stat, .device, .panel {
      background: var(--panel);
      border: 1px solid var(--line);
      border-radius: 8px;
      box-shadow: 0 1px 2px rgb(15 23 42 / 0.04);
    }
    .stat {
      padding: 10px 12px;
      min-height: 72px;
    }
    .label {
      color: var(--ink-soft);
      font-size: 12px;
      font-weight: 700;
      text-transform: uppercase;
    }
    .value {
      margin-top: 5px;
      font-size: 24px;
      line-height: 1;
      font-weight: 760;
    }
    .subvalue {
      margin-top: 5px;
      color: var(--ink-soft);
      font-size: 13px;
    }
    .devices {
      grid-template-columns: repeat(auto-fit, minmax(170px, 1fr));
      margin-bottom: 0;
      align-content: start;
      overflow: visible;
    }
    .device {
      padding: 8px;
      min-height: 76px;
    }
    .device-head {
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      gap: 10px;
      margin-bottom: 8px;
    }
    .device h2 {
      margin: 0;
      font-size: 14px;
      line-height: 1.2;
      letter-spacing: 0;
    }
    .metrics {
      display: grid;
      grid-template-columns: repeat(4, minmax(0, 1fr));
      gap: 6px;
    }
    .metric {
      min-height: 38px;
      padding: 5px 6px;
      border: 1px solid #e5ebf2;
      border-radius: 6px;
      background: #f8fafc;
    }
    .metric strong {
      display: block;
      margin-top: 3px;
      font-size: 14px;
      line-height: 1.1;
      overflow-wrap: anywhere;
    }
    .metric.firmware-metric strong {
      font-size: 13px;
    }
    .metric-note {
      display: block;
      margin-top: 5px;
      color: var(--amber);
      font-size: 12px;
      font-weight: 700;
      line-height: 1.1;
    }
    .panel {
      overflow: hidden;
      margin-top: 0;
    }
    .system-health {
      margin-bottom: 0;
      flex: 0 0 auto;
    }
    .health-list {
      display: grid;
      gap: 0;
    }
    .health-row {
      display: grid;
      grid-template-columns: 170px minmax(0, 1fr) 160px;
      gap: 12px;
      align-items: center;
      padding: 7px 12px;
      border-top: 1px solid #e7ebf0;
      font-size: 13px;
    }
    .health-row:first-child {
      border-top: 0;
    }
    .health-message {
      min-width: 0;
      color: #24313d;
      overflow-wrap: anywhere;
    }
    .health-time {
      color: var(--ink-soft);
      text-align: right;
      white-space: nowrap;
    }
    .dashboard-view {
      display: none;
      min-height: 580px;
      flex: 0 0 auto;
      overflow: visible;
    }
    .panel.dashboard-view.active {
      display: flex;
      flex-direction: column;
    }
    .dashboard-view.grid.active {
      display: grid;
    }
    .panel-head {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      flex-wrap: wrap;
      padding: 10px 12px;
      border-bottom: 1px solid var(--line);
    }
    .panel-head h2 {
      margin: 0;
      font-size: 16px;
      letter-spacing: 0;
    }
    .chart-wrap {
      min-height: 220px;
      flex: 1 1 auto;
      padding: 10px 12px;
      overflow: visible;
    }
    .chart-controls {
      display: flex;
      align-items: center;
      gap: 12px;
      flex-wrap: wrap;
      justify-content: flex-end;
    }
    .select-wrap {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      color: var(--ink-soft);
      font-size: 13px;
      font-weight: 650;
    }
    .select-wrap select {
      min-height: 34px;
      padding: 5px 28px 5px 10px;
      border: 1px solid var(--line);
      border-radius: 6px;
      background: #fff;
      color: #17202a;
      font: inherit;
    }
    .device-toggles {
      display: grid;
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: 12px;
      padding-top: 12px;
    }
    .device-group {
      min-width: 0;
      padding: 10px;
      border: 1px solid var(--line);
      border-radius: 8px;
      background: #f8fafc;
    }
    .device-group-head {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      margin-bottom: 8px;
    }
    .device-group-title {
      margin: 0;
      color: #24313d;
      font-size: 13px;
      font-weight: 780;
      letter-spacing: 0;
    }
    .group-toggle {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      color: var(--ink-soft);
      font-size: 12px;
      font-weight: 650;
      cursor: pointer;
      user-select: none;
      white-space: nowrap;
    }
    .group-toggle input {
      width: 14px;
      height: 14px;
      margin: 0;
      accent-color: var(--blue);
    }
    .device-group-items {
      display: flex;
      gap: 8px;
      flex-wrap: wrap;
    }
    .device-toggle {
      display: inline-flex;
      align-items: center;
      gap: 7px;
      min-height: 32px;
      padding: 5px 9px;
      border: 1px solid var(--line);
      border-radius: 999px;
      background: #fff;
      color: #24313d;
      font-size: 13px;
      cursor: pointer;
      user-select: none;
    }
    .device-toggle input {
      width: 14px;
      height: 14px;
      margin: 0;
      accent-color: var(--blue);
    }
    .device-toggle .swatch {
      width: 16px;
      height: 3px;
      flex: 0 0 auto;
    }
    .house-wrap {
      min-height: 520px;
      flex: 1 1 auto;
      display: flex;
      flex-direction: column;
      padding: 10px 12px;
      overflow: visible;
    }
    .floorplan {
      position: relative;
      min-height: 0;
      flex: 1 1 auto;
      aspect-ratio: 16 / 9;
      overflow: hidden;
      border: 1px solid #cfd8e3;
      border-radius: 8px;
      background:
        linear-gradient(90deg, rgb(207 216 227 / 0.45) 1px, transparent 1px),
        linear-gradient(0deg, rgb(207 216 227 / 0.45) 1px, transparent 1px),
        #eef3f7;
      background-size: 40px 40px;
    }
    .floorplan.has-image {
      background-color: #edf2f7;
      background-position: center;
      background-repeat: no-repeat;
      background-size: contain;
    }
    .floorplan::before {
      content: "";
      position: absolute;
      left: 22%;
      top: 11%;
      width: 56%;
      height: 72%;
      border: 3px solid #334155;
      border-radius: 6px;
      background: #fdfefe;
      box-shadow: 0 10px 24px rgb(15 23 42 / 0.08);
    }
    .floorplan.has-image::before {
      display: none;
    }
    .room-zone {
      --box-width: 124px;
      --box-half: 62px;
      position: absolute;
      left: clamp(var(--box-half), var(--x), calc(100% - var(--box-half)));
      top: var(--y);
      width: var(--box-width);
      height: 36px;
      transform: translateX(-50%);
      display: flex;
      flex-direction: column;
      justify-content: center;
      gap: 0;
      padding: 5px 7px;
      border-radius: 7px;
      background: rgb(255 255 255 / 0.92);
      color: #17202a;
      overflow: hidden;
    }
    .room-zone.outdoor {
      background: rgb(246 251 248 / 0.92);
    }
    .room-zone.utility {
      background: rgb(249 250 251 / 0.94);
    }
    .room-zone.stale,
    .room-zone.offline {
      opacity: 0.74;
    }
    .room-zone .room-head {
      display: flex;
      align-items: baseline;
      justify-content: space-between;
      gap: 5px;
      min-height: 0;
    }
    .room-zone .room-name {
      font-size: 12px;
      font-weight: 780;
      line-height: 1.1;
      min-width: 0;
      overflow: hidden;
      text-overflow: ellipsis;
      white-space: nowrap;
    }
    .room-zone .room-reading {
      color: var(--green);
      font-size: 14px;
      line-height: 1;
      font-weight: 780;
      white-space: nowrap;
      flex: 0 0 auto;
    }
    .room-zone.stale .room-reading {
      color: var(--amber);
    }
    .room-zone.offline .room-reading {
      color: var(--red);
    }
    .room-zone.humidity-suspect {
      outline: 2px solid rgb(183 121 31 / 0.45);
      outline-offset: -2px;
    }
    .room-zone .room-meta {
      color: var(--ink-soft);
      font-size: 10px;
      line-height: 1.05;
      overflow: hidden;
      text-overflow: ellipsis;
      white-space: nowrap;
    }
    .floorplan-key {
      display: flex;
      align-items: center;
      gap: 12px;
      flex-wrap: wrap;
      padding-top: 8px;
      color: var(--ink-soft);
      font-size: 13px;
    }
    .zone-key {
      display: inline-flex;
      align-items: center;
      gap: 6px;
    }
    .zone-sample {
      width: 18px;
      height: 12px;
      border: 2px solid #9db1c7;
      border-radius: 4px;
      background: #fff;
    }
    .zone-sample.outdoor {
      border-style: dashed;
      background: #f6fbf8;
    }
    #trend {
      width: 100%;
      height: 210px;
      display: block;
    }
    .axis {
      stroke: #d8e0e8;
      stroke-width: 1;
    }
    .temp-line {
      fill: none;
      stroke-width: 2.5;
      stroke-linecap: round;
      stroke-linejoin: round;
    }
    .weather-line {
      stroke-dasharray: 8 5;
    }
    .legend {
      display: flex;
      align-items: center;
      gap: 12px;
      flex-wrap: wrap;
      color: var(--ink-soft);
      font-size: 13px;
    }
    .key {
      display: inline-flex;
      align-items: center;
      gap: 6px;
    }
    .swatch {
      width: 18px;
      height: 3px;
      border-radius: 999px;
      background: currentColor;
    }
    .axis-label {
      fill: #53616f;
      font-size: 12px;
    }
    table {
      width: 100%;
      border-collapse: collapse;
    }
    th, td {
      padding: 6px 10px;
      border-bottom: 1px solid #e7ebf0;
      text-align: left;
      white-space: nowrap;
      font-size: 13px;
      line-height: 1.2;
    }
    th {
      background: #f0f4f8;
      font-size: 11px;
      text-transform: uppercase;
      color: #4b5b6b;
    }
    th:nth-child(11),
    td:nth-child(11) {
      display: none;
    }
    tr:last-child td {
      border-bottom: 0;
    }
    .status {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      font-weight: 700;
    }
    .dot {
      width: 10px;
      height: 10px;
      border-radius: 50%;
      background: #95a5a6;
      flex: 0 0 auto;
    }
    .online .dot { background: var(--green); }
    .offline .dot { background: var(--red); }
    .stale .dot { background: var(--amber); }
    .health-badge {
      display: inline-flex;
      flex-direction: column;
      gap: 2px;
      min-width: 82px;
    }
    .health-label {
      display: inline-flex;
      align-items: center;
      width: fit-content;
      min-height: 20px;
      padding: 2px 7px;
      border-radius: 999px;
      border: 1px solid #ccd6e0;
      background: #f8fafc;
      color: var(--ink);
      font-size: 11px;
      font-weight: 780;
      line-height: 1;
    }
    .health-detail {
      color: var(--ink-soft);
      font-size: 10px;
      line-height: 1;
    }
    .health-badge.stable .health-label,
    .health-badge.ok .health-label {
      border-color: rgb(39 174 96 / 0.35);
      background: #ecfdf3;
      color: #1f7a45;
    }
    .health-badge.watch .health-label,
    .health-badge.stale .health-label,
    .health-badge.unknown .health-label {
      border-color: rgb(183 121 31 / 0.38);
      background: #fff7ed;
      color: var(--amber);
    }
    .health-badge.unstable .health-label,
    .health-badge.fault .health-label,
    .health-badge.offline .health-label {
      border-color: rgb(192 57 43 / 0.32);
      background: #fef2f2;
      color: var(--red);
    }
    .humidity-value {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      flex-wrap: wrap;
    }
    .humidity-flag {
      display: inline-flex;
      align-items: center;
      min-height: 20px;
      padding: 2px 6px;
      border: 1px solid rgb(183 121 31 / 0.45);
      border-radius: 999px;
      background: #fff7ed;
      color: var(--amber);
      font-size: 11px;
      font-weight: 760;
      line-height: 1;
      white-space: nowrap;
    }
    .empty {
      padding: 28px 14px;
      color: var(--ink-soft);
      text-align: center;
    }
    .table-wrap {
      min-height: 0;
      flex: 1 1 auto;
      overflow-x: auto;
    }
    .table-wrap table {
      table-layout: fixed;
    }
    .table-wrap th:nth-child(1) { width: 14%; }
    .table-wrap th:nth-child(2) { width: 9%; }
    .table-wrap th:nth-child(3) { width: 11%; }
    .table-wrap th:nth-child(4) { width: 11%; }
    .table-wrap th:nth-child(5) { width: 9%; }
    .table-wrap th:nth-child(6) { width: 7%; }
    .table-wrap th:nth-child(7) { width: 13%; }
    .table-wrap th:nth-child(8) { width: 12%; }
    .table-wrap th:nth-child(9) { width: 14%; }
    .admin-view {
      display: none;
      position: fixed;
      inset: 16px;
      z-index: 20;
      margin-top: 0;
      overflow: hidden;
      box-shadow: 0 18px 48px rgb(15 23 42 / 0.22);
    }
    .admin-view.active {
      display: flex;
      flex-direction: column;
    }
    .admin-view .table-wrap {
      overflow: auto;
    }
    .mapping-actions {
      display: flex;
      align-items: center;
      justify-content: flex-end;
      gap: 8px;
      flex-wrap: wrap;
    }
    .mapping-status {
      min-height: 20px;
      color: var(--ink-soft);
      font-size: 13px;
    }
    .mapping-status.error {
      color: var(--red);
    }
    .mapping-status.ok {
      color: var(--green);
    }
    .mapping-credential {
      width: 150px;
      min-height: 34px;
      padding: 5px 8px;
      border: 1px solid var(--line);
      border-radius: 6px;
      background: #fff;
      color: #17202a;
      font: inherit;
      font-size: 13px;
    }
    .mapping-table input {
      width: 100%;
      min-height: 34px;
      padding: 5px 8px;
      border: 1px solid var(--line);
      border-radius: 6px;
      background: #fff;
      color: #17202a;
      font: inherit;
      font-size: 13px;
    }
    .mapping-table input:focus {
      outline: 2px solid rgb(31 111 235 / 0.22);
      outline-offset: 1px;
    }
    .mapping-table .device-id {
      font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
      font-size: 12px;
      white-space: normal;
      overflow-wrap: anywhere;
    }
    .mapping-table th:nth-child(1) { width: 23%; }
    .mapping-table th:nth-child(2) { width: 24%; }
    .mapping-table th:nth-child(3) { width: 15%; }
    .mapping-table th:nth-child(4) { width: 14%; }
    .mapping-table th:nth-child(5) { width: 14%; }
    .mapping-table th:nth-child(6) { width: 10%; }
    .row-actions {
      display: flex;
      gap: 6px;
      justify-content: flex-end;
      flex-wrap: wrap;
    }
    .error {
      border-color: #f0b4ad;
      background: #fff7f5;
      color: #8f1d13;
    }
    @media (max-width: 960px), (pointer: coarse) {
      html {
        height: auto;
        overflow-x: hidden;
        overflow-y: auto;
      }
      body {
        height: auto;
        overflow-x: hidden;
        overflow-y: auto;
      }
      main {
        height: auto;
        min-height: 100vh;
        overflow: visible;
      }
      header {
        align-items: flex-start;
        flex-direction: column;
      }
      .toolbar {
        justify-content: flex-start;
      }
      .summary {
        grid-template-columns: repeat(2, minmax(0, 1fr));
      }
      .device-toggles {
        grid-template-columns: 1fr;
      }
      .dashboard-view {
        flex: none;
        overflow: visible;
      }
      .panel.dashboard-view.active {
        display: block;
      }
      .dashboard-view.grid.active {
        display: grid;
      }
      .devices {
        overflow: visible;
      }
      .chart-wrap,
      .house-wrap {
        overflow: visible;
      }
      .table-wrap {
        overflow-x: auto;
      }
      .floorplan {
        min-height: 720px;
        aspect-ratio: 9 / 13;
      }
      .floorplan::before {
        left: 8%;
        top: 12%;
        width: 84%;
        height: 70%;
      }
    }
    @media (max-width: 560px) {
      main {
        width: min(100% - 20px, 1180px);
        padding-top: 14px;
      }
      h1 {
        font-size: 25px;
      }
      .summary, .metrics {
        grid-template-columns: 1fr;
      }
      .health-row {
        grid-template-columns: 1fr;
        gap: 5px;
      }
      .health-time {
        text-align: left;
      }
      .house-wrap {
        padding: 10px;
      }
      .floorplan {
        min-height: 760px;
      }
      .room-zone {
        --box-width: 112px;
        --box-half: 56px;
        height: 34px;
        padding: 4px 6px;
      }
      .room-zone .room-reading {
        font-size: 13px;
      }
    }
  </style>
</head>
<body>
  <main>
    <header>
      <div>
        <h1>IoT Home Monitor</h1>
        <div class="muted">Live local readings from MQTT and SQLite</div>
      </div>
      <div class="toolbar">
        <span class="pill" id="connection"><span class="dot"></span> Connecting</span>
        <span class="pill" id="last-refresh">Waiting for data</span>
        <span class="pill" id="pi-temperature">Pi --</span>
        <span class="pill view-status" id="view-status"></span>
        <div class="view-tabs" id="view-tabs" role="tablist" aria-label="Dashboard views"></div>
        <button class="toolbar-button primary" id="admin-toggle" type="button" aria-pressed="false">Manage Devices</button>
      </div>
    </header>
    <section class="grid summary" aria-label="Dashboard summary">
      <div class="stat">
        <div class="label">Devices</div>
        <div class="value" id="device-count">0</div>
        <div class="subvalue" id="online-count">0 online</div>
      </div>
      <div class="stat">
        <div class="label">Average Temp</div>
        <div class="value" id="avg-temp">--</div>
        <div class="subvalue">Latest device readings</div>
      </div>
      <div class="stat">
        <div class="label">Average Humidity</div>
        <div class="value" id="avg-humidity">--</div>
        <div class="subvalue">Latest device readings</div>
      </div>
      <div class="stat">
        <div class="label">Signal</div>
        <div class="value" id="avg-rssi">--</div>
        <div class="subvalue">Average RSSI</div>
      </div>
    </section>

    <section class="panel system-health" aria-label="System health">
      <div class="panel-head">
        <h2>System Health</h2>
        <span class="muted" id="monitoring-count">No monitoring events</span>
      </div>
      <div class="health-list">
        <div class="health-row">
          <span class="status" id="post-reboot-status"><span class="dot"></span> Post Reboot</span>
          <span class="health-message" id="post-reboot-message">No check recorded</span>
          <span class="health-time" id="post-reboot-time">--</span>
        </div>
        <div class="health-row">
          <span class="status" id="watchdog-status"><span class="dot"></span> Watchdog</span>
          <span class="health-message" id="watchdog-message">No relay event recorded</span>
          <span class="health-time" id="watchdog-time">--</span>
        </div>
      </div>
    </section>

    <section class="panel dashboard-view active" data-dashboard-view="house" aria-label="House diagram">
      <div class="panel-head">
        <h2>House Diagram</h2>
        <span class="muted">Live readings by approximate location</span>
      </div>
      <div class="house-wrap">
        <div class="floorplan" id="floorplan"></div>
        <div class="floorplan-key" aria-label="Diagram key">
          <span class="zone-key"><span class="zone-sample"></span>Interior</span>
          <span class="zone-key"><span class="zone-sample outdoor"></span>Exterior or detached</span>
        </div>
      </div>
    </section>

    <section class="grid devices dashboard-view" id="devices" data-dashboard-view="devices" aria-label="Devices"></section>

    <section class="panel dashboard-view" data-dashboard-view="temperature" aria-label="Temperature graph">
      <div class="panel-head">
        <h2>Temperature Graph</h2>
        <div class="chart-controls">
          <span class="muted" id="history-count">No history loaded</span>
          <label class="select-wrap" for="history-hours">
            Duration
            <select id="history-hours">
              <option value="6">6 hours</option>
              <option value="12">12 hours</option>
              <option value="24" selected>24 hours</option>
              <option value="48">48 hours</option>
              <option value="168">7 days</option>
            </select>
          </label>
        </div>
      </div>
      <div class="chart-wrap">
        <svg id="trend" viewBox="0 0 900 230" role="img" aria-label="Temperature graph by device"></svg>
        <div class="device-toggles" id="device-toggles" aria-label="Temperature graph devices"></div>
      </div>
    </section>

    <section class="panel dashboard-view" data-dashboard-view="readings" aria-label="Latest readings">
      <div class="panel-head">
        <h2>Latest Readings</h2>
        <span class="muted">Current device state</span>
      </div>
      <div class="table-wrap">
        <table>
          <thead>
            <tr>
              <th>Location</th>
              <th>Status</th>
              <th>Temperature</th>
              <th>Humidity</th>
              <th>RSSI</th>
              <th>Seq</th>
              <th>Stability</th>
              <th>Sensor</th>
              <th>Last Seen</th>
              <th>Firmware</th>
              <th>Device</th>
            </tr>
          </thead>
          <tbody id="readings">
            <tr><td colspan="11" class="empty">No readings yet.</td></tr>
          </tbody>
        </table>
      </div>
    </section>

    <section class="panel admin-view" id="admin-view" aria-label="Device mapping admin">
      <div class="panel-head">
        <h2>Device Mappings</h2>
        <div class="mapping-actions">
          <span class="mapping-status" id="mapping-status">Loaded from local locations file</span>
          <input class="mapping-credential" id="mapping-username" type="text" autocomplete="username" placeholder="Admin username" aria-label="Admin username">
          <input class="mapping-credential" id="mapping-password" type="password" autocomplete="current-password" placeholder="Admin password" aria-label="Admin password">
          <button class="toolbar-button" id="mapping-refresh" type="button">Refresh</button>
        </div>
      </div>
      <div class="table-wrap">
        <table class="mapping-table">
          <thead>
            <tr>
              <th>Device</th>
              <th>Display Location</th>
              <th>Reported</th>
              <th>Status</th>
              <th>Firmware</th>
              <th>Actions</th>
            </tr>
          </thead>
          <tbody id="mapping-rows">
            <tr><td colspan="6" class="empty">No devices loaded.</td></tr>
          </tbody>
        </table>
      </div>
    </section>
  </main>
  <script>
    const state = {
      latest: [],
      history: [],
      selectedDevices: new Set(),
      knownDevices: new Set(),
      deviceColors: new Map(),
      hours: 24,
      floorplanBackgroundImage: null,
      floorplanZones: [],
      activeViewIndex: 0,
      adminOpen: false,
      mappings: [],
      system: null,
      weather: null,
      weatherHistory: [],
    };
    const dashboardViews = [
      {key: "house", label: "House Diagram"},
      {key: "devices", label: "Device List Grid"},
      {key: "temperature", label: "Temperature Graph"},
      {key: "readings", label: "Latest Readings"},
    ];
    const seriesColors = [
      "#b42318", "#1f6feb", "#0f766e", "#7c3aed", "#b7791f", "#0f6b8f",
      "#a21caf", "#2f855a", "#c2410c", "#475569", "#be123c", "#2563eb",
    ];
    const outsideGraphLocations = new Set(["OutdoorA", "OutdoorB", "OutdoorC"]);
    const separateGraphLocations = new Set(["UtilityA", "UtilityB", "UtilityC", "UtilityD", "UtilityE"]);
    const insideGraphLocations = new Set(["Laundryroom"]);
    const outdoorHumidityLocations = new Set(["OutdoorA", "OutdoorB", "OutdoorC"]);
    const weatherTemperatureDeviceId = "__internet_local_weather_temperature";
    const graphGroups = [
      {
        key: "inside",
        label: "Inside",
        match: (device) => device.deviceId !== weatherTemperatureDeviceId && !isOutsideGraphLocation(device.location) && !isAtticGraphLocation(device.location) && !isSeparateGraphLocation(device.location),
      },
      {
        key: "outside",
        label: "Outside",
        match: (device) => device.deviceId === weatherTemperatureDeviceId || isOutsideGraphLocation(device.location),
      },
      {
        key: "attic",
        label: "Attic",
        match: (device) => isAtticGraphLocation(device.location),
      },
      {
        key: "separate",
        label: "Separate",
        match: (device) => isSeparateGraphLocation(device.location),
      },
    ];
    const defaultFloorplanZones = [
      {location: "OutdoorA", x: 30, y: 4, w: 18, h: 10, type: "outdoor"},
      {location: "RoomA", x: 19, y: 14, w: 14, h: 18},
      {location: "RoomB", x: 33, y: 14, w: 12, h: 18},
      {location: "RoomC", x: 45, y: 14, w: 10, h: 18},
      {location: "RoomD", x: 52, y: 14, w: 20, h: 18},
      {location: "UtilityF", x: 64, y: 14, w: 14, h: 8, type: "utility"},
      {location: "UtilityD", x: 64, y: 22, w: 14, h: 8, type: "utility"},
      {location: "UtilityE", x: 22, y: 34, w: 18, h: 10, type: "utility"},
      {location: "RoomE", x: 48, y: 30, w: 20, h: 18},
      {location: "RoomF", x: 64, y: 30, w: 14, h: 18},
      {location: "RoomG", x: 22, y: 48, w: 18, h: 14},
      {location: "UtilityC", x: 39, y: 59, w: 18, h: 8, type: "utility"},
      {location: "UtilityB", x: 39, y: 67, w: 18, h: 8, type: "utility"},
      {location: "RoomH", x: 22, y: 76, w: 18, h: 8},
      {location: "RoomI", x: 58, y: 67, w: 16, h: 8},
      {location: "Bench Device", x: 58, y: 75, w: 16, h: 8, type: "utility"},
      {location: "RoomJ", x: 68, y: 83, w: 10, h: 8},
      {location: "UtilityA", x: 78, y: 25, w: 16, h: 22, type: "outdoor"},
      {location: "OutdoorC", x: 78, y: 48, w: 16, h: 15, type: "outdoor"},
      {location: "OutdoorB", x: 49, y: 4, w: 13, h: 13, type: "outdoor"},
    ];

    function fmt(value, suffix = "") {
      if (value === null || value === undefined || Number.isNaN(value)) return "--";
      if (typeof value === "number") return `${Math.round(value * 10) / 10}${suffix}`;
      return `${value}${suffix}`;
    }

    function relativeTime(value) {
      if (!value) return "--";
      const date = new Date(value);
      if (Number.isNaN(date.getTime())) return value;
      const seconds = Math.max(0, Math.round((Date.now() - date.getTime()) / 1000));
      if (seconds < 60) return `${seconds}s ago`;
      const minutes = Math.round(seconds / 60);
      if (minutes < 60) return `${minutes}m ago`;
      const hours = Math.round(minutes / 60);
      if (hours < 48) return `${hours}h ago`;
      return date.toLocaleString();
    }

    function setText(id, value) {
      document.getElementById(id).textContent = value;
    }

    function setActiveView(index) {
      state.activeViewIndex = ((index % dashboardViews.length) + dashboardViews.length) % dashboardViews.length;
      const active = dashboardViews[state.activeViewIndex];
      for (const view of document.querySelectorAll("[data-dashboard-view]")) {
        view.classList.toggle("active", view.dataset.dashboardView === active.key);
      }
      for (const tab of document.querySelectorAll("[data-view-tab]")) {
        const isActive = tab.dataset.viewTab === active.key;
        tab.classList.toggle("active", isActive);
        tab.setAttribute("aria-selected", String(isActive));
      }
      const status = document.getElementById("view-status");
      status.replaceChildren();
      const label = document.createElement("span");
      label.textContent = active.label;
      status.appendChild(label);
      for (const [dotIndex] of dashboardViews.entries()) {
        const dot = document.createElement("span");
        dot.className = `view-dot${dotIndex === state.activeViewIndex ? " active" : ""}`;
        status.appendChild(dot);
      }
    }

    function buildViewTabs() {
      const tabs = document.getElementById("view-tabs");
      tabs.replaceChildren();
      for (const [index, view] of dashboardViews.entries()) {
        const tab = document.createElement("button");
        tab.className = "view-tab";
        tab.type = "button";
        tab.role = "tab";
        tab.dataset.viewTab = view.key;
        tab.textContent = view.label.replace(" Diagram", "").replace(" List Grid", "").replace("Temperature ", "");
        tab.addEventListener("click", () => setActiveView(index));
        tabs.appendChild(tab);
      }
    }

    function setAdminOpen(open) {
      state.adminOpen = open;
      const panel = document.getElementById("admin-view");
      const toggle = document.getElementById("admin-toggle");
      panel.classList.toggle("active", open);
      toggle.setAttribute("aria-pressed", String(open));
      toggle.textContent = open ? "Close Devices" : "Manage Devices";
      if (open) {
        loadMappings();
      }
    }

    function average(rows, key) {
      const values = rows.map((row) => row[key]).filter((value) => typeof value === "number");
      if (!values.length) return null;
      return values.reduce((sum, value) => sum + value, 0) / values.length;
    }

    function trustedAverage(rows, key, predicate) {
      const values = rows
        .filter(predicate)
        .map((row) => row[key])
        .filter((value) => typeof value === "number");
      if (!values.length) return null;
      return values.reduce((sum, value) => sum + value, 0) / values.length;
    }

    function isHumiditySuspect(row) {
      return row
        && row.sensorType === "DHT22"
        && outdoorHumidityLocations.has(row.location)
        && typeof row.humidity === "number"
        && row.humidity >= 99;
    }

    function humidityText(row) {
      return row ? fmt(row.humidity, "%") : "--";
    }

    function firmwareLabel(value) {
      if (!value) return "--";
      return value.replace("-filtered-telemetry", " filtered").replace("-signed-ota", " signed");
    }

    function currentFirmwareVersion(rows) {
      const counts = new Map();
      for (const row of rows) {
        if (!row.firmwareVersion) continue;
        counts.set(row.firmwareVersion, (counts.get(row.firmwareVersion) || 0) + 1);
      }
      let current = null;
      let currentCount = 0;
      for (const [version, count] of counts.entries()) {
        if (count > currentCount || (count === currentCount && version > current)) {
          current = version;
          currentCount = count;
        }
      }
      return current;
    }

    function deviceFirmwareLabel(value, current) {
      if (!value) return "--";
      return value === current ? "Latest" : firmwareLabel(value);
    }

    function deviceState(row) {
      if (row.stale) return ["stale", "Stale"];
      if (row.online) return ["online", "Online"];
      return ["offline", "Offline"];
    }

    function renderSummary(rows) {
      const online = rows.filter((row) => row.online && !row.stale).length;
      const stale = rows.filter((row) => row.stale).length;
      setText("device-count", rows.length);
      setText("online-count", `${online} online${stale ? `, ${stale} stale` : ""}`);
      setText("avg-temp", average(rows, "temperature") === null ? "--" : fmt(average(rows, "temperature"), " F"));
      const avgHumidity = trustedAverage(rows, "humidity", (row) => !isHumiditySuspect(row));
      setText("avg-humidity", avgHumidity === null ? "--" : fmt(avgHumidity, "%"));
      setText("avg-rssi", average(rows, "rssi") === null ? "--" : fmt(average(rows, "rssi"), " dBm"));
    }

    function renderSystemMetric(metric) {
      const element = document.getElementById("pi-temperature");
      if (!metric || typeof metric.temperatureF !== "number") {
        element.textContent = "Pi --";
        element.title = "No Raspberry Pi temperature sample available";
        renderSystemHealth(metric);
        return;
      }
      element.textContent = `Pi ${metric.temperatureF.toFixed(1)} F`;
      element.title = `CPU temperature sampled ${metric.ageSeconds ?? "?"} seconds ago`;
      renderSystemHealth(metric);
    }

    function weatherTemperatureRow(weather) {
      if (!weather || typeof weather.temperatureF !== "number" || !weather.sampledAt) return null;
      return {
        deviceId: weatherTemperatureDeviceId,
        location: "Local Weather",
        temperature: weather.temperatureF,
        humidity: null,
        rssi: null,
        status: "weather",
        seq: null,
        datetime: weather.sampledAt,
        createdAt: weather.sampledAt,
      };
    }

    function trendRows(rows) {
      const weatherRows = Array.isArray(state.weatherHistory)
        ? state.weatherHistory.map(weatherTemperatureRow).filter(Boolean)
        : [];
      if (!weatherRows.length && state.weather?.status === "ok") {
        const currentWeather = weatherTemperatureRow(state.weather);
        if (currentWeather) weatherRows.push(currentWeather);
      }
      return [...rows, ...weatherRows];
    }

    function eventStateClass(event) {
      if (!event) return "stale";
      if (event.status === "ok") return "online";
      if (event.severity === "critical" || event.status === "recovery") return "offline";
      return "stale";
    }

    function setHealthRow(prefix, event, emptyMessage) {
      const status = document.getElementById(`${prefix}-status`);
      const message = document.getElementById(`${prefix}-message`);
      const time = document.getElementById(`${prefix}-time`);
      status.className = `status ${eventStateClass(event)}`;
      if (event) {
        let eventMessage = event.message || event.eventType || emptyMessage;
        if (prefix === "watchdog" && event.details?.targetUptime) {
          eventMessage = `${eventMessage} after ${event.details.targetUptime} uptime`;
        }
        message.textContent = eventMessage;
        time.textContent = relativeTime(event.createdAt);
      } else {
        message.textContent = emptyMessage;
        time.textContent = "--";
      }
    }

    function renderSystemHealth(system) {
      const monitoring = system?.monitoring || {};
      const events = Array.isArray(monitoring.latestEvents) ? monitoring.latestEvents : [];
      setText("monitoring-count", `${events.length} recent monitoring event${events.length === 1 ? "" : "s"}`);
      setHealthRow("post-reboot", monitoring.latestPostReboot, "No check recorded");
      setHealthRow("watchdog", monitoring.latestWatchdogRelay, "No relay event recorded");
    }

    function renderDevices(rows) {
      const devices = document.getElementById("devices");
      devices.replaceChildren();
      if (!rows.length) {
        const empty = document.createElement("div");
        empty.className = "device empty";
        empty.textContent = "No devices have reported yet.";
        devices.appendChild(empty);
        return;
      }

      const sortedRows = [...rows].sort((a, b) =>
        deviceLabel(a).localeCompare(deviceLabel(b), undefined, {sensitivity: "base"})
      );
      const currentFirmware = currentFirmwareVersion(sortedRows);
      for (const row of sortedRows) {
        const card = document.createElement("article");
        card.className = "device";

        const head = document.createElement("div");
        head.className = "device-head";
        const titleBlock = document.createElement("div");
        const title = document.createElement("h2");
        title.textContent = row.location || row.deviceId;
        titleBlock.append(title);
        head.append(titleBlock);

        const metrics = document.createElement("div");
        metrics.className = "metrics";
        for (const [label, value, note] of [
          ["Temp", fmt(row.temperature, " F"), ""],
          ["Humid", humidityText(row), isHumiditySuspect(row) ? "suspect" : ""],
          ["Seen", relativeTime(row.observedAt || row.lastSeen), ""],
          ["Firmware", deviceFirmwareLabel(row.firmwareVersion, currentFirmware), ""],
        ]) {
          const metric = document.createElement("div");
          metric.className = label === "Firmware" ? "metric firmware-metric" : "metric";
          const metricLabel = document.createElement("div");
          metricLabel.className = "label";
          metricLabel.textContent = label;
          const metricValue = document.createElement("strong");
          metricValue.textContent = value;
          metric.append(metricLabel, metricValue);
          if (note) {
            const metricNote = document.createElement("span");
            metricNote.className = "metric-note";
            metricNote.textContent = note;
            metric.appendChild(metricNote);
          }
          metrics.appendChild(metric);
        }

        card.append(head, metrics);
        devices.appendChild(card);
      }
    }

    function findByLocation(rows, location) {
      return rows.find((row) => row.location === location);
    }

    function renderFloorplan(rows) {
      const plan = document.getElementById("floorplan");
      plan.replaceChildren();
      const zones = state.floorplanZones.length ? state.floorplanZones : defaultFloorplanZones;
      if (state.floorplanBackgroundImage) {
        plan.classList.add("has-image");
        plan.style.backgroundImage = `url("${state.floorplanBackgroundImage.replace(/"/g, "%22")}")`;
      } else {
        plan.classList.remove("has-image");
        plan.style.backgroundImage = "";
      }
      for (const zone of zones) {
        const row = findByLocation(rows, zone.location);
        const [stateClass] = row ? deviceState(row) : ["offline", "No data"];
        const room = document.createElement("article");
        room.className = `room-zone ${zone.type || ""} ${stateClass} ${isHumiditySuspect(row) ? "humidity-suspect" : ""}`.trim();
        room.style.setProperty("--x", `${zone.x + zone.w / 2}%`);
        room.style.setProperty("--y", `${zone.y}%`);

        const top = document.createElement("div");
        top.className = "room-head";
        const name = document.createElement("div");
        name.className = "room-name";
        name.textContent = zone.location;
        const reading = document.createElement("div");
        reading.className = "room-reading";
        reading.textContent = row ? fmt(row.temperature, " F") : "--";
        top.append(name, reading);

        const meta = document.createElement("div");
        meta.className = "room-meta";
        meta.textContent = row
          ? `${humidityText(row)} humidity${isHumiditySuspect(row) ? " suspect" : ""} - ${relativeTime(row.observedAt || row.lastSeen)}`
          : "Waiting for reading";

        room.append(top, meta);
        plan.appendChild(room);
      }
    }

    function render(rows) {
      const body = document.getElementById("readings");
      if (!rows.length) {
        body.innerHTML = '<tr><td colspan="11" class="empty">No readings yet.</td></tr>';
        return;
      }
      body.replaceChildren();
      const sortedRows = [...rows].sort((a, b) => {
        const aTemp = typeof a.temperature === "number" ? a.temperature : Number.NEGATIVE_INFINITY;
        const bTemp = typeof b.temperature === "number" ? b.temperature : Number.NEGATIVE_INFINITY;
        return bTemp - aTemp || deviceLabel(a).localeCompare(deviceLabel(b));
      });
      for (const row of sortedRows) {
        const [stateClass, stateText] = deviceState(row);
        const tr = document.createElement("tr");
        const cells = [
          row.location || row.deviceId,
          stateText,
          fmt(row.temperature, " F"),
          humidityText(row),
          fmt(row.rssi, " dBm"),
          row.seq ?? "-",
          row.stability || {state: "unknown", label: "Unknown", detail: "No sequence data"},
          row.sensorHealth || {state: "unknown", label: "Unknown", detail: "No DHT counters"},
          relativeTime(row.observedAt || row.lastSeen),
          firmwareLabel(row.firmwareVersion),
          row.deviceId,
        ];
        cells.forEach((value, index) => {
          const td = document.createElement("td");
          if (index === 1) {
            const status = document.createElement("span");
            status.className = `status ${stateClass}`;
            const dot = document.createElement("span");
            dot.className = "dot";
            status.append(dot, document.createTextNode(value));
            td.appendChild(status);
          } else if (index === 3 && isHumiditySuspect(row)) {
            const wrap = document.createElement("span");
            wrap.className = "humidity-value";
            wrap.append(document.createTextNode(value));
            const flag = document.createElement("span");
            flag.className = "humidity-flag";
            flag.textContent = "suspect";
            wrap.appendChild(flag);
            td.appendChild(wrap);
          } else if (index === 6 || index === 7) {
            const stability = document.createElement("span");
            stability.className = `health-badge ${value.state || "unknown"}`;
            const label = document.createElement("span");
            label.className = "health-label";
            label.textContent = value.label || "Unknown";
            const detail = document.createElement("span");
            detail.className = "health-detail";
            detail.textContent = value.detail || "";
            stability.append(label, detail);
            td.appendChild(stability);
          } else {
            td.textContent = value;
          }
          tr.appendChild(td);
        });
        body.appendChild(tr);
      }
    }

    function mappingStatus(message, kind = "") {
      const status = document.getElementById("mapping-status");
      status.className = `mapping-status ${kind}`.trim();
      status.textContent = message;
    }

    function renderMappings(devices) {
      const body = document.getElementById("mapping-rows");
      body.replaceChildren();
      if (!devices.length) {
        body.innerHTML = '<tr><td colspan="6" class="empty">No devices loaded.</td></tr>';
        return;
      }

      const sorted = [...devices].sort((a, b) => {
        const aName = a.configuredLocation || a.location || a.reportedLocation || a.deviceId;
        const bName = b.configuredLocation || b.location || b.reportedLocation || b.deviceId;
        return aName.localeCompare(bName);
      });

      for (const row of sorted) {
        const tr = document.createElement("tr");

        const device = document.createElement("td");
        device.className = "device-id";
        device.textContent = row.deviceId;

        const locationCell = document.createElement("td");
        const input = document.createElement("input");
        input.type = "text";
        input.value = row.configuredLocation || row.location || "";
        input.placeholder = row.reportedLocation || "UNMAPPED";
        input.autocomplete = "off";
        input.dataset.deviceId = row.deviceId;
        locationCell.appendChild(input);

        const reported = document.createElement("td");
        reported.textContent = row.reportedLocation || "--";

        const statusCell = document.createElement("td");
        const [stateClass, stateText] = deviceState(row);
        const status = document.createElement("span");
        status.className = `status ${stateClass}`;
        const dot = document.createElement("span");
        dot.className = "dot";
        status.append(dot, document.createTextNode(stateText));
        statusCell.appendChild(status);

        const firmware = document.createElement("td");
        firmware.textContent = firmwareLabel(row.firmwareVersion);

        const actions = document.createElement("td");
        const actionWrap = document.createElement("div");
        actionWrap.className = "row-actions";
        const saveButton = document.createElement("button");
        saveButton.className = "toolbar-button";
        saveButton.type = "button";
        saveButton.textContent = "Save";
        saveButton.addEventListener("click", () => saveMapping(row.deviceId, input.value));
        const clearButton = document.createElement("button");
        clearButton.className = "toolbar-button";
        clearButton.type = "button";
        clearButton.textContent = "Clear";
        clearButton.addEventListener("click", () => {
          input.value = "";
          saveMapping(row.deviceId, "");
        });
        actionWrap.append(saveButton, clearButton);
        actions.appendChild(actionWrap);

        tr.append(device, locationCell, reported, statusCell, firmware, actions);
        body.appendChild(tr);
      }
    }

    async function loadMappings() {
      try {
        mappingStatus("Loading mappings");
        const response = await fetch("/api/locations", {cache: "no-store"});
        if (!response.ok) throw new Error("Mapping API request failed");
        const payload = await response.json();
        state.mappings = Array.isArray(payload.devices) ? payload.devices : [];
        renderMappings(state.mappings);
        mappingStatus(`Loaded ${state.mappings.length} device mapping${state.mappings.length === 1 ? "" : "s"}`, "ok");
      } catch (error) {
        mappingStatus(error.message, "error");
      }
    }

    async function saveMapping(deviceId, location) {
      try {
        const username = document.getElementById("mapping-username").value;
        const password = document.getElementById("mapping-password").value;
        if (!username || !password) throw new Error("Admin username and password are required to save mappings");
        mappingStatus("Saving mapping");
        const response = await fetch("/api/locations", {
          method: "POST",
          headers: {
            "Authorization": `Basic ${btoa(`${username}:${password}`)}`,
            "Content-Type": "application/json",
          },
          body: JSON.stringify({deviceId, location}),
        });
        if (!response.ok) {
          const text = await response.text();
          throw new Error(text || "Mapping save failed");
        }
        const payload = await response.json();
        state.mappings = Array.isArray(payload.devices) ? payload.devices : [];
        renderMappings(state.mappings);
        mappingStatus(location.trim() ? "Mapping saved" : "Mapping cleared", "ok");
        refresh();
      } catch (error) {
        mappingStatus(error.message, "error");
      }
    }

    function deviceLabel(row) {
      return row.location || row.deviceId;
    }

    function floorplanZoneFor(location) {
      const zones = state.floorplanZones.length ? state.floorplanZones : defaultFloorplanZones;
      return zones.find((zone) => zone.location === location);
    }

    function isOutsideGraphLocation(location) {
      if (insideGraphLocations.has(location)) return false;
      const zone = floorplanZoneFor(location);
      return outsideGraphLocations.has(location) || zone?.type === "outdoor";
    }

    function isSeparateGraphLocation(location) {
      if (insideGraphLocations.has(location)) return false;
      const zone = floorplanZoneFor(location);
      return separateGraphLocations.has(location) || zone?.type === "utility";
    }

    function isAtticGraphLocation(location) {
      const zone = floorplanZoneFor(location);
      return zone?.type === "attic" || location.toLowerCase().startsWith("attic");
    }

    function sortedDevices(rows) {
      const seen = new Map();
      for (const row of rows) {
        if (!seen.has(row.deviceId)) seen.set(row.deviceId, deviceLabel(row));
      }
      return [...seen.entries()].sort((a, b) => a[1].localeCompare(b[1]));
    }

    function sortedDeviceInfo(rows) {
      const seen = new Map();
      for (const row of rows) {
        if (!seen.has(row.deviceId)) {
          const label = deviceLabel(row);
          seen.set(row.deviceId, {deviceId: row.deviceId, label, location: row.location || label});
        }
      }
      return [...seen.values()].sort((a, b) => a.label.localeCompare(b.label));
    }

    function syncSelectedDevices(rows) {
      for (const [deviceId] of sortedDevices(rows)) {
        if (!state.knownDevices.has(deviceId)) {
          state.knownDevices.add(deviceId);
          state.selectedDevices.add(deviceId);
        }
      }
    }

    function renderDeviceToggles(rows) {
      const toggles = document.getElementById("device-toggles");
      toggles.replaceChildren();
      const devices = sortedDeviceInfo(rows);
      for (const group of graphGroups) {
        const groupDevices = devices.filter((device) => group.match(device));
        const section = document.createElement("section");
        section.className = "device-group";

        const head = document.createElement("div");
        head.className = "device-group-head";
        const title = document.createElement("h3");
        title.className = "device-group-title";
        title.textContent = group.label;

        const groupLabel = document.createElement("label");
        groupLabel.className = "group-toggle";
        const groupInput = document.createElement("input");
        groupInput.type = "checkbox";
        groupInput.disabled = groupDevices.length === 0;
        const selectedCount = groupDevices.filter((device) => state.selectedDevices.has(device.deviceId)).length;
        groupInput.checked = groupDevices.length > 0 && selectedCount === groupDevices.length;
        groupInput.indeterminate = selectedCount > 0 && selectedCount < groupDevices.length;
        groupInput.addEventListener("change", () => {
          for (const device of groupDevices) {
            if (groupInput.checked) state.selectedDevices.add(device.deviceId);
            else state.selectedDevices.delete(device.deviceId);
          }
          renderTrend(state.history);
        });
        groupLabel.append(groupInput, document.createTextNode("All"));
        head.append(title, groupLabel);

        const items = document.createElement("div");
        items.className = "device-group-items";
        if (!groupDevices.length) {
          const empty = document.createElement("span");
          empty.className = "muted";
          empty.textContent = "No devices";
          items.appendChild(empty);
        }

        for (const {deviceId, label} of groupDevices) {
          const color = colorForDevice(deviceId);
          const item = document.createElement("label");
          item.className = "device-toggle";
          const input = document.createElement("input");
          input.type = "checkbox";
          input.checked = state.selectedDevices.has(deviceId);
          input.addEventListener("change", () => {
            if (input.checked) state.selectedDevices.add(deviceId);
            else state.selectedDevices.delete(deviceId);
            renderTrend(state.history);
          });
          const swatch = document.createElement("span");
          swatch.className = "swatch";
          swatch.style.background = color;
          item.append(input, swatch, document.createTextNode(label));
          items.appendChild(item);
        }

        section.append(head, items);
        toggles.appendChild(section);
      }
    }

    function colorForDevice(deviceId) {
      if (!state.deviceColors.has(deviceId)) {
        state.deviceColors.set(deviceId, seriesColors[state.deviceColors.size % seriesColors.length]);
      }
      return state.deviceColors.get(deviceId);
    }

    function points(rows, min, max, start, end) {
      if (!rows.length || min === max) return "";
      const span = Math.max(1, end - start);
      return [...rows].reverse()
        .filter((row) => typeof row.temperature === "number")
        .map((row) => {
          const time = new Date(row.createdAt || row.datetime).getTime();
          const x = 36 + ((time - start) / span) * 828;
          const y = 176 - ((row.temperature - min) / (max - min)) * 140;
          return `${x.toFixed(1)},${y.toFixed(1)}`;
        })
        .join(" ");
    }

    function renderTrend(rows) {
      const svg = document.getElementById("trend");
      svg.replaceChildren();
      const graphRows = trendRows(rows);
      syncSelectedDevices([...state.latest, ...graphRows]);
      renderDeviceToggles([...state.latest, ...graphRows]);
      const selectedRows = graphRows.filter((row) => state.selectedDevices.has(row.deviceId));
      if (!selectedRows.length) {
        const text = document.createElementNS("http://www.w3.org/2000/svg", "text");
        text.setAttribute("x", "450");
        text.setAttribute("y", "108");
        text.setAttribute("text-anchor", "middle");
        text.setAttribute("fill", "#53616f");
        text.textContent = graphRows.length ? "Select at least one device" : "Graph appears after readings arrive";
        svg.appendChild(text);
        setText("history-count", `${graphRows.length} reading${graphRows.length === 1 ? "" : "s"} in ${durationLabel()}`);
        return;
      }
      const temps = selectedRows.map((row) => row.temperature).filter((value) => typeof value === "number");
      const min = Math.min(75, Math.floor(Math.min(...temps) - 1));
      const max = Math.max(100, Math.ceil(Math.max(...temps) + 1));
      const times = selectedRows
        .map((row) => new Date(row.createdAt || row.datetime).getTime())
        .filter((time) => !Number.isNaN(time));
      const start = Math.min(...times);
      const end = Math.max(...times);
      const referenceValues = [...new Set([max, 100, 75, min])].sort((a, b) => b - a);
      for (const value of referenceValues) {
        const y = 176 - ((value - min) / (max - min)) * 140;
        const grid = document.createElementNS("http://www.w3.org/2000/svg", "line");
        grid.setAttribute("class", "axis");
        grid.setAttribute("x1", "36");
        grid.setAttribute("x2", "864");
        grid.setAttribute("y1", `${y}`);
        grid.setAttribute("y2", `${y}`);
        svg.appendChild(grid);
        const label = document.createElementNS("http://www.w3.org/2000/svg", "text");
        label.setAttribute("class", "axis-label");
        label.setAttribute("x", "40");
        label.setAttribute("y", `${y + 4}`);
        label.textContent = `${value} F`;
        svg.appendChild(label);
      }
      for (const [deviceId] of sortedDevices(selectedRows)) {
        const deviceRows = selectedRows.filter((row) => row.deviceId === deviceId);
        const color = colorForDevice(deviceId);
        if (deviceId === weatherTemperatureDeviceId) {
          if (deviceRows.length >= 2) {
            const line = document.createElementNS("http://www.w3.org/2000/svg", "polyline");
            line.setAttribute("class", "temp-line weather-line");
            line.setAttribute("stroke", color);
            line.setAttribute("points", points(deviceRows, min, max, start, end));
            svg.appendChild(line);
          } else {
            const weatherRow = deviceRows.find((row) => typeof row.temperature === "number");
            if (!weatherRow) continue;
            const y = 176 - ((weatherRow.temperature - min) / (max - min)) * 140;
            const line = document.createElementNS("http://www.w3.org/2000/svg", "line");
            line.setAttribute("class", "temp-line weather-line");
            line.setAttribute("stroke", color);
            line.setAttribute("x1", "36");
            line.setAttribute("x2", "864");
            line.setAttribute("y1", `${y}`);
            line.setAttribute("y2", `${y}`);
            svg.appendChild(line);
          }
        } else if (deviceRows.length >= 2) {
          const line = document.createElementNS("http://www.w3.org/2000/svg", "polyline");
          line.setAttribute("class", "temp-line");
          line.setAttribute("stroke", color);
          line.setAttribute("points", points(deviceRows, min, max, start, end));
          svg.appendChild(line);
        }
      }
      setText("history-count", `${selectedRows.length} selected readings in ${durationLabel()}`);
    }

    function durationLabel() {
      if (state.hours === 168) return "7 days";
      return `${state.hours}h`;
    }

    function setConnection(ok, message) {
      const el = document.getElementById("connection");
      el.className = ok ? "pill online" : "pill offline error";
      el.replaceChildren();
      const dot = document.createElement("span");
      dot.className = "dot";
      el.append(dot, document.createTextNode(message));
    }

    async function refresh() {
      try {
        const [
          latestResponse,
          historyResponse,
          floorplanResponse,
          systemResponse,
          weatherResponse,
          weatherHistoryResponse,
        ] = await Promise.all([
          fetch("/api/latest", {cache: "no-store"}),
          fetch(`/api/history?hours=${state.hours}&limit=50000`, {cache: "no-store"}),
          fetch("/api/floorplan", {cache: "no-store"}),
          fetch("/api/system", {cache: "no-store"}),
          fetch("/api/weather", {cache: "no-store"}),
          fetch(`/api/weather/history?hours=${state.hours}&limit=50000`, {cache: "no-store"}),
        ]);
        if (
          !latestResponse.ok
          || !historyResponse.ok
          || !floorplanResponse.ok
          || !systemResponse.ok
          || !weatherResponse.ok
          || !weatherHistoryResponse.ok
        ) {
          throw new Error("Dashboard API request failed");
        }
        state.latest = await latestResponse.json();
        state.history = await historyResponse.json();
        const floorplan = await floorplanResponse.json();
        state.system = await systemResponse.json();
        state.weather = await weatherResponse.json();
        state.weatherHistory = await weatherHistoryResponse.json();
        state.floorplanBackgroundImage = floorplan.backgroundImage || null;
        state.floorplanZones = Array.isArray(floorplan.zones) ? floorplan.zones : [];
        renderSummary(state.latest);
        renderSystemMetric(state.system);
        renderFloorplan(state.latest);
        renderDevices(state.latest);
        render(state.latest);
        renderTrend(state.history);
        setConnection(true, "Live");
        document.getElementById("last-refresh").textContent = `Updated ${new Date().toLocaleTimeString()}`;
      } catch (error) {
        setConnection(false, "Disconnected");
        document.getElementById("last-refresh").textContent = error.message;
      }
    }

    document.getElementById("history-hours").addEventListener("change", (event) => {
      state.hours = Number(event.target.value) || 24;
      refresh();
    });
    document.getElementById("admin-toggle").addEventListener("click", () => {
      setAdminOpen(!state.adminOpen);
    });
    document.getElementById("mapping-refresh").addEventListener("click", loadMappings);
    buildViewTabs();
    setActiveView(0);
    refresh();
    setInterval(refresh, 3000);
  </script>
</body>
</html>
"""


class Handler(BaseHTTPRequestHandler):
    db_path: Path = DEFAULT_DB_PATH
    firmware_dir: Path = Path("data/firmware")
    asset_dir: Path = Path("data/dashboard-assets")
    floorplan_path: Path = DEFAULT_FLOORPLAN_PATH
    stale_seconds: int = 120
    locations_path: Path = DEFAULT_LOCATIONS_PATH
    locations: dict[str, str] = {}
    retired_devices_path: Path = DEFAULT_RETIRED_DEVICES_PATH
    retired_devices: set[str] = set()
    firmware_download_key: str | None = None
    dashboard_username: str | None = None
    dashboard_password: str | None = None
    allow_unauthenticated_read: bool = False
    locations_lock = threading.Lock()

    def request_is_authenticated(self) -> bool:
        return basic_request_authorized(
            self.headers.get("Authorization"),
            self.dashboard_username,
            self.dashboard_password,
        )

    def require_authentication(self) -> bool:
        if self.request_is_authenticated():
            return True
        self.send_response(401)
        self.send_header("WWW-Authenticate", 'Basic realm="IoT Home Admin", charset="UTF-8"')
        self.send_header("Content-Length", "0")
        self.end_headers()
        return False

    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        parsed_path = parsed.path

        if parsed_path.startswith("/firmware/"):
            self.serve_firmware(parsed_path, parsed.query)
            return

        if not self.allow_unauthenticated_read and not self.require_authentication():
            return

        if parsed_path == "/" or parsed_path == "/index.html":
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(page())
            return

        if parsed_path.startswith("/dashboard-assets/"):
            self.serve_static_file(parsed_path, "/dashboard-assets/", self.asset_dir)
            return

        if parsed_path == "/api/latest":
            self.locations = load_locations(self.locations_path)
            self.retired_devices = load_retired_devices(self.retired_devices_path)
            with closing(connect(self.db_path)) as conn:
                rows = [
                    row_to_dict(row, self.stale_seconds, self.locations)
                    for row in visible_rows(latest_readings(conn), self.retired_devices)
                ]
            payload = json.dumps(rows).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)
            return

        if parsed_path == "/api/history":
            query = parse_qs(parsed.query)
            hours = query_int(query, "hours", 24)
            limit = query_int(query, "limit", 500)
            self.locations = load_locations(self.locations_path)
            self.retired_devices = load_retired_devices(self.retired_devices_path)
            with closing(connect(self.db_path)) as conn:
                rows = [
                    history_row_to_dict(row, self.locations)
                    for row in visible_rows(
                        reading_history(conn, hours, limit), self.retired_devices
                    )
                ]
            payload = json.dumps(rows).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)
            return

        if parsed_path == "/api/floorplan":
            try:
                floorplan = load_floorplan(self.floorplan_path)
            except ValueError as exc:
                self.send_error(500, str(exc))
                return
            payload = json.dumps(floorplan).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)
            return

        if parsed_path == "/api/system":
            with closing(connect(self.db_path)) as conn:
                row = latest_system_metric(conn, "pi_cpu_temperature_f")
                events = [
                    monitoring_event_to_dict(event) for event in latest_monitoring_events(conn)
                ]
                post_reboot_events = [
                    monitoring_event_to_dict(event)
                    for event in latest_monitoring_events(
                        conn, limit=1, event_type="post_reboot_check"
                    )
                ]
                watchdog_events = [
                    monitoring_event_to_dict(event)
                    for event in latest_monitoring_events(
                        conn, limit=1, event_type="watchdog_relay"
                    )
                ]
            if row is None:
                result = {"temperatureF": None, "sampledAt": None, "ageSeconds": None}
            else:
                sampled_at = parse_utc(row["created_at"])
                age_seconds = (
                    int((datetime.now(UTC) - sampled_at).total_seconds()) if sampled_at else None
                )
                result = {
                    "temperatureF": row["value"],
                    "sampledAt": format_utc(sampled_at),
                    "ageSeconds": age_seconds,
                }
            result["monitoring"] = {
                "latestEvents": events,
                "latestPostReboot": post_reboot_events[0] if post_reboot_events else None,
                "latestWatchdogRelay": watchdog_events[0] if watchdog_events else None,
            }
            payload = json.dumps(result).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)
            return

        if parsed_path == "/api/weather/history":
            query = parse_qs(parsed.query)
            hours = query_int(query, "hours", 24)
            limit = query_int(query, "limit", 500)
            with closing(connect(self.db_path)) as conn:
                rows = [
                    weather_history_row_to_dict(row)
                    for row in system_metric_history(conn, WEATHER_METRIC, hours, limit)
                ]
            payload = json.dumps(rows).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)
            return

        if parsed_path == "/api/weather":
            with closing(connect(self.db_path)) as conn:
                row = latest_system_metric(conn, WEATHER_METRIC)
            result = weather_unavailable("No stored weather sample available")
            if row is not None:
                result = weather_row_to_dict(row)
            payload = json.dumps(result).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)
            return

        if parsed_path == "/api/locations":
            try:
                self.locations = load_locations(self.locations_path)
                self.retired_devices = load_retired_devices(self.retired_devices_path)
            except ValueError as exc:
                self.send_error(500, str(exc))
                return
            with closing(connect(self.db_path)) as conn:
                rows = latest_readings(conn)
            payload = json.dumps(
                location_payload(
                    rows,
                    self.stale_seconds,
                    self.locations,
                    self.retired_devices,
                )
            ).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)
            return

        self.send_error(404)

    def do_POST(self) -> None:
        parsed = urlparse(self.path)
        if parsed.path != "/api/locations":
            self.send_error(404)
            return
        if not self.require_authentication():
            return

        try:
            length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            self.send_error(400, "Invalid content length")
            return
        if length <= 0 or length > 4096:
            self.send_error(400, "Invalid content length")
            return

        try:
            body = self.rfile.read(length)
            payload = json.loads(body.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError):
            self.send_error(400, "Invalid JSON")
            return

        if not isinstance(payload, dict):
            self.send_error(400, "Request body must be a JSON object")
            return
        device_id = str(payload.get("deviceId", "")).strip()
        location = str(payload.get("location", "")).strip()
        if not device_id or len(device_id) > 128:
            self.send_error(400, "Invalid deviceId")
            return
        if len(location) > 80:
            self.send_error(400, "Location is too long")
            return

        try:
            with self.locations_lock:
                self.locations = load_locations(self.locations_path)
                if location:
                    self.locations[device_id] = location
                else:
                    self.locations.pop(device_id, None)
                save_locations(self.locations, self.locations_path)
                self.locations = load_locations(self.locations_path)
        except ValueError as exc:
            self.send_error(400, str(exc))
            return

        with closing(connect(self.db_path)) as conn:
            rows = latest_readings(conn)
        self.retired_devices = load_retired_devices(self.retired_devices_path)
        payload_bytes = json.dumps(
            location_payload(rows, self.stale_seconds, self.locations, self.retired_devices)
        ).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(payload_bytes)))
        self.end_headers()
        self.wfile.write(payload_bytes)

    def serve_firmware(self, parsed_path: str, query_string: str) -> None:
        if not valid_client_address(self.client_address[0]):
            self.send_error(403)
            return
        keys = parse_qs(query_string).get("key", [])
        provided_key = keys[0] if len(keys) == 1 else None
        if not (
            firmware_request_authorized(provided_key, self.firmware_download_key)
            or self.request_is_authenticated()
        ):
            self.require_authentication()
            return
        self.serve_static_file(parsed_path, "/firmware/", self.firmware_dir)

    def serve_static_file(self, parsed_path: str, prefix: str, root: Path) -> None:
        relative = unquote(parsed_path.removeprefix(prefix))
        parts = Path(relative).parts
        if not parts or any(part in {"", ".", ".."} for part in parts):
            self.send_error(404)
            return

        static_root = root.resolve()
        static_path = static_root.joinpath(*parts).resolve()
        if not static_path.is_relative_to(static_root) or not static_path.is_file():
            self.send_error(404)
            return

        content_type = mimetypes.guess_type(static_path.name)[0] or "application/octet-stream"
        content = static_path.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()
        self.wfile.write(content)

    def log_message(self, format: str, *args) -> None:
        safe_path = escape(urlparse(self.path).path)
        response_code = args[1] if len(args) > 1 else "unknown"
        print(f"{self.address_string()} {self.command} {safe_path} response={response_code}")


def main() -> None:
    args = parse_args()
    if not args.firmware_download_key:
        raise SystemExit("FIRMWARE_DOWNLOAD_KEY is required to serve firmware (SEC-016)")
    if not args.username or not args.password:
        raise SystemExit(
            "DASHBOARD_USERNAME and DASHBOARD_PASSWORD are required for admin writes (SEC-009)"
        )
    with closing(connect(args.db)) as conn:
        init_db(conn)

    Handler.db_path = args.db
    Handler.firmware_dir = args.firmware_dir
    Handler.asset_dir = args.asset_dir
    Handler.floorplan_path = args.floorplan
    Handler.locations_path = args.locations
    Handler.retired_devices_path = args.retired_devices
    Handler.stale_seconds = args.stale_seconds
    Handler.locations = load_locations(args.locations)
    Handler.retired_devices = load_retired_devices(args.retired_devices)
    Handler.firmware_download_key = args.firmware_download_key
    Handler.dashboard_username = args.username
    Handler.dashboard_password = args.password
    Handler.allow_unauthenticated_read = args.allow_unauthenticated_read
    server = ThreadingHTTPServer((args.host, args.port), Handler)
    print(f"Dashboard listening on http://{args.host}:{args.port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("Dashboard stopped")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
