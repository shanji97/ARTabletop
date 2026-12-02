"""Offline inventory and restoration check for #121; uses only Python's stdlib."""
from __future__ import annotations

import argparse
import ast
import csv
import hashlib
import io
import json
from pathlib import Path
import re
import subprocess
import tarfile

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
BASE = "f0db7a3f381934a64becbf52e364b2ece0a89319"
TAG = "archive/eight-ball-before-121"
PYTHON = "PoolSimulatorComponents/CameraAnalysis/"
UNITY = "PoolSimulatorComponents/PTS_2/"
SCRIPTS = UNITY + "Assets/Scripts/"
OLD_DEMO = PYTHON + "testing.py"
NEW_DEMO = "archive/eight-ball/python/testing.py"


def git(*args: str) -> bytes:
    return subprocess.check_output(["git", *args], cwd=ROOT)


def tree() -> dict[str, str]:
    entries = {}
    for record in git("ls-tree", "-rz", BASE).split(b"\0"):
        if record:
            header, name = record.split(b"\t", 1)
            if header.split()[1] == b"blob":
                entries[name.decode("utf-8")] = header.split()[2].decode("ascii")
    return entries


def text(path: str) -> str:
    return git("show", f"{BASE}:{path}").decode("utf-8-sig")


def imports(source: str) -> list[str]:
    result = set()
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Import):
            result.update(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            result.add(node.module.split(".")[0])
    return sorted(result)


def inventory(entries: dict[str, str]) -> dict:
    py = {p: text(p) for p in entries if p.startswith(PYTHON) and p.endswith(".py")}
    cs = {p: text(p) for p in entries if p.startswith(SCRIPTS) and p.endswith(".cs")}
    serialized = {
        p: text(p) for p in entries if p.startswith(UNITY + "Assets/")
        and p.endswith((".unity", ".prefab", ".asset", ".asmdef"))
    }
    metas = {p: text(p) for p in entries if p.startswith(UNITY + "Assets/") and p.endswith(".meta")}
    guid_paths = {}
    for p, source in metas.items():
        match = re.search(r"(?m)^guid: ([0-9a-f]{32})", source)
        if match:
            guid_paths.setdefault(match[1], []).append(p[:-5])
    by_path = {p: guid for guid, paths in guid_paths.items() for p in paths}
    reusable = {"__init__", "connection", "calibration", "metrics", "stats_logger",
                "environment_input", "droid_cam_controller", "aruco", "aruco_droidcam_test", "qr"}
    rows = []
    for p, source in py.items():
        name = Path(p).stem
        refs = [other for other, code in py.items() if other != p and name in imports(code)]
        decision = "archive-demo" if p == OLD_DEMO else (
            "retain-reuse-candidate" if name in reusable else "retain-mixed-or-unresolved")
        rows.append([p, "python", decision, ";".join(imports(source)), ";".join(refs), "", 0,
                     entries[p], NEW_DEMO if p == OLD_DEMO else p])
    for p, source in cs.items():
        types = re.findall(r"\b(?:class|struct|enum|interface)\s+(\w+)", source)
        pattern = re.compile(r"\b(?:" + "|".join(map(re.escape, types)) + r")\b") if types else None
        refs = [other for other, code in cs.items() if other != p and pattern and pattern.search(code)]
        guid = by_path.get(p)
        asset_refs = [other for other, code in serialized.items() if guid and guid in code]
        rows.append([p, "csharp", "retain-pending-editor-and-domain-review", ";".join(types),
                     ";".join(refs), ";".join(asset_refs), source.count("[SerializeField]"), entries[p], p])
    for p in serialized:
        if p.endswith((".unity", ".prefab", ".asmdef")):
            rows.append([p, Path(p).suffix[1:], "retain-pending-editor-review", "", "", "", 0, entries[p], p])
    with (HERE / "inventory.csv").open("w", encoding="utf-8", newline="") as output:
        writer = csv.writer(output)
        writer.writerow(["original_path", "kind", "decision", "imports_or_types", "lexical_source_references",
                         "serialized_guid_references", "serialize_field_count", "base_git_blob", "current_path"])
        writer.writerows(sorted(rows))
    summary = {
        "base": BASE, "python_modules": len(py), "unity_scripts": len(cs),
        "unity_scenes": sum(p.endswith(".unity") for p in serialized),
        "unity_prefabs": sum(p.endswith(".prefab") for p in serialized),
        "unity_assemblies": sum(p.endswith(".asmdef") for p in serialized),
        "duplicate_local_guids": {g: paths for g, paths in guid_paths.items() if len(paths) > 1},
        "demo_importers": next(row[4] for row in rows if row[0] == OLD_DEMO),
        "review_scope": "AST imports; lexical C# type references; serialized local GUID references. "
                        "Reflection, dynamic imports, package GUIDs and Editor integration require manual review.",
    }
    (HERE / "evidence" / "inventory-summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    return summary


def verify(entries: dict[str, str]) -> dict:
    if git("rev-parse", f"{TAG}^{{commit}}").decode().strip() != BASE:
        raise RuntimeError("Archive tag is missing or points to another commit")
    manifest = json.loads((HERE / "manifest.json").read_text(encoding="utf-8"))
    for move in manifest["moves"]:
        destination = ROOT / move["to"]
        if (ROOT / move["from"]).exists() or not destination.is_file():
            raise RuntimeError("Move is incomplete: " + move["from"])
        blob = git("hash-object", "--path=" + move["from"], move["to"]).decode().strip()
        if blob != entries[move["from"]]:
            raise RuntimeError("Archived source content changed: " + move["to"])
    selected = [p for p in entries if p.startswith(PYTHON) and p.endswith(".py")]
    prefixes = [SCRIPTS, UNITY + "Packages/", UNITY + "ProjectSettings/"]
    expected = {p: blob for p, blob in entries.items() if p in selected or p.startswith(tuple(prefixes))}
    payload = git("archive", "--format=tar", TAG, "--", *selected, *prefixes)
    restored = {}
    with tarfile.open(fileobj=io.BytesIO(payload)) as archive:
        for member in archive:
            if member.isfile():
                data = archive.extractfile(member).read()
                restored[member.name] = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
    if restored != expected:
        raise RuntimeError("Restored source/configuration blobs differ from the baseline")
    changed = git("diff", BASE, "--name-only", "--", UNITY).decode().splitlines()
    untracked = git("ls-files", "--others", "--exclude-standard", "--", UNITY).decode().splitlines()
    if changed or untracked:
        raise RuntimeError("Unity tree changed; Editor validation is required")
    if git("diff", BASE, "--name-only", "--", PYTHON + "formatters.py").strip():
        raise RuntimeError("Wire formatter changed during archive cleanup")
    return {"archive_commit": BASE, "restored_source_and_config_files": len(restored),
            "restored_bytes": len(payload), "moved_source_blobs_match": True,
            "unity_tree_unchanged": True, "wire_formatter_unchanged": True,
            "unity_editor_compilation": "not_run_no_pipeline_connection",
            "excluded_from_restore_probe": "Assets outside Scripts, datasets, local/ignored files; full tracked tree remains on tag"}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inventory", action="store_true", help="Write inventory of the frozen baseline")
    args = parser.parse_args()
    (HERE / "evidence").mkdir(exist_ok=True)
    entries = tree()
    if args.inventory:
        print(json.dumps(inventory(entries), indent=2))
    else:
        result = verify(entries)
        (HERE / "evidence" / "restore-check.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
