import argparse
import json
import sys
from pathlib import Path

from .evidence import load_case
from .grading import grade
from .notebook import render

ROOT = Path(__file__).resolve().parents[1] / "workbook"


def main():
    parser = argparse.ArgumentParser(description="Review fictional evidence without contacting any systems")
    parser.add_argument("--root", type=Path, default=ROOT)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("list")
    for name in ("brief", "timeline", "trace", "template", "grade", "notebook"):
        cmd = sub.add_parser(name)
        cmd.add_argument("case")
        if name == "timeline":
            cmd.add_argument("--source")
        if name == "trace":
            cmd.add_argument("event")
        if name == "grade":
            cmd.add_argument("answers", type=Path)
    args = parser.parse_args()
    try:
        cases = {p.parent.name: p.parent for p in args.root.glob("*/case.json")}
        if args.command == "list":
            if not cases:
                raise ValueError("no case files found")
            result = [{"id": name, "title": load_case(path).title} for name, path in sorted(cases.items())]
        else:
            if args.case not in cases:
                raise ValueError("unknown case")
            case = load_case(cases[args.case])
            if args.command == "notebook":
                print(render(case))
                return 0
            if args.command == "brief":
                result = {"title": case.title, "briefing": case.briefing,
                          "questions": [{k: q[k] for k in ("key", "prompt", "mode")} for q in case.questions]}
            elif args.command == "timeline":
                result = case.timeline(args.source)
            elif args.command == "trace":
                result = {"event": case.events.get(args.event), "references": case.ancestors(args.event)}
            elif args.command == "template":
                result = {q["key"]: [] for q in case.questions}
            else:
                result = grade(case, json.loads(args.answers.read_text(encoding="utf-8")))
                print(json.dumps(result, indent=2, ensure_ascii=False))
                return int(result["correct"] != result["total"])
        print(json.dumps(result, indent=2, ensure_ascii=False))
    except (OSError, ValueError) as exc:
        print(exc, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
