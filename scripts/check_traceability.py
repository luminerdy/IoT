"""Deterministic Phase-1 inventory/report tooling, not a compliance checker."""

from __future__ import annotations

import argparse
import ast
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

ID = r"(?:FR|SEC|NFR|TECH|DATA|API|AC|TEST)-[0-9]{3}[A-Za-z]?"
DEFINITION = re.compile(rf"^\*\*({ID})(?=\s|\*\*)")


def discover(root: Path) -> list[dict]:
    """Read definition headings only, excluding fenced examples and mentions."""
    found = []
    for path in sorted((root / "specs").glob("*.md")):
        fenced = False
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if line.lstrip().startswith(("```", "~~~")):
                fenced = not fenced
            match = DEFINITION.match(line) if not fenced else None
            if match:
                found.append(
                    {
                        "id": match[1],
                        "spec": {"path": path.relative_to(root).as_posix(), "line": number},
                        "heading": line,
                    }
                )
    return found


STATES = {
    "lifecycle": {"active", "superseded", "deprecated"},
    "implementation": {"implemented", "partial", "missing", "unknown", "not-applicable"},
    "verification": {"automated", "manual", "mixed", "planned", "unverified"},
}
GAPS = {
    "missing-mapping",
    "missing-test",
    "missing-implementation",
    "policy-ambiguity",
    "insufficient-evidence",
    "specification-gap",
}


def schema_errors(register: object) -> list[str]:
    """Check container/field types before semantic validation (no extra dependency)."""
    if not isinstance(register, dict) or any(
        not isinstance(register.get(key), list) for key in ("requirements", "features", "evidence")
    ):
        return ["invalid schema: expected object with requirements/features/evidence arrays"]
    errors = []
    for group in ("requirements", "features", "evidence"):
        for index, record in enumerate(register[group]):
            label = f"{group}[{index}]"
            if not isinstance(record, dict) or not isinstance(record.get("id"), str):
                errors.append(f"invalid schema: {label} needs string id")
                continue
            fields = {"source": list}
            if group != "evidence":
                fields.update({k: list for k in ("pytest", "native", "manual", "evidence", "gaps")})
            if group == "requirements":
                fields.update({k: str for k in ("heading", "notes", *STATES)})
                fields.update({"spec": dict, "ac": list, "tests": list})
            elif group == "features":
                fields["requirements"] = list
            if any(not isinstance(record.get(k), t) for k, t in fields.items()):
                errors.append(f"invalid schema: {label} missing/wrong field type")
                continue
            if group == "requirements" and (
                not isinstance(record["spec"].get("path"), str)
                or type(record["spec"].get("line")) is not int
            ):
                errors.append(f"invalid schema: {label}.spec needs path/line")
            for key in ("ac", "tests", "requirements", "evidence"):
                if key in record and any(not isinstance(x, str) for x in record[key]):
                    errors.append(f"invalid schema: {label}.{key} needs string items")
            for key, required in {
                "source": ("path",),
                "pytest": ("node", "scope"),
                "native": ("path", "case", "target"),
                "manual": ("path", "heading"),
                "gaps": ("kind", "rationale", "follow_up"),
            }.items():
                for ref in record.get(key, []):
                    if (
                        not isinstance(ref, dict)
                        or any(not isinstance(ref.get(k), str) for k in required)
                        or ("symbol" in ref and not isinstance(ref["symbol"], str))
                    ):
                        errors.append(f"invalid schema: {label}.{key} malformed reference")
    return sorted(errors)


def validate(register: dict, root: Path, nodes: set[str] | None) -> list[str]:
    """Validate register integrity; an acknowledged product gap is not an error."""
    errors = schema_errors(register)
    if errors:
        return errors
    definitions = discover(root)
    defined = {}
    for definition in definitions:
        identifier = definition["id"]
        if identifier in defined:
            errors.append(f"duplicate spec definition {identifier}")
        defined[identifier] = definition
    records = register["requirements"]
    ids = [r["id"] for r in records]
    for identifier in sorted(set(ids)):
        if ids.count(identifier) > 1:
            errors.append(f"duplicate ID {identifier}")
        if identifier not in defined:
            errors.append(f"undefined ID {identifier}")
    errors.extend(
        f"missing definition {identifier}" for identifier in sorted(set(defined) - set(ids))
    )
    if register.get("schema_version") != 1:
        errors.append("unsupported schema_version")
    for entry in records:
        identifier = entry["id"]
        definition = defined.get(identifier)
        if definition and any(entry.get(k) != definition[k] for k in ("spec", "heading")):
            errors.append(f"spec location/heading mismatch {identifier}")
        for dimension, choices in STATES.items():
            if entry.get(dimension) not in choices:
                errors.append(f"invalid {dimension} {identifier}")
        for field, prefix in (("ac", "AC-"), ("tests", "TEST-")):
            for linked in entry[field]:
                if linked not in defined:
                    errors.append(f"undefined link {identifier} -> {linked}")
                elif not linked.startswith(prefix):
                    errors.append(f"wrong link family {identifier} -> {linked}")
        for gap in entry["gaps"]:
            if gap.get("kind") not in GAPS or not gap.get("rationale") or not gap.get("follow_up"):
                errors.append(f"invalid gap {identifier}")
        if (
            entry["lifecycle"] == "active"
            and identifier.startswith(("FR-", "SEC-"))
            and (not entry["ac"] or not entry["tests"])
        ):
            if not any(
                g.get("kind") == "missing-mapping" and g.get("rationale") and g.get("follow_up")
                for g in entry["gaps"]
            ):
                errors.append(f"missing AC/TEST links {identifier}")
    evidence = register.get("evidence", [])
    evidence_ids = [e["id"] for e in evidence]
    for item in evidence:
        valid = (
            evidence_ids.count(item["id"]) == 1
            and item.get("scope") in {"historical", "candidate"}
            and item.get("outcome") in {"pass", "fail", "qualified", "reported-pass", "not-run"}
            and re.fullmatch(r"[0-9a-f]{40}", item.get("commit", ""))
            and item.get("command")
            and item.get("notes")
            and re.fullmatch(r"\d{4}-\d{2}-\d{2}", item.get("date", ""))
            and (item.get("artifact") or item.get("dirty_tree_sha256"))
            and item.get("source")
        )
        if not valid:
            errors.append(f"invalid evidence {item['id']}")
    features = register.get("features", [])
    feature_ids = [feature["id"] for feature in features]
    errors.extend(
        f"duplicate feature ID {identifier}"
        for identifier in sorted(set(feature_ids))
        if feature_ids.count(identifier) > 1
    )
    for feature in features:
        for linked in feature.get("requirements", []):
            if linked not in defined:
                errors.append(f"undefined feature link {feature['id']} -> {linked}")
        if not feature.get("requirements") and not any(
            g.get("kind") == "specification-gap" and g.get("rationale") and g.get("follow_up")
            for g in feature.get("gaps", [])
        ):
            errors.append(f"missing feature specification gap {feature['id']}")
    for entry in records + features:
        for linked in entry.get("evidence", []):
            if linked not in evidence_ids:
                errors.append(f"undefined evidence {entry['id']} -> {linked}")
    errors.extend(reference_errors(records + features + evidence, root, nodes))
    return sorted(errors)


def source_symbols(path: Path) -> set[str]:
    """Python qualified definitions; conservative C++ function/class definitions."""
    text = path.read_text(encoding="utf-8")
    if path.suffix == ".py":
        symbols = set()

        def walk(node, prefix=""):
            for child in ast.iter_child_nodes(node):
                name = prefix
                if isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                    name = f"{prefix}.{child.name}" if prefix else child.name
                    symbols.add(name)
                walk(child, name)

        walk(ast.parse(text))
        return symbols
    return set(
        re.findall(r"^\s*(?:[\w:*<>]+\s+)+([\w:]+)\s*\([^;{}]*\)\s*(?:const\s*)?\{", text, re.M)
    ) | set(re.findall(r"^\s*(?:class|struct)\s+(\w+)", text, re.M))


def reference_errors(records: list[dict], root: Path, nodes: set[str] | None) -> list[str]:
    errors = []
    for entry in records:
        identifier = entry["id"]
        for kind in ("source", "native", "manual"):
            for ref in entry.get(kind, []):
                relative = Path(ref["path"])
                path = root / relative
                if (
                    relative.is_absolute()
                    or ".." in relative.parts
                    or not path.is_file()
                    or not path.resolve().is_relative_to(root.resolve())
                ):
                    errors.append(f"invalid {kind} path {identifier}: {relative}")
                    continue
                if "symbol" in ref and ref["symbol"] not in source_symbols(path):
                    errors.append(f"invalid symbol {identifier}: {relative}:{ref['symbol']}")
                if kind == "native":
                    case = re.escape(ref["case"])
                    text = path.read_text(encoding="utf-8")
                    if (
                        ref["target"] != "native"
                        or not re.search(rf"RUN_TEST\(\s*{case}\s*\)", text)
                        or ref["case"] not in source_symbols(path)
                    ):
                        errors.append(f"invalid native case {identifier}: {relative}:{ref['case']}")
                if (
                    kind == "manual"
                    and ref["heading"] not in path.read_text(encoding="utf-8").splitlines()
                ):
                    errors.append(
                        f"invalid manual heading {identifier}: {relative}:{ref['heading']}"
                    )
        for ref in entry.get("pytest", []):
            if not ref.get("scope"):
                errors.append(f"missing pytest scope {identifier}")
            if nodes is not None and ref["node"] not in nodes:
                errors.append(f"uncollected pytest node {identifier}: {ref['node']}")
    return errors


def render(register: dict) -> str:
    """Render sorted navigation and gaps without inferring execution results."""
    records = sorted(register["requirements"], key=lambda r: r["id"])
    lines = [
        "# Traceability register",
        "",
        "Generated from `specs/traceability.json`; do not edit.",
        "",
        "Integrity of mappings is not product compliance. Available verification methods",
        "are not recorded passes. Unknown is not missing. Historical evidence is not current.",
        "",
        f"Requirements: {len(records)}",
        "",
    ]
    for dimension in ("family", "lifecycle", "implementation", "verification"):
        counts = Counter(
            r["id"].split("-")[0] if dimension == "family" else r[dimension] for r in records
        )
        lines.append(f"- {dimension}: " + ", ".join(f"{k}={v}" for k, v in sorted(counts.items())))
    gaps = Counter(g["kind"] for r in records + register.get("features", []) for g in r["gaps"])
    lines += [
        "- Open gap records: " + ", ".join(f"{k}={v}" for k, v in sorted(gaps.items())),
        "",
        "## Features",
        "",
    ]
    for feature in sorted(register.get("features", []), key=lambda r: r["id"]):
        lines += [
            f"### Feature: {feature['id']}",
            "",
            "Requirements: "
            + (
                ", ".join(f"[{i}](#{i.lower()})" for i in sorted(feature["requirements"]))
                or "none — specification gap"
            ),
            "",
        ]
        lines.extend(render_details(feature))
    lines += ["## Requirements", ""]
    for record in records:
        identifier = record["id"]
        incoming = [r["id"] for r in records if identifier in r["ac"] + r["tests"]]
        features = sorted(
            f["id"] for f in register.get("features", []) if identifier in f["requirements"]
        )
        lines += [
            f"### {identifier}",
            "",
            record["heading"],
            "",
            f"Definition: `{record['spec']['path']}:{record['spec']['line']}`",
            "",
            " | ".join(f"{d}: **{record[d]}**" for d in STATES),
            "",
            "AC: " + (", ".join(record["ac"]) or "none"),
            "TEST: " + (", ".join(record["tests"]) or "none"),
            "Incoming links: " + (", ".join(incoming) or "none"),
            "Features: " + (", ".join(features) or "none"),
            "",
        ]
        lines.extend(render_details(record))
    lines += ["## Recorded evidence", ""]
    for item in sorted(register.get("evidence", []), key=lambda e: e["id"]):
        lines += [
            f"### {item['id']}",
            "",
            f"Scope: **{item['scope']}**; outcome: **{item['outcome']}**",
            f"Date: {item['date']}; commit: `{item['commit']}`",
            f"Artifact: `{item.get('artifact', 'none')}`",
            f"Dirty-tree SHA-256: `{item.get('dirty_tree_sha256', 'none')}`",
            f"Command/procedure: `{item['command']}`",
            item["notes"],
            "",
        ]
        lines.extend(render_details(item))
    provenance = register.get("provenance", {})
    if provenance:
        lines += [
            "## Mapping provenance",
            "",
            provenance["scope"],
            "",
            f"Review base commit: `{provenance['review_base_commit']}`",
            f"Pre-phase tracked diff SHA-256: `{provenance['pre_phase_tracked_diff_sha256']}`",
            "",
            "Snapshots identify reviewed files; they are not pass records and are not",
            "automatically refreshed on generation. Later edits require mapping review.",
            "",
        ]
        lines += [
            f"- `{path}` — SHA-256 `{digest}`"
            for path, digest in sorted(provenance["files_sha256"].items())
        ]
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def render_details(record: dict) -> list[str]:
    lines = []
    if record.get("notes"):
        lines += [record["notes"], ""]
    for ref in sorted(record.get("source", []), key=lambda r: (r["path"], r.get("symbol", ""))):
        lines.append(
            f"- Source: `{ref['path']}`" + (f" :: `{ref['symbol']}`" if "symbol" in ref else "")
        )
    for ref in sorted(record.get("pytest", []), key=lambda r: r["node"]):
        lines.append(f"- Available pytest: `{ref['node']}` — {ref['scope']}")
    for ref in sorted(record.get("native", []), key=lambda r: (r["path"], r["case"])):
        lines.append(f"- Available native: `{ref['target']}` / `{ref['path']}` :: `{ref['case']}`")
    for ref in sorted(record.get("manual", []), key=lambda r: (r["path"], r["heading"])):
        lines.append(f"- Manual procedure/contract: `{ref['path']}` / {ref['heading']}")
    lines.append("- Recorded evidence: " + (", ".join(record.get("evidence", [])) or "none"))
    for gap in sorted(record.get("gaps", []), key=lambda g: (g["kind"], g["rationale"])):
        lines.append(f"- OPEN **{gap['kind']}**: {gap['rationale']} Follow-up: {gap['follow_up']}")
    return lines + [""]


def collect_nodes(root: Path) -> set[str]:
    """Collect exact node IDs with this interpreter; never execute test bodies."""
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "-o", "addopts=", "--collect-only", "-q"],
        cwd=root,
        text=True,
        capture_output=True,
        timeout=120,
    )
    if result.returncode != 0:
        raise ValueError(
            f"pytest collection failed ({result.returncode}):\n{result.stdout}{result.stderr}"
        )
    return {line.strip() for line in result.stdout.splitlines() if re.match(r"^\S+\.py::", line)}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("generate", "check"))
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument(
        "--skip-collection",
        action="store_true",
        help="Structural-only check; does NOT validate pytest node existence.",
    )
    args = parser.parse_args(argv)
    try:
        register = json.loads((args.root / "specs/traceability.json").read_text(encoding="utf-8"))
        nodes = None if args.skip_collection else collect_nodes(args.root)
        errors = validate(register, args.root, nodes)
        report = args.root / "docs/traceability.md"
        expected = render(register) if not errors else ""
        if not errors and args.command == "generate":
            report.parent.mkdir(parents=True, exist_ok=True)
            report.write_text(expected, encoding="utf-8")
        elif not errors and (not report.exists() or report.read_text(encoding="utf-8") != expected):
            errors.append("generated report is stale; run generate")
        if errors:
            print("\n".join(errors), file=sys.stderr)
            return 1
        mode = (
            "structural only; pytest NOT checked"
            if nodes is None
            else f"{len(nodes)} pytest nodes collected"
        )
        print(
            f"Register integrity OK: {len(register['requirements'])} requirements; {mode}; not compliance."
        )
        return 0
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"cannot check register: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
