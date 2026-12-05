def questions(rows, events):
    if not isinstance(rows, list) or not rows:
        raise ValueError("case needs questions")
    keys = set()
    for q in rows:
        if not isinstance(q, dict) or set(q) != {"key", "prompt", "hint", "mode", "answer"}:
            raise ValueError("invalid question fields")
        if not all(isinstance(q[k], str) and q[k].strip() for k in ("key", "prompt", "hint", "mode")):
            raise ValueError("invalid question text")
        name, answer = q["key"], q["answer"]
        if name in keys or q["mode"] not in ("set", "sequence"):
            raise ValueError("duplicate question or unsupported mode")
        if not isinstance(answer, list) or not answer or not all(isinstance(v, str) and v in events for v in answer):
            raise ValueError(f"{name}: unknown evidence ID in key")
        if len(set(answer)) != len(answer):
            raise ValueError("expected IDs must be unique")
        keys.add(name)
    return rows


def grade(case, answers):
    if not isinstance(answers, dict) or set(answers) != {q["key"] for q in case.questions}:
        raise ValueError("answer keys must match the template")
    scores = []
    for q in case.questions:
        supplied = answers[q["key"]]
        if not isinstance(supplied, list) or not all(isinstance(x, str) for x in supplied):
            raise ValueError("each answer must be a list of IDs")
        if len(supplied) != len(set(supplied)) or any(x not in case.events for x in supplied):
            raise ValueError("unknown or repeated evidence ID")
        correct = supplied == q["answer"] if q["mode"] == "sequence" else set(supplied) == set(q["answer"])
        scores.append({"key": q["key"], "correct": correct, "hint": None if correct else q["hint"]})
    return {"correct": sum(s["correct"] for s in scores), "total": len(scores), "results": scores}
