#!/usr/bin/env python3
"""Validate marketplace entries against their plugin manifests."""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MARKETPLACE_PATH = ROOT / ".claude-plugin" / "marketplace.json"
MATCHED_FIELDS = ("name", "version", "description", "author")


def fail(message):
    raise ValueError(message)


def load_json(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        fail(f"{path.relative_to(ROOT)}: {error}")


def resolve_plugin_source(source):
    if not isinstance(source, str) or not source.startswith("./"):
        fail(f"plugin source must start with ./: {source!r}")

    plugin_dir = (ROOT / source).resolve()
    if not plugin_dir.is_relative_to(ROOT):
        fail(f"plugin source escapes repository: {source}")
    if not plugin_dir.is_dir():
        fail(f"plugin source does not exist: {source}")
    return plugin_dir


def validate_plugin(entry, seen_names):
    if not isinstance(entry, dict):
        fail("each marketplace plugin must be an object")

    name = entry.get("name")
    if not isinstance(name, str) or not name:
        fail("each marketplace plugin requires a name")
    if name in seen_names:
        fail(f"duplicate marketplace plugin: {name}")
    seen_names.add(name)

    plugin_dir = resolve_plugin_source(entry.get("source"))
    manifest_path = plugin_dir / ".claude-plugin" / "plugin.json"
    manifest = load_json(manifest_path)
    if not isinstance(manifest, dict):
        fail(f"{name}: plugin.json must contain an object")

    for field in MATCHED_FIELDS:
        if entry.get(field) != manifest.get(field):
            fail(f"{name}: marketplace {field} differs from plugin.json")

    skills = list((plugin_dir / "skills").glob("*/SKILL.md"))
    if not skills:
        fail(f"{name}: no skill entrypoint found")


def main():
    marketplace = load_json(MARKETPLACE_PATH)
    if not isinstance(marketplace, dict):
        fail("marketplace.json must contain an object")
    plugins = marketplace.get("plugins")
    if not isinstance(plugins, list) or not plugins:
        fail("marketplace plugins must be a non-empty list")

    seen_names = set()
    for plugin in plugins:
        validate_plugin(plugin, seen_names)

    print(f"Validated {len(plugins)} marketplace plugins.")


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"Marketplace validation failed: {error}", file=sys.stderr)
        sys.exit(1)
