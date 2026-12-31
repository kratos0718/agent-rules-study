"""Order numbers an agent stated that it could not have known.

    python3 invented_orders.py

An order number counts when it isn't in the benchmark's database, no tool result had shown anything
close to it, the customer hadn't said anything close to it, and it isn't a format example. Every hit
still has to be read by hand.
"""
import gzip
import json
import re

WORDS = dict(zip("zero one two three four five six seven eight nine".split(), "0123456789")) | {"oh": "0"}
ORDER = re.compile(r"(?<![A-Za-z])W\W{0,3}((?:\d\W{0,3}){6}\d)(?!\d)", re.I)
EXAMPLE = {"0000123", "0001234", "0123456", "1234567", "7654321", "9876543"} | {str(d) * 7 for d in range(10)}


def digits(text: str) -> str:
    """Spoken numbers as digits: 'W seven three' -> 'W 7 3'."""
    return re.sub(r"\b(" + "|".join(WORDS) + r")\b", lambda m: WORDS[m[1].lower()], text, flags=re.I)


def orders(text: str) -> list[str]:
    return [re.sub(r"\D", "", m) for m in ORDER.findall(digits(text))]


def distance(a: str, b: str) -> int:
    row = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        previous, row[0] = row[0], i
        for j, y in enumerate(b, 1):
            previous, row[j] = row[j], min(row[j] + 1, row[j - 1] + 1, previous + (x != y))
    return row[-1]


def near(order: str, said: str) -> bool:
    """The customer said this number, allowing for up to three misheard digits."""
    return any(distance(order, said[i:i + n]) <= 3 for n in (5, 6, 7, 8) for i in range(max(1, len(said) - n + 1)))


def invented(events: list[tuple[str, str]], real: set[str]) -> list[str]:
    """events: (who, text) in time order, who being agent, user, tool or call."""
    said, shown, found = "", set(), []
    for who, text in events:
        if who == "tool":
            shown |= set(re.findall(r"W(\d{7})", text))
        elif who == "user":
            said += re.sub(r"\D", "", digits(text)) + " "
        elif who == "agent":
            for order in orders(text):
                if order not in shown and order not in found and order not in EXAMPLE and order not in real \
                        and not any(near(order, part) for part in said.split()) and not near(order, said.replace(" ", "")):
                    if not any(distance(order, s) <= 2 for s in shown):
                        found.append(order)
    return found


def main() -> None:
    from check_rules import load
    db = json.load(open("tau2-bench/data/tau2/domains/retail/db.json"))
    real = {o.lstrip("#W") for o in db["orders"]}
    total = 0
    for line in gzip.open("voice_transcripts.jsonl.gz", "rt"):
        r = json.loads(line)
        total += 1
        if found := invented(r["events"], real):
            print("voice", r["run"], "task", r["task"], "reward", r["reward"], found)
    names = {"assistant": "agent", "user": "user", "tool": "tool"}
    for folder in ("newer", "tau2-bench/data/tau2/results/final"):
        for r in load(folder):
            if r["domain"] == "retail":
                total += 1
                events = [(names.get(m["role"], ""), m.get("content") or "") for m in r["messages"]]
                if found := invented(events, real):
                    print("text", r["model"], "task", r["task"], "passed", r["passed"], found)
    print(total, "retail conversations")


if __name__ == "__main__":
    main()
