"""Phase-1 register tooling tests; synthetic specifications and references only."""

import copy
import json
import subprocess
import sys
from pathlib import Path

import pytest

from scripts import check_traceability as trace


@pytest.fixture
def register_tree(tmp_path):
    (tmp_path / "specs").mkdir()
    (tmp_path / "specs/01-contract.md").write_text(
        "**FR-001 — Synthetic identity** `MUST`\n", encoding="utf-8"
    )
    entry = {
        **trace.discover(tmp_path)[0],
        "lifecycle": "active",
        "implementation": "unknown",
        "verification": "unverified",
        "ac": [],
        "tests": [],
        "source": [],
        "pytest": [],
        "native": [],
        "manual": [],
        "evidence": [],
        "notes": "Not investigated.",
        "gaps": [
            {
                "kind": "missing-mapping",
                "rationale": "No AC/TEST link established.",
                "follow_up": "Phase 2: establish acceptance and test contract.",
            }
        ],
    }
    return tmp_path, {"schema_version": 1, "requirements": [entry], "features": [], "evidence": []}


def test_validate_accepts_explicit_deferred_links(register_tree):
    root, register = register_tree
    assert trace.validate(register, root, set()) == []


@pytest.mark.parametrize(
    "mutation, expected",
    [
        ("duplicate", "duplicate ID FR-001"),
        ("undefined", "undefined ID FR-999"),
        ("missing", "missing definition FR-001"),
        ("location", "spec location/heading mismatch FR-001"),
        ("status", "invalid implementation FR-001"),
        ("link", "undefined link FR-001 -> AC-999"),
        ("required", "missing AC/TEST links FR-001"),
        ("gap", "invalid gap FR-001"),
    ],
)
def test_validate_reports_inventory_contract_errors(register_tree, mutation, expected):
    root, original = register_tree
    register = copy.deepcopy(original)
    entry = register["requirements"][0]
    if mutation == "duplicate":
        register["requirements"].append(copy.deepcopy(entry))
    elif mutation == "undefined":
        entry["id"] = "FR-999"
    elif mutation == "missing":
        register["requirements"].clear()
    elif mutation == "location":
        entry["spec"]["line"] = 99
    elif mutation == "status":
        entry["implementation"] = "compliant"
    elif mutation == "link":
        entry["ac"] = ["AC-999"]
    elif mutation == "required":
        entry["gaps"] = []
    elif mutation == "gap":
        entry["gaps"][0]["follow_up"] = ""
    assert expected in trace.validate(register, root, set())


def test_references_validate_definitions_not_mentions(register_tree):
    root, register = register_tree
    (root / "code.py").write_text("def outer():\n    def inner():\n        pass\n")
    (root / "case.cpp").write_text("void test_case() {}\nRUN_TEST(test_case);\n")
    (root / "manual.md").write_text("## Safe dry run\nNo hardware.\n")
    entry = register["requirements"][0]
    entry["source"] = [{"path": "code.py", "symbol": "outer.inner"}]
    entry["pytest"] = [{"node": "tests/test_synthetic.py::test_case", "scope": "unit portion"}]
    entry["native"] = [{"path": "case.cpp", "case": "test_case", "target": "native"}]
    entry["manual"] = [{"path": "manual.md", "heading": "## Safe dry run"}]
    assert trace.validate(register, root, {"tests/test_synthetic.py::test_case"}) == []
    entry["source"][0]["symbol"] = "missing"
    entry["pytest"][0]["node"] = "tests/test_synthetic.py::test_deleted"
    entry["native"][0]["case"] = "test_missing"
    entry["manual"][0]["heading"] = "## Missing"
    errors = trace.validate(register, root, set())
    assert any("invalid symbol FR-001: code.py:missing" in e for e in errors)
    assert any("uncollected pytest node FR-001" in e for e in errors)
    assert any("invalid native case FR-001" in e for e in errors)
    assert any("invalid manual heading FR-001" in e for e in errors)
    entry["source"] = [{"path": "../outside.py"}, {"path": "deleted.py"}]
    assert (
        sum("invalid source path FR-001" in e for e in trace.validate(register, root, set())) == 2
    )


def test_evidence_and_feature_gaps_are_independent_of_verification_method(register_tree):
    root, register = register_tree
    entry = register["requirements"][0]
    entry["verification"] = "manual"
    entry["evidence"] = ["old-bench"]
    register["evidence"] = [
        {
            "id": "old-bench",
            "scope": "historical",
            "date": "2026-08-08",
            "commit": "a" * 40,
            "artifact": "sha256:" + "b" * 64,
            "command": "manual checklist TEST-030",
            "outcome": "reported-pass",
            "notes": "Historical report only.",
            "source": [{"path": "specs/01-contract.md"}],
        }
    ]
    register["features"] = [
        {
            "id": "external-watchdog",
            "requirements": [],
            "source": [],
            "pytest": [],
            "native": [],
            "manual": [],
            "evidence": [],
            "gaps": [
                {
                    "kind": "specification-gap",
                    "rationale": "No normative relay requirements.",
                    "follow_up": "Phase 2: specify watchdog guardrails.",
                }
            ],
        }
    ]
    assert trace.validate(register, root, set()) == []
    register["evidence"][0]["outcome"] = "compliant"
    register["evidence"][0]["commit"] = ""
    register["features"][0]["requirements"] = ["FR-999"]
    errors = trace.validate(register, root, set())
    assert "invalid evidence old-bench" in errors
    assert "undefined feature link external-watchdog -> FR-999" in errors
    entry["evidence"] = ["invented-pass"]
    assert "undefined evidence FR-001 -> invented-pass" in trace.validate(register, root, set())


def test_cli_generates_deterministic_report_and_rejects_stale_report(register_tree):
    root, register = register_tree
    (root / "specs/traceability.json").write_text(json.dumps(register))
    script = Path(trace.__file__).resolve()
    command = [sys.executable, str(script), "--root", str(root), "--skip-collection"]
    generated = subprocess.run(command + ["generate"], text=True, capture_output=True)
    assert generated.returncode == 0, generated.stderr
    report = root / "docs/traceability.md"
    text = report.read_text(encoding="utf-8")
    assert "not product compliance" in text
    assert "missing-mapping" in text
    assert "FR-001" in text
    assert trace.render(register) == text
    checked = subprocess.run(command + ["check"], text=True, capture_output=True)
    assert checked.returncode == 0, checked.stderr
    report.write_text("stale\n")
    stale = subprocess.run(command + ["check"], text=True, capture_output=True)
    assert stale.returncode == 1
    assert "generated report is stale" in stale.stderr
    (root / "specs/traceability.json").write_text("{broken")
    broken = subprocess.run(command + ["check"], text=True, capture_output=True)
    assert broken.returncode == 1
    assert "cannot check register" in broken.stderr


def test_collect_nodes_executes_pytest_without_running_tests(tmp_path):
    (tmp_path / "tests").mkdir()
    (tmp_path / "tests/test_synthetic.py").write_text(
        "import pytest\n@pytest.mark.parametrize('value', [1, 2])\n"
        "def test_never_executed(value):\n    raise AssertionError('must not run')\n"
    )
    assert trace.collect_nodes(tmp_path) == {
        "tests/test_synthetic.py::test_never_executed[1]",
        "tests/test_synthetic.py::test_never_executed[2]",
    }
    (tmp_path / "tests/test_synthetic.py").write_text("broken syntax !!!")
    with pytest.raises(ValueError, match="pytest collection failed"):
        trace.collect_nodes(tmp_path)


@pytest.mark.parametrize("change", ["missing-field", "wrong-list", "bad-ref", "bad-top"])
def test_malformed_schema_is_reported_not_crashed(register_tree, change):
    root, register = register_tree
    if change == "missing-field":
        del register["requirements"][0]["notes"]
    elif change == "wrong-list":
        register["requirements"][0]["ac"] = "AC-001"
    elif change == "bad-ref":
        register["requirements"][0]["source"] = [{"symbol": "not_a_path"}]
    else:
        register = []
    assert any("invalid schema" in error for error in trace.validate(register, root, set()))


def test_duplicate_spec_definitions_and_feature_ids_are_rejected(register_tree):
    root, register = register_tree
    (root / "specs/02-duplicate.md").write_text(
        "**FR-001 — Duplicate definition**\n", encoding="utf-8"
    )
    register["features"] = [
        {
            "id": "repeat",
            "requirements": ["FR-001"],
            "gaps": [],
            "source": [],
            "pytest": [],
            "native": [],
            "manual": [],
            "evidence": [],
        }
    ] * 2
    errors = trace.validate(register, root, set())
    assert "duplicate spec definition FR-001" in errors
    assert "duplicate feature ID repeat" in errors


def test_report_renders_mapping_versions_and_sorts_semantic_lists(register_tree):
    _, register = register_tree
    register["provenance"] = {
        "review_base_commit": "a" * 40,
        "pre_phase_tracked_diff_sha256": "b" * 64,
        "scope": "Mapping snapshots, not execution results.",
        "files_sha256": {"code.py": "c" * 64},
    }
    register["features"] = [
        {
            "id": name,
            "requirements": ["FR-001"],
            "gaps": [],
            "source": [],
            "pytest": [],
            "native": [],
            "manual": [],
            "evidence": [],
        }
        for name in ["z-feature", "a-feature"]
    ]
    text = trace.render(register)
    assert "Mapping provenance" in text
    assert "code.py" in text and "c" * 64 in text
    assert "b" * 64 in text
    reordered = copy.deepcopy(register)
    reordered["features"].reverse()
    assert trace.render(reordered) == text


def test_discover_definitions_ignores_mentions_and_preserves_case(tmp_path):
    specs = tmp_path / "specs"
    specs.mkdir()
    (specs / "01-contract.md").write_text(
        "# Contract\nMention FR-999 and **SEC-999** mid-line.\n"
        "**FR-030a — Sensor health** `SHOULD`\nSee FR-030.\n"
        "**API-024B — Weather** `MAY`\n**AC-019A** (FR-030a)\n"
        "```\n**TEST-999 — Example, not a definition**\n```\n",
        encoding="utf-8",
    )
    found = trace.discover(tmp_path)
    assert [entry["id"] for entry in found] == ["FR-030a", "API-024B", "AC-019A"]
    assert found[0]["spec"] == {"path": "specs/01-contract.md", "line": 3}
    assert found[0]["heading"] == "**FR-030a — Sensor health** `SHOULD`"
