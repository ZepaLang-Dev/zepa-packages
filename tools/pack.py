#!/usr/bin/env python3
"""Deterministic .pkg builder for the Zepa static registry.

A .pkg is an uncompressed ustar tar: entries sorted, mtime/uid/gid
zeroed, mode 0644, one top folder <name>-<version>/. Same source
bytes always produce the same .pkg bytes and SHA-256.

Usage:
  python3 tools/pack.py           # rebuild artifacts, metadata, index
  python3 tools/pack.py --check   # verify committed bytes match source
"""
import hashlib
import io
import json
import sys
import tarfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE_URL = "https://zepalang-dev.github.io/zepa-packages"
GENERATED = "2026-12-26T00:00:00Z"

# Publish spec. Bump GENERATED and version here on each release;
# versions are immutable once published.
PACKAGES = [
    {
        "name": "json",
        "version": "0.1.0",
        "description": "JSON helpers: safe decode, dotted path lookup, merge, pretty print.",
        "keywords": ["json", "serialization"],
        "permissions": [],
    },
    {
        "name": "log",
        "version": "0.1.0",
        "description": "Leveled structured logging in text and JSON lines, no permissions.",
        "keywords": ["logging"],
        "permissions": [],
    },
    {
        "name": "jwt",
        "version": "0.1.0",
        "description": "JWT HS256 sign and verify over guest crypto builtins, fail-closed.",
        "keywords": ["jwt", "auth", "crypto"],
        "permissions": [],
        "zepa": ">=2.13.0",
    },
    {
        "name": "sqlite",
        "version": "0.1.0",
        "description": "SQLite helpers over guest db_* builtins: open, exec, query, transactions.",
        "keywords": ["sqlite", "database"],
        "permissions": ["filesystem:write"],
        "zepa": ">=2.13.0",
    },
    {
        "name": "test",
        "version": "0.1.0",
        "description": "Assertion helpers and a small case runner for Zepa tests.",
        "keywords": ["testing"],
        "permissions": [],
    },
    {
        "name": "csv",
        "version": "0.1.0",
        "description": "RFC 4180 CSV parse/write, header maps, quoted cells. Text in, rows out.",
        "keywords": ["csv", "data"],
        "permissions": [],
        "zepa": ">=2.13.0",
    },
    {
        "name": "datetime",
        "version": "0.1.0",
        "description": "UTC date/time: ISO-8601 parse/format, civil parts, add/diff, durations.",
        "keywords": ["datetime", "time", "iso8601"],
        "permissions": [],
        "zepa": ">=2.13.0",
    },
    {
        "name": "env",
        "version": "0.1.0",
        "description": "Typed environment config: require, int/bool/list getters, .env text parse.",
        "keywords": ["env", "config"],
        "permissions": ["env"],
        "zepa": ">=2.13.0",
    },
    {
        "name": "http",
        "version": "0.1.0",
        "description": "HTTP client helpers over http_request: get/post/JSON, query strings.",
        "keywords": ["http", "client", "network"],
        "permissions": ["network"],
        "zepa": ">=2.13.0",
    },
    {
        "name": "markdown",
        "version": "0.1.0",
        "description": "Markdown builders with escaping, headings/links extraction, safe HTML subset render.",
        "keywords": ["markdown", "html", "text"],
        "permissions": [],
        "zepa": ">=2.13.0",
    },
    {
        "name": "semver",
        "version": "0.1.0",
        "description": "Semantic Versioning parse, compare, bump, and CLI-style requirements.",
        "keywords": ["semver", "versioning"],
        "permissions": [],
        "zepa": ">=2.13.0",
    },
    {
        "name": "url",
        "version": "0.1.0",
        "description": "URL parse/build, query strings, origin. Text in, parts out, no network.",
        "keywords": ["url", "query", "web"],
        "permissions": [],
        "zepa": ">=2.13.0",
    },
    {
        "name": "validate",
        "version": "0.1.0",
        "description": "Input checks: email, URL, Myanmar mobile, slug, UUID, IPv4, required fields.",
        "keywords": ["validation", "forms", "input"],
        "permissions": [],
        "zepa": ">=2.13.0",
    },
    {
        "name": "path",
        "version": "0.1.0",
        "description": "Path text helpers: join, basename, dirname, extension, normalize. No filesystem access.",
        "keywords": ["path", "filesystem"],
        "permissions": [],
        "zepa": ">=2.13.0",
    },
    {
        "name": "money",
        "version": "0.1.0",
        "description": "Money in minor units: parse, grouped format, add/subtract, split.",
        "keywords": ["money", "currency"],
        "permissions": [],
        "zepa": ">=2.13.0",
    },
    {
        "name": "color",
        "version": "0.1.0",
        "description": "Hex/RGB color helpers: parse, format, mix, lighten/darken, luminance.",
        "keywords": ["color", "ui"],
        "permissions": [],
        "zepa": ">=2.13.0",
    },

]

PACKAGE_FILES = [
    "LICENSE",
    "README.md",
    "README_MM.md",
    "src/main.zp",
    "tests/main_test.zp",
    "zepa.toml",
]


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def build_pkg(name: str, version: str) -> tuple[bytes, list[dict]]:
    source_dir = ROOT / "packages" / name
    buffer = io.BytesIO()
    files = []
    with tarfile.open(fileobj=buffer, mode="w", format=tarfile.USTAR_FORMAT) as tar:
        for rel in sorted(PACKAGE_FILES):
            data = (source_dir / rel).read_bytes()
            info = tarfile.TarInfo(f"{name}-{version}/{rel}")
            info.size = len(data)
            info.mtime = 0
            info.uid = 0
            info.gid = 0
            info.uname = ""
            info.gname = ""
            info.mode = 0o644
            tar.addfile(info, io.BytesIO(data))
            files.append({"path": rel, "sha256": sha256(data), "size": len(data)})
    return buffer.getvalue(), files


def entry_for(spec: dict, checksum: str) -> dict:
    name, version = spec["name"], spec["version"]
    return {
        "name": name,
        "version": version,
        "checksum": checksum,
        "source": f"{BASE_URL}/packages/{name}/{version}/{name}-{version}.pkg",
        "yanked": False,
        "dependencies": {},
        "permissions": spec["permissions"],
        "description": spec["description"],
        "license": "MIT",
        "repository": "https://github.com/ZepaLang-Dev/zepa-packages",
        "keywords": spec["keywords"],
        "zepa": spec.get("zepa", ">=2.12.0"),
        "official": True,
        "kind": "library",
    }


def dump(obj) -> bytes:
    return (json.dumps(obj, indent=2, sort_keys=True, ensure_ascii=False) + "\n").encode()


def main() -> int:
    check = "--check" in sys.argv[1:]
    entries = []
    problems = []
    for spec in sorted(PACKAGES, key=lambda p: (p["name"], p["version"])):
        name, version = spec["name"], spec["version"]
        pkg_bytes, files = build_pkg(name, version)
        checksum = sha256(pkg_bytes)
        entry = entry_for(spec, checksum)
        entries.append(entry)
        version_dir = ROOT / "packages" / name / version
        metadata = dict(entry)
        metadata["artifact"] = f"{name}-{version}.pkg"
        metadata["format"] = "ustar-tar-v1"
        metadata["files"] = files
        outputs = {
            version_dir / f"{name}-{version}.pkg": pkg_bytes,
            version_dir / "metadata.json": dump(metadata),
        }
        for path, data in outputs.items():
            if check:
                if not path.is_file() or path.read_bytes() != data:
                    problems.append(f"stale or missing: {path.relative_to(ROOT)}")
            else:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(data)
        print(f"{name} {version} sha256:{checksum}")
    index = {"schema": 1, "generated": GENERATED, "packages": entries}
    index_bytes = dump(index)
    outputs = {
        ROOT / "index.json": index_bytes,
        ROOT / "index.json.sha256": f"{sha256(index_bytes)}  index.json\n".encode(),
    }
    for path, data in outputs.items():
        if check:
            if not path.is_file() or path.read_bytes() != data:
                problems.append(f"stale or missing: {path.relative_to(ROOT)}")
        else:
            path.write_bytes(data)
    if problems:
        print("\n".join(problems), file=sys.stderr)
        return 1
    print("check ok" if check else "packed ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
