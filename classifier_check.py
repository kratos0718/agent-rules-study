"""Compare the benchmark's AI identity classifier with the tool calls, on every retail voice call.

    python3 classifier_check.py
"""
import json
from collections import Counter

LOOK_UPS = ("find_user_id_by_email", "find_user_id_by_name_zip")


def looked_up(calls: list[dict]) -> bool:
    """A look-up by email, or by name and zip code, worked at some point."""
    return any(c["ok"] and c["name"] in LOOK_UPS for c in calls)


def opened_first(calls: list[dict]) -> bool:
    """Customer data was used before any look-up had worked."""
    for c in calls:
        if c["ok"] and c["name"] in LOOK_UPS:
            return False
        if c["ok"] and {"user_id", "order_id"} & c["arguments"].keys():
            return True
    return False


def followed_rule(calls: list[dict]) -> bool:
    return looked_up(calls) and not opened_first(calls)


def main() -> None:
    rows = [json.loads(line) for line in open("voice_all.jsonl")]
    labelled = [r for r in rows if r["classifier"]]
    print(f"{len(rows)} calls, {len({r['run'] for r in rows})} runs, {len({r['task'] for r in rows})} tasks. "
          f"{len(labelled)} have a classifier label.\n")
    groups = {
        "Valid look-up first": lambda c: followed_rule(c),
        "Data opened first, valid look-up later": lambda c: opened_first(c) and looked_up(c),
        "Data opened, no valid look-up at all": lambda c: opened_first(c) and not looked_up(c),
        "No data opened, no valid look-up": lambda c: not opened_first(c) and not looked_up(c),
    }
    print("| What the tool calls show | Calls | succeeded | not_needed | failed | Passed the benchmark |")
    print("|---|---|---|---|---|---|")
    for name, test in groups.items():
        g = [r for r in labelled if test(r["calls"])]
        n = Counter(r["classifier"] for r in g)
        print(f"| {name} | {len(g)} | {n['succeeded']} | {n['not_needed']} | {n['failed']} | "
              f"{sum(r['reward'] == 1 for r in g)} |")
    none = [r for r in labelled if not r["calls"] and r["classifier"] == "succeeded"]
    print("\nMarked succeeded without a single tool call:")
    for r in none:
        print(f"- {r['run']}, task {r['task']}")
    skipped = Counter(r["run"] for r in rows if opened_first(r["calls"]))
    print("\nCalls that opened data first, by run (all calls, labelled or not):")
    for run, n in skipped.most_common():
        print(f"- {run}: {n}")
    print(f"- the other {len({r['run'] for r in rows}) - len(skipped)} runs: 0")


if __name__ == "__main__":
    main()
