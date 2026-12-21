#!/usr/bin/env python3
"""Validate portable skill packaging, bundled references and local documentation links."""

import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml


ADAPTED = ("create-verification-skill", "maintain-verification-skill")


def validate(root: Path) -> list[str]:
    errors = []
    skills = sorted((root / "skills").glob("*/SKILL.md"))
    if not skills:
        return ["No skills found"]
    # Skills adapted from pstack share references and carry the upstream licence; original skills carry their own.
    adapted = [entry for entry in skills if entry.parent.name in ADAPTED]
    for entry in skills:
        text = entry.read_text()
        try:
            if not text.startswith("---\n"):
                raise ValueError("Missing YAML frontmatter")
            metadata = yaml.safe_load(text.split("---", 2)[1])
            if not isinstance(metadata, dict):
                raise ValueError("Frontmatter must be a mapping")
            name = metadata.get("name", "")
            if not isinstance(name, str) or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) or len(name) > 64:
                raise ValueError("Invalid portable skill name")
            if name != entry.parent.name:
                raise ValueError("Name does not match directory")
            description = metadata.get("description")
            if not isinstance(description, str) or not 1 <= len(description) <= 1024:
                raise ValueError("Description must contain 1–1024 characters")
            if metadata.get("license") != "MIT":
                raise ValueError("Expected MIT license declaration")
            license_text = (entry.parent / "LICENSE").read_bytes()
            if entry.parent.name in ADAPTED and license_text != (root / "LICENSE").read_bytes():
                raise ValueError("Bundled license differs from repository license")
            if not license_text.startswith(b"MIT License"):
                raise ValueError("Bundled license is not MIT")
        except (ValueError, IndexError, OSError, yaml.YAMLError) as error:
            errors.append(f"{entry.relative_to(root)}: {error}")

    for doc in sorted(root.rglob("*.md")):
        if any(part.startswith(".") for part in doc.relative_to(root).parts):
            continue
        # Documentation here uses inline links, without nested parentheses in destinations.
        for link in re.findall(r"\[[^\]]*\]\(([^)]+)\)", doc.read_text()):
            parsed = urlsplit(link.strip("<>"))
            if parsed.scheme or parsed.netloc or not parsed.path:
                continue
            target = (doc.parent / unquote(parsed.path)).resolve()
            if not target.exists():
                errors.append(f"{doc.relative_to(root)}: broken local link {link}")
            skill_root = root / "skills" / doc.relative_to(root / "skills").parts[0] if doc.is_relative_to(root / "skills") else None
            if skill_root is not None and not target.is_relative_to(skill_root):
                # A skill must remain usable when installed by itself.
                errors.append(f"{doc.relative_to(root)}: link escapes distributed skill: {link}")

    for name in ("hosts.md", "feature-map.md", "provenance.md"):
        copies = [entry.parent / "references" / name for entry in adapted]
        if not all(path.is_file() for path in copies):
            errors.append(f"Missing bundled reference: {name}")
        elif len({path.read_bytes() for path in copies}) != 1:
            errors.append(f"Shared reference copies differ: {name}")
    return errors


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    errors = validate(root)
    for error in errors:
        print(error, file=sys.stderr)
    if errors:
        raise SystemExit(1)
    print("Validated all skills: frontmatter, licenses, self-contained references and local links")


if __name__ == "__main__":
    main()
