#!/usr/bin/env python3
"""Turn the cleaned, classified corpus into the anonymous explorer dataset.

The public explorer (demo/) ships only category codes and engagement counts: no creator
names, captions, post IDs or links. This script reproduces that export.

Input rows are the cleaned corpus: joined source fields (id, author, date, format, likes,
comments, caption, url, ...) plus classifier fields (content_type, proof_mechanism,
extraction_mechanic, ...).

Usage:
  python3 pipeline/build_explorer_data.py work/posts-clean.json -o work/explorer-data.json
  python3 pipeline/build_explorer_data.py work/sample-posts-clean.json --sample -o work/sample-explorer-data.json
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

FORMAT_MAP = {
    "text_or_link_or_poll": "text_or_link_or_poll",
    "text": "text_or_link_or_poll",
    "link": "text_or_link_or_poll",
    "poll": "text_or_link_or_poll",
    "image": "image",
    "video": "video",
    "carousel": "carousel",
}


def quarter(date: str) -> str:
    year, month = int(date[:4]), int(date[5:7])
    return f"{year}-Q{(month - 1) // 3 + 1}"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("input")
    ap.add_argument("-o", "--out", required=True)
    ap.add_argument("--sample", action="store_true", help="derive dimensions from the rows instead of the published explorer")
    ap.add_argument("--creators", type=int, default=None)
    args = ap.parse_args()

    rows = json.loads(Path(args.input).read_text())
    reference = json.loads((ROOT / "demo" / "data.json").read_text())
    if args.sample:
        quarters = sorted({quarter(r["date"]) for r in rows})
        dims = {
            "format": sorted({FORMAT_MAP[r["format"]] for r in rows}),
            "content_type": sorted({r["content_type"] for r in rows}),
            "proof_mechanism": sorted({r["proof_mechanism"] for r in rows}),
            "extraction_mechanic": sorted({r["extraction_mechanic"] for r in rows}),
        }
    else:
        quarters, dims = reference["quarters"], reference["dims"]

    posts = []
    for r in rows:
        fmt = FORMAT_MAP[r["format"]]
        posts.append([
            quarters.index(quarter(r["date"])),
            dims["format"].index(fmt),
            dims["content_type"].index(r["content_type"]),
            dims["proof_mechanism"].index(r["proof_mechanism"]),
            dims["extraction_mechanic"].index(r["extraction_mechanic"]),
            int(r.get("likes") or 0),
            int(r.get("comments") or 0),
        ])

    creators = args.creators if args.creators is not None else len({r.get("author") for r in rows})
    dates = sorted(r["date"] for r in rows)
    meta = {
        "posts": len(posts),
        "creators": creators,
        "from": dates[0],
        "to": dates[-1],
        "likes": sum(p[5] for p in posts),
        "comments": sum(p[6] for p in posts),
        "leadMagnets": sum(1 for r in rows if r["content_type"] == "lead_magnet_drop"),
    }
    out = {"meta": meta, "dims": dims, "quarters": quarters, "posts": posts}
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    Path(args.out).write_text(json.dumps(out, separators=(",", ":")) + "\n")
    print(json.dumps(meta))


if __name__ == "__main__":
    main()
