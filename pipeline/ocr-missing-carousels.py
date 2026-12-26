#!/usr/bin/env python3
"""OCR carousel PDFs whose LinkedIn PDF has no usable text layer.

Downloads and renders only the 48 known no-text-layer carousels, then sends page
images to the local Apple Vision runner. The output is a separate artifact so the
existing carousel extraction remains recoverable until the join is reviewed.
"""
from __future__ import annotations

import json
import os
import subprocess
import tempfile
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / "work"
RAW = ROOT / "data" / "posts"
CAROUSELS = WORK / "carousels.json"
OUT = WORK / "carousels-ocr.json"
VISION = WORK / "vision-ocr"
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/124 Safari/537.36"


def all_posts():
    rows = []
    for path in sorted(RAW.glob("*.json")):
        rows.extend(json.loads(path.read_text()))
    return rows


def main():
    if not VISION.exists():
        raise SystemExit(f"Missing OCR binary: {VISION}. Compile vision-ocr.swift first.")
    existing = {row["id"]: row for row in json.loads(CAROUSELS.read_text())}
    targets = [row for row in existing.values() if row.get("status") == "no_text_layer"]
    posts = {row["id"]: row for row in all_posts()}
    results = []

    with tempfile.TemporaryDirectory(prefix="carousel-ocr-") as tmp:
        tmp_path = Path(tmp)
        for index, carousel in enumerate(targets, 1):
            post = posts.get(carousel["id"], {})
            document = post.get("document") or {}
            url = document.get("transcribedDocumentUrl")
            pages_dir = tmp_path / carousel["id"]
            pages_dir.mkdir()
            rec = {**carousel, "ocr_status": "download_failed", "ocr_text": "", "ocr_confidence": 0.0}
            if not url:
                results.append(rec)
                continue
            pdf = pages_dir / "carousel.pdf"
            try:
                req = Request(url, headers={"User-Agent": UA})
                with urlopen(req, timeout=60) as response:
                    pdf.write_bytes(response.read())
                prefix = str(pages_dir / "page")
                subprocess.run(["pdftoppm", "-png", "-r", "200", str(pdf), prefix], check=True,
                               stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
                images = sorted(pages_dir.glob("page-*.png"))
                if not images:
                    raise RuntimeError("PDF rendered zero pages")
                completed = subprocess.run([str(VISION), *map(str, images)], check=True,
                                           capture_output=True, text=True)
                page_results = [json.loads(line) for line in completed.stdout.splitlines() if line.strip()]
                page_results.sort(key=lambda item: item["file"])
                text = "\n\n".join(item["text"] for item in page_results if item["text"])
                confidences = [item["confidence"] for item in page_results if item["text"]]
                rec.update(ocr_status="text_ok" if text else "no_text_detected",
                           ocr_text=text,
                           ocr_confidence=(sum(confidences) / len(confidences)) if confidences else 0.0,
                           ocr_pages=len(images))
            except Exception as exc:
                rec["ocr_error"] = str(exc)
            results.append(rec)
            print(f"{index}/{len(targets)} {carousel['id']} {rec['ocr_status']}", flush=True)

    OUT.write_text(json.dumps(results, indent=1, ensure_ascii=False) + "\n")
    print(f"Wrote {len(results)} records to {OUT}")


if __name__ == "__main__":
    main()
