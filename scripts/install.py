#!/usr/bin/env python3
"""Link both skills for Codex/OpenCode and Claude without replacing existing paths."""

import argparse
import json
import os
from pathlib import Path


NAMES = ("create-verification-skill", "maintain-verification-skill")


def install(source: Path, destination: Path) -> list[dict[str, str]]:
    planned = []
    for name in NAMES:
        skill = source / "skills" / name
        if not (skill / "SKILL.md").is_file():
            raise ValueError(f"Missing source skill: {skill}")
        canonical = destination / ".agents" / "skills" / name
        alias = destination / ".claude" / "skills" / name
        planned.extend(((canonical, skill.resolve()), (alias, Path("../../.agents/skills") / name)))
    for path, _ in planned:
        if os.path.lexists(path):
            raise ValueError(f"Refusing existing path (including symlinks): {path}")
        # Do not write into a discovery root redirected to another installation.
        for parent in (path.parent, path.parent.parent):
            if parent.is_symlink():
                raise ValueError(f"Refusing symlinked discovery root: {parent}")
    created = []
    try:
        for path, target in planned:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.symlink_to(target, target_is_directory=True)
            created.append(path)
    except OSError:
        for path in reversed(created):
            path.unlink()
        raise
    return [{"path": str(path), "target": str(target)} for path, target in planned]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scope", required=True, choices=("user", "project"))
    parser.add_argument("--project", type=Path, help="Existing project directory; required for project scope")
    args = parser.parse_args()
    if (args.scope == "project") != (args.project is not None):
        parser.error("--project must be supplied only with --scope project")
    destination = (args.project if args.project is not None else Path.home()).resolve()
    if not destination.is_dir():
        parser.error(f"Destination directory does not exist: {destination}")
    try:
        result = install(Path(__file__).resolve().parents[1], destination)
    except (ValueError, OSError) as error:
        parser.exit(1, f"Installation failed: {error}\n")
    print(json.dumps({"installed": result}, indent=2))


if __name__ == "__main__":
    main()
