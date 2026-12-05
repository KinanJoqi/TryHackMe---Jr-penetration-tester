"""Grade the evidence IDs for the fictional access review."""
import argparse
import csv
import json
import sys
from pathlib import Path

EVENTS = Path(__file__).parent / "cases" / "access-review" / "events.csv"
CUTOFF = "2026-01-15T09:00:00Z"


def grade(answers, events):
    if not isinstance(answers, dict) or set(answers) != {"unexpected_allow", "later_denial"}:
        raise ValueError("expected unexpected_allow and later_denial")
    relevant = {r["event_id"]: r for r in events if r["actor"] == "staff-17"
                and r["resource"] == "support-queue" and r["utc"] >= CUTOFF}
    if not all(isinstance(value, str) for value in answers.values()):
        raise ValueError("event IDs must be strings")
    allow = relevant.get(answers["unexpected_allow"], {})
    deny = relevant.get(answers["later_denial"], {})
    first = allow.get("decision") == "allow"
    second = first and deny.get("decision") == "deny" and deny["utc"] > allow["utc"]
    return {"unexpected_allow": first, "later_denial": second}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("answers", type=Path)
    args = parser.parse_args()
    try:
        with EVENTS.open(encoding="utf-8", newline="") as stream:
            results = grade(json.loads(args.answers.read_text(encoding="utf-8")), csv.DictReader(stream))
    except (OSError, ValueError) as exc:
        print(exc, file=sys.stderr)
        return 2
    for field, correct in results.items():
        print(f"{field}: {'correct' if correct else 'review the evidence'}")
    return 0 if all(results.values()) else 1


if __name__ == "__main__":
    raise SystemExit(main())
