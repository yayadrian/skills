#!/usr/bin/env python3
"""Disposable CLI fixture for evaluating verification skills, not a production app."""

import argparse
import json
from pathlib import Path
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", required=True, type=Path)
    sub = parser.add_subparsers(dest="command", required=True)
    create = sub.add_parser("create")
    create.add_argument("--title", required=True)
    create.add_argument("--body", required=True)
    show = sub.add_parser("show")
    show.add_argument("id", type=int)
    search = sub.add_parser("search")
    search.add_argument("query")
    sub.add_parser("list")
    args = parser.parse_args()
    storage = args.data / "notes.json"
    notes = json.loads(storage.read_text()) if storage.exists() else []
    if args.command == "create":
        title = args.title.strip()
        if not title:
            parser.error("title cannot be blank")
        note = {"id": len(notes) + 1, "title": title, "body": args.body}
        notes.append(note)
        args.data.mkdir(parents=True, exist_ok=True)
        storage.write_text(json.dumps(notes) + "\n")
        result = note
    elif args.command == "show":
        result = next((note for note in notes if note["id"] == args.id), None)
        if result is None:
            print("note not found", file=sys.stderr)
            return 1
    elif args.command == "search":
        result = [note for note in notes if args.query.casefold() in note["title"].casefold()]
    else:
        result = notes
    print(json.dumps(result, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
