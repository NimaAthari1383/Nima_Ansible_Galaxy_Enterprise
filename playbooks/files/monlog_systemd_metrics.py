#!/usr/bin/env python3
"""Export systemd service unit state through node_exporter's textfile collector."""

from __future__ import annotations

import json
import os
import subprocess
import tempfile
from pathlib import Path


OUTPUT = Path("/opt/services/prometheus-stack-work/node-exporter/textfile/systemd_services.prom")


def main() -> None:
    result = subprocess.run(
        [
            "systemctl",
            "list-units",
            "--all",
            "--no-legend",
            "--no-pager",
            "--plain",
        ],
        check=True,
        capture_output=True,
        text=True,
    )
    states: list[tuple[str, str]] = []
    for line in result.stdout.splitlines():
        fields = line.split(None, 4)
        if len(fields) >= 4 and "." in fields[0]:
            states.append((fields[0], fields[2]))

    failed = sum(state == "failed" for _, state in states)
    lines = [
        "# HELP monlog_systemd_unit_state Current systemd unit active state (one-hot).",
        "# TYPE monlog_systemd_unit_state gauge",
    ]
    for unit, state in states:
        lines.append(
            f"monlog_systemd_unit_state{{unit={json.dumps(unit)},state={json.dumps(state)}}} 1"
        )
    lines.extend(
        [
            "# HELP monlog_systemd_failed_units Number of failed systemd units.",
            "# TYPE monlog_systemd_failed_units gauge",
            f"monlog_systemd_failed_units {failed}",
        ]
    )

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    fd, temp_name = tempfile.mkstemp(prefix=".systemd_services.", dir=OUTPUT.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            handle.write("\n".join(lines) + "\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.chmod(temp_name, 0o644)
        os.replace(temp_name, OUTPUT)
    finally:
        if os.path.exists(temp_name):
            os.unlink(temp_name)


if __name__ == "__main__":
    main()
