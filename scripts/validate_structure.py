#!/usr/bin/env python3
"""Static repository checks that do not contact managed hosts."""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

import yaml
from jinja2 import Environment, TemplateSyntaxError

ROOT = Path(__file__).resolve().parents[1]
COLLECTION = ROOT / "collections/ansible_collections/nima/platform"
ROLE_ROOT = COLLECTION / "roles"
EXCLUDED_PARTS = {
    ".git", ".vagrant", ".venv", "venv", ".ansible", ".local-secrets",
    ".local-archive", "__pycache__", "artifacts", "context",
}
errors: list[str] = []


def fail(message: str) -> None:
    errors.append(message)


def included(path: Path) -> bool:
    rel = path.relative_to(ROOT)
    if any(part in EXCLUDED_PARTS for part in rel.parts):
        return False
    if rel.parts[:3] == ("collections", "ansible_collections", "community"):
        return False
    if path.name in {"secret.yml", "secret.yaml", "secrets.yml", "secrets.yaml"}:
        return False
    return True


# 1. YAML syntax in maintained project source only.
for path in ROOT.rglob("*"):
    if path.is_file() and path.suffix in {".yml", ".yaml"} and included(path):
        try:
            list(yaml.safe_load_all(path.read_text(encoding="utf-8")))
        except Exception as exc:  # noqa: BLE001
            fail(f"YAML: {path.relative_to(ROOT)}: {exc}")

# 2. Jinja syntax in the maintained collection.
env = Environment()
for path in COLLECTION.rglob("*.j2"):
    if not included(path):
        continue
    try:
        env.parse(path.read_text(encoding="utf-8"))
    except TemplateSyntaxError as exc:
        fail(f"Jinja: {path.relative_to(ROOT)}:{exc.lineno}: {exc.message}")

# 3. Local collection role references from top-level Playbooks must exist.
roles = {p.name for p in ROLE_ROOT.iterdir() if p.is_dir()}
role_ref = re.compile(r"\brole:\s*nima\.platform\.([a-zA-Z0-9_]+)\b")
for path in (ROOT / "playbooks").glob("*.yml"):
    for name in role_ref.findall(path.read_text(encoding="utf-8")):
        if name not in roles:
            fail(f"Role reference: {path.relative_to(ROOT)} -> nima.platform.{name} does not exist")

# 4. Static task imports and literal template/copy sources must exist.
import_ref = re.compile(r"ansible\.builtin\.import_tasks:\s*['\"]?([A-Za-z0-9_.-]+)['\"]?")
for role in ROLE_ROOT.iterdir():
    if not role.is_dir():
        continue
    task_dir = role / "tasks"
    if task_dir.exists():
        for path in task_dir.glob("*.y*ml"):
            for ref in import_ref.findall(path.read_text(encoding="utf-8")):
                if not (task_dir / ref).exists():
                    fail(f"Task import: {path.relative_to(ROOT)} -> {ref} missing")
            for doc in yaml.safe_load_all(path.read_text(encoding="utf-8")):
                if not isinstance(doc, list):
                    continue
                for task in doc:
                    if not isinstance(task, dict):
                        continue
                    for module, folder in (("ansible.builtin.template", "templates"), ("ansible.builtin.copy", "files")):
                        body = task.get(module)
                        if not isinstance(body, dict):
                            continue
                        src = body.get("src")
                        if not isinstance(src, str) or "{{" in src or "{%" in src or src.startswith("/"):
                            continue
                        if not (role / folder / src.rstrip("/")).exists():
                            fail(f"Source: {path.relative_to(ROOT)} -> {folder}/{src} missing")

for path in (ROOT / "playbooks").glob("*.yml"):
    for ref in import_ref.findall(path.read_text(encoding="utf-8")):
        if not (path.parent / ref).exists():
            fail(f"Playbook task import: {path.relative_to(ROOT)} -> {ref} missing")

# 5. Safe, narrowly scoped ignore rules; examples and task files must remain trackable.
gitignore_path = ROOT / ".gitignore"
gitignore = gitignore_path.read_text(encoding="utf-8") if gitignore_path.exists() else ""
for dangerous in ("**/*secret*.yml", "**/*secret*.yaml"):
    if any(line.strip() == dangerous for line in gitignore.splitlines()):
        fail(f"Dangerous .gitignore rule hides code/config files: {dangerous}")

# 6. Required local-first repository files.
for rel in (
    "playbooks/baseline.yml", "inventories/lab/hosts.yml",
    "collections/requirements.yml", "ansible.cfg", "Makefile", "Vagrantfile",
):
    if not (ROOT / rel).is_file():
        fail(f"Required repository file missing: {rel}")

# 7. Check tracked source only for legacy vault_ references and private-key blocks.
try:
    tracked = subprocess.run(
        ["git", "-C", str(ROOT), "ls-files", "-z"],
        check=True, capture_output=True,
    ).stdout.decode().split("\0")
    scan_paths = [ROOT / p for p in tracked if p]
except (FileNotFoundError, subprocess.CalledProcessError):
    scan_paths = [p for p in ROOT.rglob("*") if p.is_file() and included(p)]

for path in scan_paths:
    if not path.is_file() or not included(path):
        continue
    if path.suffix not in {".yml", ".yaml", ".j2", ".md", ".cfg", ".txt", ".ini", ".py", ""}:
        continue
    try:
        text = path.read_text(encoding="utf-8")
    except (UnicodeDecodeError, OSError):
        continue
    if re.search(r"\bvault_[A-Za-z0-9_]+", text):
        fail(f"Legacy vault_ reference remains: {path.relative_to(ROOT)}")
    if ("BEGIN OPENSSH " + "PRIVATE KEY") in text or ("BEGIN RSA " + "PRIVATE KEY") in text:
        fail(f"Private key material found: {path.relative_to(ROOT)}")

# 8. Required collection metadata.
try:
    galaxy = yaml.safe_load((COLLECTION / "galaxy.yml").read_text(encoding="utf-8"))
    for key in ("namespace", "name", "version", "readme", "authors"):
        if not galaxy.get(key):
            fail(f"galaxy.yml missing required value: {key}")
    if galaxy.get("namespace") != "nima" or galaxy.get("name") != "platform":
        fail("galaxy.yml must identify the collection as nima.platform")
except Exception as exc:  # noqa: BLE001
    fail(f"Collection metadata could not be loaded: {exc}")

if errors:
    print(f"FAILED: {len(errors)} structural issue(s)")
    for error in errors:
        print(f"- {error}")
    sys.exit(1)

print("OK: YAML, Jinja, local role references, static imports/sources, collection metadata, and secret guards passed")
