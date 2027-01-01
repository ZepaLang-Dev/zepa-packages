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
GENERATED = "2027-01-02T00:00:00Z"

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

    {"name": "text", "version": "0.1.0", "description": "Text helpers: pad, repeat, reverse, truncate, title, case conversion, wrap.", "keywords": ["text", "string"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "collections", "version": "0.1.0", "description": "List/map/set helpers: sort, unique, chunk, zip, pick/omit, set operations.", "keywords": ["collections", "list", "map", "set"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "math", "version": "0.1.0", "description": "Integer math: clamp, gcd/lcm, pow, prime, factorial, percent permille.", "keywords": ["math", "numbers"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "stats", "version": "0.1.0", "description": "Statistics over integer lists: mean, median, mode, variance, percentile.", "keywords": ["stats", "statistics", "data"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "encoding", "version": "0.1.0", "description": "Encoding/hash helpers: hex, base64url, SHA-256, HMAC, deterministic UUID.", "keywords": ["encoding", "hex", "base64", "hash", "uuid"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "ini", "version": "0.1.0", "description": "INI config text parse/encode: sections, key=value, comments.", "keywords": ["ini", "config"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "template", "version": "0.1.0", "description": "Tiny {{key}} template render + HTML escaping. No code execution.", "keywords": ["template", "html"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "glob", "version": "0.1.0", "description": "Glob matching: * ? and character-free patterns, match_any.", "keywords": ["glob", "pattern", "path"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "mime", "version": "0.1.0", "description": "MIME type by file extension + category checks. Text only.", "keywords": ["mime", "http", "file"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "toml", "version": "0.1.0", "description": "TOML subset parse/encode: sections, strings, integers, booleans, string lists.", "keywords": ["toml", "config"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "yaml", "version": "0.1.0", "description": "YAML subset parse/encode: nested maps by indent, lists, scalars.", "keywords": ["yaml", "config"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "xml", "version": "0.1.0", "description": "XML subset: escape, element builder, simple parse to maps.", "keywords": ["xml", "data"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "html", "version": "0.1.0", "description": "HTML helpers: escape, builders, strip tags.", "keywords": ["html", "web"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "diff", "version": "0.1.0", "description": "Line diff (LCS): unified-style output and similarity permille.", "keywords": ["diff", "text"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "pagination", "version": "0.1.0", "description": "Pagination: page slice, meta, page window.", "keywords": ["pagination", "web"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "cache", "version": "0.1.0", "description": "LRU cache as pure data: get/put/evict, capacity bound.", "keywords": ["cache", "data"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "queue", "version": "0.1.0", "description": "Queue and stack as pure data.", "keywords": ["queue", "stack", "data"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "retry", "version": "0.1.0", "description": "Retry backoff schedules: exponential, capped, deterministic jitter.", "keywords": ["retry", "resilience"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "geo", "version": "0.1.0", "description": "Geo helpers in microdegrees: distance approx, bbox, midpoint.", "keywords": ["geo", "maps"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "phone", "version": "0.1.0", "description": "Myanmar phone normalize/format/operator prefix, international form.", "keywords": ["phone", "myanmar"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "i18n", "version": "0.1.0", "description": "i18n helpers: message format, plural rules EN/MM, number grouping.", "keywords": ["i18n", "locale"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "units", "version": "0.1.0", "description": "Units: bytes/duration/length format+parse, temperature permille.", "keywords": ["units", "format"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "slug", "version": "0.1.0", "description": "Slugify, slug check, unique slug.", "keywords": ["slug", "text", "web"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "password", "version": "0.1.0", "description": "Password strength and policy checks. Generation needs CSPRNG (not included).", "keywords": ["password", "auth", "security"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "cookies", "version": "0.1.0", "description": "Cookie header parse/build and Set-Cookie builder.", "keywords": ["cookies", "http", "web"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "headers", "version": "0.1.0", "description": "HTTP headers: case-insensitive map, parse/encode text block.", "keywords": ["headers", "http"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "router", "version": "0.1.0", "description": "Path router: /users/:id pattern match and path building.", "keywords": ["router", "web"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "cron", "version": "0.1.0", "description": "Cron expression parse/match/next minute (5 fields).", "keywords": ["cron", "schedule"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "cli", "version": "0.1.0", "description": "CLI argument parsing over a list: flags, values, positionals, help.", "keywords": ["cli", "args"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "terminal", "version": "0.1.0", "description": "Terminal ANSI colors/styles, strip, visible width pad.", "keywords": ["terminal", "cli"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "ai", "version": "0.1.0", "description": "AI helpers: token estimate, text chunking, chat messages, embedding cosine/top-k (integer permille).", "keywords": ["ai", "llm", "embeddings", "prompt"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "ml", "version": "0.1.0", "description": "Machine-learning metrics: accuracy/precision/recall/F1 permille, confusion, split, normalize.", "keywords": ["ml", "machine-learning", "metrics", "data"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "nlp", "version": "0.1.0", "description": "NLP helpers: tokenize, word frequency, top words, stopwords, simple sentiment.", "keywords": ["nlp", "text", "sentiment"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "seo", "version": "0.1.0", "description": "Web SEO helpers: meta/OpenGraph tags, robots.txt, sitemap.xml, slug.", "keywords": ["seo", "web", "meta", "sitemap"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "webhook", "version": "0.1.0", "description": "Webhook helpers: HMAC-SHA256 sign/verify payloads, event envelope.", "keywords": ["webhook", "web", "hmac", "events"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "android", "version": "0.1.0", "description": "Android helpers: dp/px, version code, permission names, deep links, FCM payload.", "keywords": ["android", "mobile", "fcm", "deep-link"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "iot", "version": "0.1.0", "description": "IoT helpers: temperature x10, sensor ranges/alerts, telemetry, battery percent.", "keywords": ["iot", "sensor", "telemetry", "embedded"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "mqtt", "version": "0.1.0", "description": "MQTT helpers: topic build/validate, +/# wildcard match, QoS, message envelope.", "keywords": ["mqtt", "iot", "messaging"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "geojson", "version": "0.1.0", "description": "GeoJSON helpers: scaled-integer points/features/collections, bbox, validation.", "keywords": ["geojson", "geo", "maps", "web"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "web", "version": "0.3.0", "description": "Zepa Web framework core: Shape/Action/Screen, routing, ORM/migrations, admin, argon2id auth/session/CSRF, templates, forms, Inertia. Requires Zepa v2.15+.", "keywords": ["web", "framework", "orm", "admin", "auth", "spa", "inertia"], "permissions": ["crypto"], "zepa": ">=2.15.0"},
    {"name": "mongodb", "version": "0.1.0", "description": "MongoDB pure builders: connection URI, filter/update documents, aggregation pipeline, index spec, BSON-ish JSON. No driver yet.", "keywords": ["mongodb", "database"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "mysql", "version": "0.1.0", "description": "MySQL dialect SQL builder: DSN, placeholders, quoting, DDL, upsert. No driver yet.", "keywords": ["mysql", "database"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "orm", "version": "0.1.0", "description": "Pure SQL builder: models, relations, querysets, additive migrations; ? binds only.", "keywords": ["orm", "database"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "postgres", "version": "0.1.0", "description": "PostgreSQL dialect SQL builder: DSN, placeholders, quoting, DDL, upsert. No driver yet.", "keywords": ["postgres", "database"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "redis", "version": "0.1.0", "description": "Redis RESP2 protocol encode/decode and command builders. No TCP builtin yet: pure text, no socket.", "keywords": ["redis", "database"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "rag", "version": "0.1.0", "description": "RAG helpers: document chunking with ids, keyword retrieval scoring (permille), cited context building.", "keywords": ["rag", "ai", "retrieval", "llm"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "prompt", "version": "0.1.0", "description": "Prompt helpers: strict {{var}} templates, few-shot/chat building, message budget trimming.", "keywords": ["prompt", "ai", "llm", "template"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "dataset", "version": "0.1.0", "description": "Dataset helpers: schema validation, deterministic split, dedupe, JSONL encode/decode, label counts.", "keywords": ["dataset", "data", "ml", "jsonl"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "rest", "version": "0.1.0", "description": "REST helpers: resource route table, status text, error envelope, content negotiation, pagination links.", "keywords": ["rest", "api", "http", "web"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "cors", "version": "0.1.0", "description": "CORS helpers: origin policy check, response headers, preflight validation. Fail-closed by default.", "keywords": ["cors", "http", "web", "security"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "rss", "version": "0.1.0", "description": "RSS/Atom helpers: feed and item XML building with escaping, item counting and title extraction.", "keywords": ["rss", "atom", "feed", "xml"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "openapi", "version": "0.1.0", "description": "OpenAPI helpers: 3.1 spec skeleton, path/operation building, required-field validation, JSON output.", "keywords": ["openapi", "api", "rest", "docs"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "ios", "version": "0.1.0", "description": "iOS helpers: bundle id and version checks, Info.plist building, universal links, APNs payload.", "keywords": ["ios", "apple", "mobile", "apns"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "push", "version": "0.1.0", "description": "Push helpers: FCM/APNs/WebPush payload builders and token validation. Sending needs a network driver.", "keywords": ["push", "fcm", "apns", "notifications"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "qr", "version": "0.1.0", "description": "QR payload helpers: Wi-Fi/vCard/URL/SMS/email/geo payload text and capacity estimate. Matrix rendering not included.", "keywords": ["qr", "payload", "wifi", "vcard"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "modbus", "version": "0.1.0", "description": "Modbus helpers: CRC16, RTU read-frame building/parsing over byte lists, register decoding.", "keywords": ["modbus", "iot", "industrial", "crc"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "nmea", "version": "0.1.0", "description": "NMEA helpers: sentence checksum build/verify, field parsing, GGA/RMC position to microdegrees.", "keywords": ["nmea", "gps", "iot", "marine"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "ble", "version": "0.1.0", "description": "BLE helpers: advertising AD structure encode/parse as hex, UUID validation, service data.", "keywords": ["ble", "bluetooth", "iot", "embedded"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "ota", "version": "0.1.0", "description": "OTA helpers: update manifest validation, version compare, chunk plan, SHA-256 verify, rollback decision.", "keywords": ["ota", "iot", "update", "firmware"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "auth", "version": "0.2.0", "description": "Auth helpers: argon2id password hashing with legacy verify-and-upgrade, password policy, session tokens/ids, RBAC checks, lockout. Requires Zepa v2.15+.", "keywords": ["auth", "security", "session", "rbac", "argon2id"], "permissions": ["crypto"], "zepa": ">=2.15.0"},
    {"name": "oauth", "version": "0.1.0", "description": "OAuth helpers: authorization URL, PKCE verifier/challenge (S256), state check, token response parsing.", "keywords": ["oauth", "auth", "pkce", "security"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "s3", "version": "0.1.0", "description": "S3 helpers: bucket/key validation, URL building, key encoding, multipart part plan, ETag compare.", "keywords": ["s3", "storage", "aws", "cloud"], "permissions": [], "zepa": ">=2.13.0"},
    {"name": "faker", "version": "0.1.0", "description": "Faker helpers: deterministic seeded fake names (incl. Myanmar), email, city, company, uuid, numbers.", "keywords": ["faker", "testing", "data", "seed"], "permissions": [], "zepa": ">=2.13.0"},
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
