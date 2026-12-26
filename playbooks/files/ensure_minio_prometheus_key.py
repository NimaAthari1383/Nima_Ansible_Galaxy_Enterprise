#!/usr/bin/env python3
"""Persist a MinIO access key with only the admin:Prometheus permission."""

import json
import os
import subprocess
import sys
import tempfile


destination = sys.argv[1]
if os.path.isfile(destination) and os.path.getsize(destination) > 0:
    with open(destination, encoding="utf-8") as handle:
        existing = json.load(handle)
    if existing.get("access_key") and existing.get("secret_key"):
        print("exists")
        raise SystemExit(0)
    raise SystemExit("Existing MinIO Prometheus key file is invalid")

raw_environment = subprocess.check_output(
    ["docker", "exec", "minio-repo-srv-1", "cat", "/proc/1/environ"]
)
environment = {
    item.split(b"=", 1)[0]: item.split(b"=", 1)[1]
    for item in raw_environment.split(b"\0")
    if b"=" in item
}
root_user = environment.get(b"MINIO_ROOT_USER")
root_password = environment.get(b"MINIO_ROOT_PASSWORD")
if not root_user or not root_password:
    raise SystemExit("MinIO process credentials are unavailable")

container_script = r"""
set -eu
IFS= read -r root_user
IFS= read -r root_password
config_dir=$(mktemp -d /tmp/mc-prometheus-ansible.XXXXXX)
policy=$(mktemp /tmp/minio-prometheus-policy-ansible.XXXXXX)
trap 'rm -rf -- "$config_dir"; rm -f -- "$policy"' EXIT
mc alias set --config-dir "$config_dir" minio-admin http://127.0.0.1:9000 \
  "$root_user" "$root_password" >/dev/null
printf '%s\n' '{"Version":"2012-10-17","Statement":[{"Effect":"Allow","Action":["admin:Prometheus"]}]}' > "$policy"
mc admin accesskey create --config-dir "$config_dir" minio-admin/ \
  --name repo-prometheus-scrape --description 'Prometheus metrics only' \
  --policy "$policy" --json
"""
try:
    raw_result = subprocess.check_output(
        ["docker", "exec", "-i", "minio-repo-srv-1", "sh", "-ec", container_script],
        input=root_user + b"\n" + root_password + b"\n",
        stderr=subprocess.DEVNULL,
    )
except subprocess.CalledProcessError as error:
    raise SystemExit("MinIO rejected the metrics access-key request") from error

result = json.loads(raw_result)
access_key = result.get("accessKey") or result.get("AccessKey")
secret_key = result.get("secretKey") or result.get("SecretKey")
if not access_key or not secret_key:
    raise SystemExit("MinIO did not return an access key pair")

directory = os.path.dirname(destination)
os.makedirs(directory, mode=0o700, exist_ok=True)
fd, temporary = tempfile.mkstemp(prefix=".minio-prometheus-", dir=directory)
try:
    os.fchmod(fd, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as handle:
        json.dump({"access_key": access_key, "secret_key": secret_key}, handle)
        handle.write("\n")
    os.replace(temporary, destination)
finally:
    if os.path.exists(temporary):
        os.unlink(temporary)
print("created")
