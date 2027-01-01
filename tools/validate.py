#!/usr/bin/env python3
"""Validate the static registry tree. Stdlib only, no network.

Checks: index shape the Zepa client parses (name/version/source/
bare-hex checksum/yanked/dependencies), duplicates, sort order,
artifact + metadata checksums, deterministic tar shape, manifest
name/version/sections, template index shape, and a conservative
permission scan of package .zp sources vs declared permissions.
"""
import hashlib
import json
import re
import sys
import tarfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAME_RE = re.compile(r"^[a-z][a-z0-9-]*$")
CHECKSUM_RE = re.compile(r"^[0-9a-f]{64}$")
ALLOWED_SECTIONS = {
    "package",
    "dependencies",
    "permissions",
    "module",
    "web",
    "frontend",
    "database",
}

# Capability builtins by permission. Conservative: a name appearing
# as a call in package source requires the permission declared.
# Mirror of PUBLISH_CAPABILITY_BUILTINS in the runtime
# (native/src/project.rs): keep the two tables identical, or
# publish and registry validation disagree about a package.
# tcp_* ride under network (raw sockets, incl. tcp_open handles);
# password_*/random_bytes + binary auth helpers (sha256_b64,
# hmac_sha256_b64, pbkdf2_hmac_sha256_b64, sha1_b64, xor_bytes_b64
# for SCRAM/MySQL drivers) under the new crypto permission
# (CPU/memory hashing surface + CSPRNG entropy, denied in
# untrusted mode at runtime). ONE crypto entry: the runtime
# publish table must not split it (argon vs SCRAM batches). The
# crypto permission only exists once the runtime manifest
# parser + index schema accept it - land those together with
# this table, before any package declares crypto.
CAPABILITY_BUILTINS = {
    "env": ["env", "has_env", "env_get", "config_dir", "config_path"],
    "network": ["http_get", "http_request", "http_serve_once", "web_serve", "http_serve", "http_serve_options", "tcp_exchange", "tcp_exchange_b64", "tcp_open", "tcp_send", "tcp_send_b64", "tcp_recv", "tcp_recv_b64", "tcp_close"],
    "filesystem:read": ["read_text", "exists", "file_metadata", "list_dir"],
    "filesystem:write": ["write_text", "append_text", "delete_file", "make_dir", "db_open", "db_exec", "db_query", "db_close"],
    "process": ["run_command", "spawn_process"],
    "stdio": ["stdin_read_line", "stdin_read_exact", "stdout_write", "stdout_flush"],
    "crypto": ["password_hash", "password_verify", "password_needs_rehash", "random_bytes", "sha256_b64", "hmac_sha256_b64", "pbkdf2_hmac_sha256_b64", "sha1_b64", "xor_bytes_b64"],
}

errors = []


def fail(message):
    errors.append(message)


def load_json(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as error:  # noqa: BLE001 - report and continue
        fail(f"{path.relative_to(ROOT)}: invalid JSON: {error}")
        return None


def check_index():
    index = load_json(ROOT / "index.json")
    if index is None:
        return
    if index.get("schema") != 1:
        fail("index.json: schema must be 1")
    packages = index.get("packages")
    if not isinstance(packages, list) or not packages:
        fail("index.json: packages must be a non-empty array")
        return
    keys = [(p.get("name"), p.get("version")) for p in packages]
    if keys != sorted(keys):
        fail("index.json: packages must be sorted by name, version")
    if len(set(keys)) != len(keys):
        fail("index.json: duplicate name+version")
    for entry in packages:
        check_entry(entry)
    digest_file = ROOT / "index.json.sha256"
    if not digest_file.is_file():
        fail("index.json.sha256 missing")
    else:
        expected = hashlib.sha256((ROOT / "index.json").read_bytes()).hexdigest()
        recorded = digest_file.read_text().split()[0]
        if recorded != expected:
            fail("index.json.sha256 does not match index.json")


def check_entry(entry):
    name, version = entry.get("name"), entry.get("version")
    label = f"{name} {version}"
    if not isinstance(name, str) or not NAME_RE.match(name) or not 2 <= len(name) <= 64:
        fail(f"{label}: invalid package name")
        return
    for field in ("version", "source", "checksum"):
        if not isinstance(entry.get(field), str) or not entry[field].strip():
            fail(f"{label}: {field} must be a non-empty string")
    if not CHECKSUM_RE.match(str(entry.get("checksum", ""))):
        fail(f"{label}: checksum must be bare lowercase sha256 hex (no prefix)")
    if not isinstance(entry.get("yanked"), bool):
        fail(f"{label}: yanked must be a boolean")
    if not isinstance(entry.get("dependencies"), dict):
        fail(f"{label}: dependencies must be an object")
    if not str(entry.get("source", "")).startswith("https://"):
        fail(f"{label}: source must be https")

    version_dir = ROOT / "packages" / name / str(version)
    artifact = version_dir / f"{name}-{version}.pkg"
    if not artifact.is_file():
        fail(f"{label}: artifact missing: {artifact.relative_to(ROOT)}")
        return
    data = artifact.read_bytes()
    if hashlib.sha256(data).hexdigest() != entry["checksum"]:
        fail(f"{label}: artifact checksum does not match index")
    check_tar(label, artifact, name, version)

    metadata = load_json(version_dir / "metadata.json")
    if metadata is not None:
        for field in ("name", "version", "checksum", "source", "permissions"):
            if metadata.get(field) != entry.get(field):
                fail(f"{label}: metadata {field} differs from index")
    check_manifest(name, version)
    check_permissions(name, entry.get("permissions", []))


def check_tar(label, artifact, name, version):
    try:
        with tarfile.open(artifact, "r") as tar:
            members = tar.getmembers()
    except Exception as error:  # noqa: BLE001
        fail(f"{label}: .pkg is not a readable tar: {error}")
        return
    names = [m.name for m in members]
    if names != sorted(names):
        fail(f"{label}: .pkg entries must be sorted")
    for member in members:
        if not member.name.startswith(f"{name}-{version}/"):
            fail(f"{label}: .pkg entry outside top folder: {member.name}")
        if member.mtime != 0 or member.uid != 0 or member.gid != 0:
            fail(f"{label}: .pkg entry not deterministic: {member.name}")
        if member.issym() or member.islnk():
            fail(f"{label}: .pkg must not contain links: {member.name}")
        if ".." in Path(member.name).parts:
            fail(f"{label}: .pkg entry escapes: {member.name}")


def check_manifest(name, version):
    manifest = ROOT / "packages" / name / "zepa.toml"
    if not manifest.is_file():
        fail(f"{name}: zepa.toml missing")
        return
    text = manifest.read_text(encoding="utf-8")
    for section in re.findall(r"^\[([^\]]+)\]", text, re.M):
        if section not in ALLOWED_SECTIONS:
            fail(f"{name}: zepa.toml section [{section}] is rejected by the CLI")
    if f'name = "{name}"' not in text:
        fail(f"{name}: zepa.toml name mismatch")
    if f'version = "{version}"' not in text:
        fail(f"{name}: zepa.toml version mismatch")


def check_permissions(name, declared):
    source = ROOT / "packages" / name / "src" / "main.zp"
    if not source.is_file():
        fail(f"{name}: src/main.zp missing")
        return
    code = "\n".join(
        line.split("#", 1)[0] for line in source.read_text(encoding="utf-8").splitlines()
    )
    for permission, builtins in CAPABILITY_BUILTINS.items():
        for builtin in builtins:
            if re.search(rf"\b{re.escape(builtin)}\s*\(", code):
                if permission not in declared:
                    fail(f"{name}: uses {builtin} but permission {permission} not declared")


def check_templates():
    index = load_json(ROOT / "templates" / "index.json")
    if index is None:
        return
    if index.get("schema") != 1:
        fail("templates/index.json: schema must be 1")
    templates = index.get("templates")
    if not isinstance(templates, list) or not templates:
        fail("templates/index.json: templates must be a non-empty array")
        return
    names = [t.get("name") for t in templates]
    if names != sorted(names) or len(set(names)) != len(names):
        fail("templates/index.json: names must be sorted and unique")
    for template in templates:
        if not NAME_RE.match(str(template.get("name", ""))):
            fail(f"templates: invalid name {template.get('name')}")
        if template.get("kind") != "template":
            fail(f"templates: {template.get('name')} kind must be template")


def main():
    check_index()
    check_templates()
    if errors:
        print("\n".join(f"ERROR: {e}" for e in errors), file=sys.stderr)
        return 1
    print("registry validation ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
