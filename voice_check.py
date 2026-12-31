"""Test the identity finding on runs the study hadn't used. The plan is in PLAN_VOICE.md.

    python3 voice_check.py fetch     # reads about 1.1 GB, keeps under 10 MB in voice_steps.jsonl
    python3 voice_check.py report
"""
import gzip
import json
import random
import re
import sys
import urllib.parse
import urllib.request
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from hard_identity import hard_tasks, outcome

BUCKET = "https://sierra-tau-bench-public.s3.amazonaws.com/"
VOICE = """ava-zero_avartha_2026-10-22
gemini-3-1-flash-live-preview-thinking-high_google_2026-04-02
gemini-3-1-flash-live-preview-thinking-minimal_google_2026-04-13
gemini-live-2.5-flash_sierra_2026-03-03
gpt-live-1-diamond-alpha-user-sim-gpt-5-5_openai_2026-09-09
gpt-live-1-diamond-alpha_openai_2026-09-09
gpt-realtime-1-0_openai_2026-04-13
gpt-realtime-1.5_sierra_2026-03-03
grok-voice-3-0_xai_2026-10-14
grok-voice-think-fast-2-0_xai_2026-08-06
livekit-cascaded_livekit_2026-05-19
pine-voice-preview-user-sim-gpt-5-5_pineai_2026-08-17
pine-voice-preview-user-sim-v1-0_pineai_2026-08-17
qwen3-5-omni-plus-realtime_qwen_2026-08-06
salesforce-launa-v1_salesforce_2026-10-06
xai-realtime_sierra_2026-03-03""".split()
TEXT = ["qwen3-max_qwen_2025-10-30", "qwen3-max_qwen_2026-01-23"]
OUT = Path("voice_steps.jsonl")
KINDS = ("looked up", "opened without look-up", "never opened")


def get(key: str) -> bytes:
    for attempt in range(4):
        try:
            with urllib.request.urlopen(BUCKET + key, timeout=90) as r:
                data = r.read()
            return gzip.decompress(data) if data[:2] == b"\x1f\x8b" else data
        except OSError:
            if attempt == 3:
                raise


def keys(prefix: str) -> list[str]:
    found, token = [], None
    while True:
        query = {"list-type": 2, "prefix": prefix} | ({"continuation-token": token} if token else {})
        xml = get("?" + urllib.parse.urlencode(query)).decode()
        found += re.findall("<Key>(.*?)</Key>", xml)
        more = re.search("<NextContinuationToken>(.*?)<", xml)
        if not more:
            return found
        token = more[1]


def steps_from_ticks(ticks: list[dict]) -> list[dict]:
    """A voice recording as a list of messages holding only the agent's tool calls and their results."""
    steps = []
    for t in ticks:
        if t.get("agent_tool_calls"):
            steps.append({"role": "assistant", "tool_calls": t["agent_tool_calls"]})
        steps += [{"role": "tool", "id": r["id"], "error": r.get("error")} for r in t.get("agent_tool_results") or []]
    return steps


def slim(run: str, kind: str, s: dict, steps: list[dict]) -> str:
    reward = (s.get("reward_info") or {}).get("reward")
    return json.dumps({"run": run, "kind": kind, "task": str(s["task_id"]), "trial": s["trial"], "id": s["id"],
                       "reward": reward, "ended": s.get("termination_reason"), "outcome": outcome(steps),
                       "benchmark_auth": (s.get("auth_classification") or {}).get("status"),
                       "tools": [c["name"] for m in steps for c in m.get("tool_calls") or []]})


def fetch() -> None:
    lines, jobs = [], []
    for run in VOICE:
        index = next(k for k in keys(f"submissions/{run}/trajectories/retail") if k.endswith("results.json"))
        results = json.loads(get(urllib.parse.quote(index)))
        hard = hard_tasks(results["tasks"])
        jobs += [(run, index.replace("results.json", f"simulations/{e['id']}.json"))
                 for e in results["simulation_index"] if str(e["task_id"]) in hard]
        print(run, len(hard), "hard tasks", flush=True)

    def one(job):
        s = json.loads(get(urllib.parse.quote(job[1])))
        return slim(job[0], "voice", s, steps_from_ticks(s["ticks"]))

    with ThreadPoolExecutor(8) as pool:
        lines += pool.map(one, jobs)
    for run in TEXT:
        key = next(k for k in keys(f"submissions/{run}/trajectories/retail") if k.endswith(".json"))
        data = json.loads(get(urllib.parse.quote(key)))
        hard = hard_tasks(data["tasks"])
        lines += [slim(run, "text", s, s["messages"]) for s in data["simulations"] if str(s["task_id"]) in hard]
        print(run, len(hard), "hard tasks", flush=True)
    OUT.write_text("\n".join(lines) + "\n")
    print(len(lines), "conversations")


def pass_rate(rows: list[dict], kind: str) -> float | None:
    chosen = [r["reward"] == 1 for r in rows if r["outcome"] == kind]
    return sum(chosen) / len(chosen) if chosen else None


def interval(rows: list[dict], a: str, b: str, rounds=5000, seed=7) -> tuple[float, float]:
    """95% interval for pass rate of a minus pass rate of b, resampling whole tasks."""
    by_task = defaultdict(list)
    for r in rows:
        by_task[r["task"]].append(r)
    rng, values, tasks = random.Random(seed), [], list(by_task.values())
    for _ in range(rounds):
        sample = [r for t in rng.choices(tasks, k=len(tasks)) for r in t]
        x, y = pass_rate(sample, a), pass_rate(sample, b)
        if x is not None and y is not None:
            values.append(x - y)
    values.sort()
    return values[int(.025 * len(values))], values[int(.975 * len(values))]


def report() -> None:
    rows = [json.loads(line) for line in OUT.read_text().splitlines()]
    for kind in ("voice", "text"):
        group = [r for r in rows if r["kind"] == kind]
        scored = [r for r in group if r["reward"] is not None]
        print(f"## {kind.title()}: {len(scored)} scored conversations ({len(group) - len(scored)} unscored, left out)\n")
        print("| Run | Looked up first | passed | Opened without look-up | passed | Never opened | passed |")
        print("|---|---|---|---|---|---|---|")
        for run in [*sorted({r["run"] for r in scored}), "**all**"]:
            c = Counter()
            for r in scored:
                if run in (r["run"], "**all**"):
                    c[r["outcome"]] += 1
                    c[r["outcome"], "passed"] += r["reward"] == 1
            print(f"| {run} | " + " | ".join(f"{c[k]} | {c[k, 'passed']}" for k in KINDS) + " |")
        for a, b in ((KINDS[1], KINDS[2]), (KINDS[1], KINDS[0])):
            x, y = pass_rate(scored, a), pass_rate(scored, b)
            if x is None or y is None:
                print(f"\n{a} minus {b}: no conversations to compare")
            else:
                lo, hi = interval(scored, a, b)
                print(f"\nPass rate, {a} minus {b}: {x - y:+.1%} (95% interval {lo:+.1%} to {hi:+.1%})")
        print("\nThe benchmark's own identity classifier against these rules:")
        for (mine, theirs), n in sorted(Counter((r["outcome"], str(r["benchmark_auth"])) for r in scored).items()):
            print(f"- {mine} / {theirs}: {n}")
        print()


if __name__ == "__main__":
    {"fetch": fetch, "report": report}[sys.argv[1]]()
