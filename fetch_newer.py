"""Download the newer public tau2-bench runs (about 76 MB) into newer/.   python3 fetch_newer.py"""
import re
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

BUCKET = "https://sierra-tau-bench-public.s3.amazonaws.com/"
RUNS = ["claude-opus-4-5_sierra_2026-02-26", "claude-sonnet-4-5_sierra_2026-02-26",
        "gemini-3-flash_sierra_2026-03-02", "gemini-3-pro_sierra_2026-03-02", "glm-5-think_sierra_2026-03-02",
        "gpt-5-2-none_sierra_2026-02-26", "gpt-5-2_sierra_2026-02-26", "qwen3.5-397b-a17b-think_sierra_2026-03-02"]


def get(url: str) -> bytes:
    for attempt in range(3):
        try:
            with urllib.request.urlopen(url, timeout=60) as r:
                return r.read()
        except OSError:
            if attempt == 2:
                raise


def keys(prefix: str) -> list[tuple[str, int]]:
    xml = get(f"{BUCKET}?list-type=2&prefix={urllib.parse.quote(prefix)}").decode()
    assert "<IsTruncated>false" in xml, prefix
    return re.findall(r"<Key>(.*?)</Key>.*?<Size>(\d+)</Size>", xml)


def save(item: tuple[str, str]) -> None:
    key, size = item
    path = Path("newer", key.removeprefix("submissions/"))
    if ".." in path.parts or (path.exists() and path.stat().st_size == int(size)):
        return
    data = get(BUCKET + urllib.parse.quote(key))
    assert len(data) == int(size), key
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


if __name__ == "__main__":
    with ThreadPoolExecutor(16) as pool:
        found = [k for ks in pool.map(keys, [f"submissions/{r}/trajectories/{d}/" for r in RUNS
                                             for d in ("airline", "retail")]) for k in ks]
        list(pool.map(save, found))
    print(len(found), "files,", round(sum(int(s) for _, s in found) / 1e6, 1), "MB")
