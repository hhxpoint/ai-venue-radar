"""共享工具：路径、HTTP(带重试/限速)、会议名归一化、IO。"""
from __future__ import annotations

import json
import os
import re
import sys
import time
from datetime import datetime, timezone, timedelta
from pathlib import Path
from typing import Any, Iterable

import requests

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "config"
DATA = ROOT / "data"
RAW = DATA / "raw"
PROC = DATA / "processed"
DAILY = PROC / "daily"
ASSETS = ROOT / "assets" / "charts"
DOCS = ROOT / "docs"
CONTENT = ROOT / "content"

CST = timezone(timedelta(hours=8))
UA = "ai-venue-radar/1.0 (+https://github.com/hhxpoint/ai-venue-radar) python-requests"

_last_call = 0.0


def log(msg: str) -> None:
    ts = datetime.now(CST).strftime("%H:%M:%S")
    print(f"[{ts}] {msg}", flush=True)


def load_json(path: Path) -> Any:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def write_json(path: Path, obj: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)
    os.replace(tmp, path)


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(text)
    os.replace(tmp, path)


def read_jsonl(path: Path) -> list[dict]:
    if not path.exists():
        return []
    out = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                out.append(json.loads(line))
    return out


def append_jsonl(path: Path, rows: Iterable[dict]) -> int:
    path.parent.mkdir(parents=True, exist_ok=True)
    n = 0
    with open(path, "a", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
            n += 1
    return n


def http_get(url: str, params: dict | None = None, *, min_interval: float = 3.0,
             retries: int = 5, timeout: int = 60, headers: dict | None = None) -> requests.Response:
    """带全局限速与指数退避的 GET。arXiv 要求 <=1 req/3s。"""
    global _last_call
    h = {"User-Agent": UA}
    if headers:
        h.update(headers)
    last_err = None
    for attempt in range(retries):
        wait = min_interval - (time.time() - _last_call)
        if wait > 0:
            time.sleep(wait)
        try:
            r = requests.get(url, params=params, headers=h, timeout=timeout)
            _last_call = time.time()
            if r.status_code in (200, 203):
                return r
            if r.status_code == 202:
                # DBLP 限流：稍等重试
                time.sleep(min(20, 4 * (attempt + 1)))
                last_err = f"HTTP 202 ({url})"
                continue
            if r.status_code in (429, 500, 502, 503, 504):
                time.sleep(min(60, 3 * (2 ** attempt)))
                last_err = f"HTTP {r.status_code} ({url})"
                continue
            r.raise_for_status()
            return r
        except requests.RequestException as e:
            last_err = str(e)
            time.sleep(min(60, 3 * (2 ** attempt)))
    raise RuntimeError(f"GET failed after {retries} retries: {last_err}")


# ---------------------------------------------------------------- venue parsing

VENUE_ALIASES: list[tuple[str, re.Pattern]] = [
    ("NeurIPS", re.compile(r"\bneurips\b|\bnips\b", re.I)),
    ("ICML", re.compile(r"\bicml\b", re.I)),
    ("ICLR", re.compile(r"\biclr\b", re.I)),
    ("CVPR", re.compile(r"\bcvpr\b", re.I)),
    ("ICCV", re.compile(r"\biccv\b", re.I)),
    ("ECCV", re.compile(r"\beccv\b", re.I)),
    ("ACL", re.compile(r"\bacl\b", re.I)),
    ("EMNLP", re.compile(r"\bemnlp\b", re.I)),
    ("NAACL", re.compile(r"\bnaacl\b", re.I)),
    ("AAAI", re.compile(r"\baaai\b", re.I)),
    ("IJCAI", re.compile(r"\bijcai\b", re.I)),
    ("KDD", re.compile(r"\bkdd\b", re.I)),
    ("SIGIR", re.compile(r"\bsigir\b", re.I)),
    ("WWW", re.compile(r"\bwww\b|the web conference", re.I)),
    ("CIKM", re.compile(r"\bcikm\b", re.I)),
    ("RecSys", re.compile(r"\brecsys\b", re.I)),
    ("ACM MM", re.compile(r"\bacm[ -]?mm\b|acm multimedia", re.I)),
    ("SIGGRAPH", re.compile(r"\bsiggraph\b", re.I)),
    ("TPAMI", re.compile(r"\btpami\b|pattern analysis and machine intelligence", re.I)),
    ("IJCV", re.compile(r"\bijcv\b", re.I)),
    ("JMLR", re.compile(r"\bjmlr\b", re.I)),
    ("TMLR", re.compile(r"\btmlr\b", re.I)),
    ("TKDE", re.compile(r"\btkde\b", re.I)),
    ("TOIS", re.compile(r"\btois\b", re.I)),
]

_ACCEPT_HINT = re.compile(
    r"accept|published|to appear|appear in|camera[- ]ready|oral|spotlight|findings|proceedings|journal",
    re.I,
)
_YEAR = re.compile(r"\b(20[2-3]\d)\b")


def parse_venue(text: str) -> tuple[str, int | None] | None:
    """从 arXiv comment / journal_ref 里提取 (会议名, 年份)。"""
    if not text:
        return None
    t = re.sub(r"\s+", " ", text)
    # Workshop / challenge 论文不算顶会正式录用
    if re.search(r"\bworkshop|\bchallenge\b", t, re.I):
        return None
    best = None
    for name, pat in VENUE_ALIASES:
        for m in pat.finditer(t):
            # 年份：优先向右找，其次向左
            year = None
            right = t[m.end(): m.end() + 45]
            ym = _YEAR.search(right)
            if ym:
                year = int(ym.group(1))
            else:
                left = t[max(0, m.start() - 25): m.start()]
                yms = list(_YEAR.finditer(left))
                if yms:
                    year = int(yms[-1].group(1))
            score = 2 if _ACCEPT_HINT.search(t) else 1
            if year:
                score += 1
            cand = (score, name, year, m.start())
            if best is None or cand[0] > best[0]:
                best = cand
    if best is None:
        return None
    return best[1], best[2]


def arxiv_id(raw: str) -> str:
    m = re.search(r"abs/([^v\s]+?)(v\d+)?$", raw.strip())
    if m:
        return m.group(1)
    m = re.search(r"([0-9]{4}\.[0-9]{4,5})", raw)
    return m.group(1) if m else raw.strip()


def today_cst() -> datetime:
    return datetime.now(CST)


def parse_dt(s: str) -> datetime:
    """解析 arXiv 的 ISO 时间（UTC）。"""
    s = s.strip().replace("Z", "+00:00")
    dt = datetime.fromisoformat(s)
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt


def die(msg: str, code: int = 1):
    log("ERROR: " + msg)
    sys.exit(code)
