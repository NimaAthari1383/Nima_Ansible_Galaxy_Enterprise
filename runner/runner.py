#!/usr/bin/env python3
"""Interactive local Ansible pipeline with file-change watching."""
from __future__ import annotations

import argparse
import json
import queue
import re
import shlex
import subprocess
import sys
import time
from pathlib import Path
from typing import Iterable

ROOT = Path(__file__).resolve().parents[1]
PLAYBOOK_DIR = ROOT / "playbooks"
INVENTORY_DIR = ROOT / "inventories"
IGNORED_PARTS = {
    ".git", ".vagrant", ".venv", "venv", ".ansible", ".agents", ".codex", "__pycache__",
    ".local-secrets", ".local-archive", ".local-logs", "artifacts", "context",
}
IGNORED_SUFFIXES = {".pyc", ".retry", ".swp", ".tmp", ".log"}


def relative_path(path: Path) -> Path | None:
    try:
        return path.resolve(strict=False).relative_to(ROOT)
    except ValueError:
        return None


def should_ignore(path: Path) -> bool:
    rel = relative_path(path)
    if rel is None:
        return True
    if any(part in IGNORED_PARTS for part in rel.parts):
        return True
    if rel.parts[:3] == ("collections", "ansible_collections", "community"):
        return True
    if len(rel.parts) >= 3 and rel.parts[:2] == ("collections", "ansible_collections") and rel.parts[2] != "nima":
        return True
    if path.suffix.lower() in IGNORED_SUFFIXES:
        return True
    if path.name in {"secret.yml", "secret.yaml", "secrets.yml", "secrets.yaml"} and "inventories" in rel.parts and "group_vars" in rel.parts:
        return True
    if path.name.startswith((".#", "~$")) or path.name.endswith("~"):
        return True
    return False


def run_command(command: list[str], *, capture: bool = False) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        command,
        cwd=ROOT,
        text=True,
        check=False,
        capture_output=capture,
    )


def choose(title: str, options: list[str], *, allow_cancel: bool = True) -> str | None:
    if not options:
        print(f"No options available for {title}.")
        return None
    print(f"\n{title}")
    for index, option in enumerate(options, start=1):
        print(f"  {index:>2}. {option}")
    suffix = " (0 = cancel)" if allow_cancel else ""
    while True:
        answer = input(f"Select number{suffix}: ").strip()
        if allow_cancel and answer == "0":
            return None
        if answer.isdigit() and 1 <= int(answer) <= len(options):
            return options[int(answer) - 1]
        print("Invalid selection. Try again.")


def discover_playbooks() -> list[str]:
    return [f"playbooks/{p.name}" for p in sorted(PLAYBOOK_DIR.glob("*.yml"))]


def discover_inventories() -> list[str]:
    return [
        str(p.relative_to(ROOT))
        for p in sorted(INVENTORY_DIR.glob("*/hosts.yml"))
        if p.is_file()
    ]


def inventory_targets(inventory: str) -> tuple[set[str], set[str]]:
    result = run_command(["ansible-inventory", "-i", inventory, "--list"], capture=True)
    if result.returncode != 0:
        print(result.stderr or result.stdout)
        raise RuntimeError("Could not read the selected inventory.")
    data = json.loads(result.stdout)
    hosts: set[str] = set(data.get("_meta", {}).get("hostvars", {}).keys())
    groups: set[str] = set()
    for group_name, group_data in data.items():
        if group_name == "_meta" or not isinstance(group_data, dict):
            continue
        groups.add(group_name)
        hosts.update(group_data.get("hosts", []) or [])
    groups.discard("all")
    return hosts, groups


def validate_target(target: str, hosts: set[str], groups: set[str]) -> bool:
    parts = [part.strip() for part in target.split(",") if part.strip()]
    if not parts or any(part in {"all", "*", "ungrouped"} for part in parts):
        return False
    valid = hosts | groups
    return all(part in valid for part in parts)


def discover_tags(playbook: str, inventory: str) -> list[str]:
    result = run_command(
        ["ansible-playbook", "-i", inventory, playbook, "--list-tags"],
        capture=True,
    )
    if result.returncode != 0:
        print(result.stderr or result.stdout)
        raise RuntimeError("Could not list Playbook tags.")
    return parse_task_tags(result.stdout)


def parse_task_tags(output: str) -> list[str]:
    """Collect tags from every play in Ansible's list-tags output."""
    groups = re.findall(r"TASK TAGS:\s*\[([^]]*)\]", output)
    return sorted({tag.strip() for group in groups for tag in group.split(",") if tag.strip()})


def validate_pipeline() -> bool:
    print("\n========== VALIDATION PIPELINE ==========")
    result = run_command(["make", "validate"])
    if result.returncode != 0:
        print("\nValidation failed. No Ansible Playbook will be executed.")
        return False
    print("\nValidation passed.")
    return True


def ask_target(hosts: set[str], groups: set[str]) -> str | None:
    print("\nAvailable inventory groups:")
    print("  " + ", ".join(sorted(groups)))
    print("\nAvailable hosts (first 40):")
    host_list = sorted(hosts)
    print("  " + ", ".join(host_list[:40]))
    if len(host_list) > 40:
        print(f"  ... and {len(host_list) - 40} more")
    while True:
        target = input("Target host/group (comma-separated; 'all' is forbidden; 0 = cancel): ").strip()
        if target == "0":
            return None
        if validate_target(target, hosts, groups):
            return target
        print("Target is invalid or too broad. Enter exact host/group name(s) from this inventory.")


def run_selected_automation() -> None:
    playbooks = discover_playbooks()
    inventories = discover_inventories()
    playbook = choose("Choose Playbook", playbooks)
    if not playbook:
        return
    inventory = choose("Choose Inventory", inventories)
    if not inventory:
        return
    try:
        hosts, groups = inventory_targets(inventory)
        target = ask_target(hosts, groups)
        if not target:
            return
        task_listing = run_command(
            ["ansible-playbook", "-i", inventory, playbook, "--list-tasks"],
            capture=True,
        )
        if task_listing.returncode != 0:
            print(task_listing.stderr or task_listing.stdout)
            raise RuntimeError("Could not list Playbook tasks.")
        print("\nTasks in selected Playbook:")
        print(task_listing.stdout.strip() or "(No task listing returned.)")
        tags = discover_tags(playbook, inventory)
    except (RuntimeError, json.JSONDecodeError) as exc:
        print(f"Selection failed: {exc}")
        return

    tag: str | None = None
    if tags:
        tag_options = ["<ALL TAGS / WHOLE PLAYBOOK>"] + tags
        selected = choose("Choose Task Tag (Ansible runs all tasks carrying this tag)", tag_options)
        if selected is None:
            return
        if selected != "<ALL TAGS / WHOLE PLAYBOOK>":
            tag = selected
    else:
        print("This Playbook exposes no tags; the whole Playbook will be selected.")

    base = ["ansible-playbook", "-i", inventory, playbook, "--limit", target]
    if tag:
        base.extend(["--tags", tag])
    if Path(playbook).name == "network.yml":
        base.extend(["--extra-vars", f"target_hosts={target}"])

    print("\n========== EXECUTION REVIEW ==========")
    print(f"Playbook : {playbook}")
    print(f"Inventory: {inventory}")
    print(f"Target   : {target}")
    print(f"Tag      : {tag or '<all tasks>'}")
    print("\nFirst, Ansible will run in CHECK MODE only.")
    check_command = base + ["--check", "--diff"]
    print("$ " + shlex.join(check_command))
    check = run_command(check_command)
    if check.returncode != 0:
        print("Check-mode run failed. No real execution will be started.")
        return

    if inventory.startswith("inventories/production/"):
        confirmation = input("Production target. Type APPLY-PRODUCTION to continue: ").strip()
        if confirmation != "APPLY-PRODUCTION":
            print("Production execution cancelled.")
            return
    else:
        confirmation = input("Apply these changes for real? Type APPLY to continue: ").strip()
        if confirmation != "APPLY":
            print("Execution cancelled; check-mode completed only.")
            return

    apply_command = base + ["--diff"]
    print("\n========== APPLY ==========")
    print("$ " + shlex.join(apply_command))
    applied = run_command(apply_command)
    if applied.returncode == 0:
        print("Ansible execution completed successfully.")
    else:
        print(f"Ansible execution failed with exit code {applied.returncode}.")


def process_pipeline(changed: Iterable[Path]) -> None:
    unique = sorted({str(p) for p in changed})
    print("\n\n========================================")
    print("Repository change detected:")
    for path in unique[:30]:
        print(f"  - {path}")
    if len(unique) > 30:
        print(f"  ... and {len(unique) - 30} more files")
    if validate_pipeline():
        run_selected_automation()


def watch_repository(debounce: float) -> None:
    try:
        from watchdog.events import FileSystemEventHandler
        from watchdog.observers import Observer
    except ImportError:
        print("Missing watchdog. Install it with: python3 -m pip install -r requirements-dev.txt", file=sys.stderr)
        raise SystemExit(2)

    events: queue.Queue[Path] = queue.Queue()

    class Handler(FileSystemEventHandler):
        def on_any_event(self, event):  # type: ignore[no-untyped-def]
            if event.event_type not in {"created", "modified", "deleted", "moved"}:
                return
            if getattr(event, "is_directory", False):
                return
            source = Path(event.src_path)
            if not should_ignore(source):
                events.put(source)
            destination = getattr(event, "dest_path", None)
            if destination:
                dest = Path(destination)
                if not should_ignore(dest):
                    events.put(dest)

    observer = Observer()
    observer.schedule(Handler(), str(ROOT), recursive=True)
    observer.start()
    print(f"Watching {ROOT} for file changes. Press Ctrl+C to stop.")
    try:
        while True:
            first = events.get()
            batch = {first}
            time.sleep(debounce)
            while True:
                try:
                    batch.add(events.get_nowait())
                except queue.Empty:
                    break
            process_pipeline(batch)
    except KeyboardInterrupt:
        print("\nRunner stopped.")
    finally:
        observer.stop()
        observer.join()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--once", action="store_true", help="Run validation and interactive selection once.")
    parser.add_argument("--watch", action="store_true", help="Watch all non-ignored project files (default).")
    parser.add_argument("--debounce", type=float, default=1.5, help="Quiet period after file changes (seconds).")
    args = parser.parse_args()
    if args.once:
        if validate_pipeline():
            run_selected_automation()
        return 0
    watch_repository(max(0.2, args.debounce))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
