#!/usr/bin/env python3
"""Generate a short-lived-in-process MinIO Prometheus bearer token."""

import json
import re
import subprocess

with open("/opt/services/host-monitoring/secrets/minio-prometheus-accesskey.json", encoding="utf-8") as handle:
    credentials = json.load(handle)

command = [
    "docker", "exec",
    "-e", f"PROM_KEY={credentials['access_key']}",
    "-e", f"PROM_SECRET={credentials['secret_key']}",
    "minio-repo-srv-1", "sh", "-ec",
    """config_dir=$(mktemp -d /tmp/mc-prometheus-token-ansible.XXXXXX)
trap 'rm -rf -- "$config_dir"' EXIT
mc alias set --config-dir "$config_dir" minio-monitor http://127.0.0.1:9000 "$PROM_KEY" "$PROM_SECRET" >/dev/null
mc admin prometheus generate --config-dir "$config_dir" minio-monitor cluster --api-version v2""",
]
generated = subprocess.check_output(command, text=True, stderr=subprocess.DEVNULL)
match = re.search(r"(?m)^\s*bearer_token:\s*['\"]?([^\s'\"]+)", generated)
if not match:
    raise SystemExit("MinIO did not generate a Prometheus bearer token")
print(match.group(1))
