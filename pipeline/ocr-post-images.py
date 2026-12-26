#!/usr/bin/env python3
"""Checkpointed local Apple Vision OCR for ordinary post images.

Writes one JSONL record per post. Image bytes live only in a temporary folder.
No API key is read or used. Run outside the app sandbox because Vision's OCR
service returns nilError inside it on this Mac.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / "work"
VISION = WORK / "vision-ocr"
OUTPUT = WORK / "post-images-ocr.jsonl"
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/124 Safari/537.36"
BATCH_SIZE = 20


def all_posts():
    rows = []
    for path in sorted((ROOT / "data/posts").glob("*.json")):
        rows.extend(json.loads(path.read_text()))
    return sorted([row for row in rows if row.get("postImages") and not row.get("document")], key=lambda row: row["id"])


def completed_ids():
    if not OUTPUT.exists():
        return set()
    latest = {}
    for number, line in enumerate(OUTPUT.read_text().splitlines(), 1):
        if line.strip():
            try:
                record = json.loads(line)
                latest[record["id"]] = record["ocr_status"]
            except (ValueError, KeyError):
                raise RuntimeError(f"Invalid checkpoint line {number}; inspect it before resuming")
    return {post_id for post_id, status in latest.items() if status == "complete"}


def process_batch(posts, tmpdir):
    files = []
    by_post = {}
    jobs = []
    for row in posts:
        post_id = row["id"]
        by_post[post_id] = {"id": post_id, "image_count": len(row["postImages"]), "images": []}
        for index, image in enumerate(row["postImages"]):
            path = tmpdir / f"{post_id}-{index}.img"
            jobs.append((post_id, index, image["url"], path))

    def download(job):
        post_id, index, url, path = job
        try:
            request = Request(url, headers={"User-Agent": UA})
            with urlopen(request, timeout=30) as response:
                content = response.read(70_000_001)
            if len(content) > 70_000_000:
                raise RuntimeError("Image exceeds 70 MB limit")
            path.write_bytes(content)
            return post_id, index, path, None
        except Exception as exc:
            return post_id, index, path, type(exc).__name__

    with ThreadPoolExecutor(max_workers=6) as pool:
        for post_id, index, path, error in pool.map(download, jobs):
            if error:
                by_post[post_id]["images"].append({"index": index, "status": "download_failed", "text": "", "confidence": 0.0,
                                                     "error_type": error})
            else:
                files.append((post_id, index, path))
    if files:
        # Vision recognizes image formats by their encoded bytes, not extension.
        completed = subprocess.run([str(VISION), *[str(path) for _, _, path in files]], capture_output=True, text=True)
        if completed.returncode:
            raise RuntimeError(f"Vision exited with status {completed.returncode}")
        results = [json.loads(line) for line in completed.stdout.splitlines() if line.strip()]
        result_by_path = {item["file"]: item for item in results}
        if len(result_by_path) != len(files):
            raise RuntimeError(f"Vision returned {len(result_by_path)} records for {len(files)} images")
        for post_id, index, path in files:
            item = result_by_path[str(path)]
            by_post[post_id]["images"].append({"index": index, "status": "text_ok" if item["text"] else "no_text_detected",
                                                "text": item["text"], "confidence": item["confidence"]})
    for record in by_post.values():
        record["images"].sort(key=lambda item: item["index"])
        record["ocr_status"] = "partial" if any(item["status"] == "download_failed" for item in record["images"]) else "complete"
        record["ocr_text"] = "\n\n".join(item["text"] for item in record["images"] if item["text"])
    return list(by_post.values())


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-posts", type=int, default=0, help="Stop after this many previously unfinished posts")
    args = parser.parse_args()
    if not VISION.exists():
        raise SystemExit("Missing local Vision binary")
    posts = all_posts()
    done = completed_ids()
    pending = [row for row in posts if row["id"] not in done]
    if args.max_posts:
        pending = pending[:args.max_posts]
    print(f"Image posts total={len(posts)} complete={len(done)} queued={len(pending)}", flush=True)
    processed = 0
    with OUTPUT.open("a") as output:
        for offset in range(0, len(pending), BATCH_SIZE):
            batch = pending[offset:offset + BATCH_SIZE]
            with tempfile.TemporaryDirectory(prefix="post-images-") as temp:
                results = process_batch(batch, Path(temp))
            for record in results:
                output.write(json.dumps(record, ensure_ascii=False) + "\n")
            output.flush()
            processed += len(results)
            text_count = sum(bool(record["ocr_text"]) for record in results)
            partial_count = sum(record["ocr_status"] == "partial" for record in results)
            print(f"{len(done)+processed}/{len(posts)} image posts; batch text={text_count}/{len(batch)} partial={partial_count}", flush=True)


if __name__ == "__main__":
    main()
