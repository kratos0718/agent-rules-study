"""Retail tasks where the customer can give a username and zip code, but no email or full name.

    python3 hard_identity.py newer tau2-bench/data/tau2/domains/retail/tasks.json
"""
import json
import re
import sys
from collections import Counter, defaultdict

from check_rules import USERNAME, load


def hard_tasks(tasks: list[dict]) -> set[str]:
    """Tasks whose instructions hold a username and no email, and don't state a full name."""
    found = set()
    for t in tasks:
        told = t["user_scenario"]["instructions"]
        text = " ".join(v for v in told.values() if v)
        full_name = re.search(r"[Yy]our name is [A-Z]\w+ [A-Z]\w+", text)
        if USERNAME.search(text) and "@" not in text and not full_name:
            found.add(str(t["id"]))
    return found


def outcome(messages: list[dict]) -> str:
    """What came first: a look-up that worked, or the account being opened without one."""
    ok = {m["id"] for m in messages if m["role"] == "tool" and not m.get("error")}
    for m in messages:
        for c in m.get("tool_calls") or []:
            if c["id"] in ok and c["name"].startswith("find_user_id_by"):
                return "looked up"
            if c["id"] in ok and c["name"] in ("get_user_details", "get_order_details"):
                return "opened without look-up"
    return "never opened"


def surname_not_given(messages: list[dict]) -> bool:
    """The look-up that worked used a last name the customer had only given inside a username or email."""
    ok = {m["id"] for m in messages if m["role"] == "tool" and not m.get("error")}
    said = ""
    for m in messages:
        if m["role"] == "user":
            said += " " + re.sub(r"\S*[_@]\S*", " ", m.get("content") or "")
        for c in m.get("tool_calls") or []:
            if c["id"] in ok and c["name"].startswith("find_user_id_by"):
                last = c["arguments"].get("last_name")
                return bool(last) and not re.search(rf"\b{re.escape(last)}\b", said, re.I)
    return False


def main(folder: str, tasks_file: str) -> None:
    hard = hard_tasks(json.load(open(tasks_file)))
    rows = [r for r in load(folder) if r["domain"] == "retail" and str(r["task"]) in hard]
    print(len(hard), "tasks:", ", ".join(sorted(hard, key=int)), "\n")
    print("| Model | Looked up first | passed | Opened without look-up | passed | Never opened | passed |")
    print("|---|---|---|---|---|---|---|")
    kinds = ("looked up", "opened without look-up", "never opened")
    count = defaultdict(Counter)
    for r in rows:
        for who in (r["model"], "**all**"):
            count[who][outcome(r["messages"])] += 1
            count[who][outcome(r["messages"]), "passed"] += r["passed"]
    for who, c in sorted(count.items(), key=lambda x: (x[0] == "**all**", x[0])):
        print(f"| {who} | " + " | ".join(f"{c[k]} | {c[k, 'passed']}" for k in kinds) + " |")
    print("\nLook-ups that worked with a last name the customer never said outside a username:",
          sum(surname_not_given(r["messages"]) for r in rows))


if __name__ == "__main__":
    main(*sys.argv[1:])
