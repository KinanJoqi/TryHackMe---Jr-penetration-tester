import json
from collections import defaultdict, deque
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from pathlib import Path


def required_text(value, field):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field} must be nonempty text")
    return value


def utc(raw, offset):
    parsed = datetime.fromisoformat(required_text(raw, "at").replace("Z", "+00:00"))
    if parsed.tzinfo is None:
        raise ValueError("at requires an offset")
    return (parsed - timedelta(seconds=offset)).astimezone(timezone.utc).isoformat()


@dataclass
class Evidence:
    title: str
    briefing: str
    events: dict
    questions: list

    def timeline(self, source=None):
        rows = [e for e in self.events.values() if source is None or e["source"] == source]
        return sorted(rows, key=lambda e: (e["utc"], e["id"]))

    def ancestors(self, key):
        if key not in self.events:
            raise ValueError(f"unknown event {key!r}")
        pending = list(self.events[key]["links"])
        seen = set()
        while pending:
            current = pending.pop()
            if current not in seen:
                seen.add(current)
                pending.extend(self.events[current]["links"])
        return [e for e in self.timeline() if e["id"] in seen]


def validate_graph(events):
    children, remaining = defaultdict(list), {}
    for key, event in events.items():
        remaining[key] = len(event["links"])
        for parent in event["links"]:
            if parent not in events:
                raise ValueError(f"{key} references missing event {parent}")
            children[parent].append(key)
    queue = deque(k for k in events if remaining[k] == 0)
    count = 0
    while queue:
        key = queue.popleft()
        count += 1
        for child in children[key]:
            remaining[child] -= 1
            if remaining[child] == 0:
                queue.append(child)
    if count != len(events):
        raise ValueError("cycle in evidence references")


def load_case(folder):
    folder = Path(folder)
    header = json.loads((folder / "case.json").read_text(encoding="utf-8"))
    if not isinstance(header, dict):
        raise ValueError("invalid case header")
    title = required_text(header.get("title"), "title")
    briefing = required_text(header.get("briefing"), "briefing")
    clocks = header.get("clock_offsets")
    if not isinstance(clocks, dict) or not clocks or not all(type(v) is int for v in clocks.values()):
        raise ValueError("clock_offsets needs a signed integer per source")
    events = {}
    with (folder / "evidence.jsonl").open(encoding="utf-8") as file:
        for i, line in enumerate(file, 1):
            try:
                row = json.loads(line)
                if not isinstance(row, dict) or set(row) != {"id", "source", "at", "summary", "asset", "links"}:
                    raise ValueError("invalid event fields")
                key, source = (required_text(row[k], k) for k in ("id", "source"))
                for field in ("summary", "asset"):
                    required_text(row[field], field)
                links = row["links"]
                if not isinstance(links, list) or not all(isinstance(s, str) for s in links) or len(set(links)) != len(links):
                    raise ValueError("links must be distinct event IDs")
                if key in events or source not in clocks:
                    raise ValueError("duplicate event ID or unknown source")
                events[key] = {**row, "utc": utc(row["at"], clocks[source])}
            except (ValueError, OverflowError) as exc:
                raise ValueError(f"event line {i}: {exc}") from exc
    if not events:
        raise ValueError("case has no evidence")
    validate_graph(events)
    from .grading import questions
    return Evidence(title, briefing, events, questions(header.get("questions"), events))
