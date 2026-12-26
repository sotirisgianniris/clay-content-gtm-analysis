#!/usr/bin/env python3
"""Download each carousel's transcribed PDF, extract its text layer, keep the text only.

LinkedIn's CDN 403s a default python UA and the URLs carry an `?e=` expiry, so this is
time-sensitive. PDFs are deleted after extraction; only text lands on disk.
"""
import json, glob, os, subprocess, tempfile

UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "work", "carousels.json")

rows = []
for f in glob.glob(os.path.join(ROOT, "data/posts/*.json")):
    rows += json.load(open(f))
docs = [r for r in rows if (r.get("document") or {}).get("transcribedDocumentUrl")]

results, ok, notext, fail = [], 0, 0, 0
with tempfile.TemporaryDirectory() as td:
    for i, r in enumerate(docs, 1):
        d = r["document"]
        pdf = os.path.join(td, "c.pdf")
        rec = {
            "id": r["id"],
            "author": (r.get("author") or {}).get("name"),
            "date": ((r.get("postedAt") or {}).get("date") or "")[:10],
            "doc_title": d.get("title"),
            "pages": d.get("totalPageCount"),
            "likes": (r.get("engagement") or {}).get("likes") or 0,
            "comments": (r.get("engagement") or {}).get("comments") or 0,
            "post_text": (r.get("content") or "")[:1500],
            "url": r.get("linkedinUrl"),
        }
        p = subprocess.run(["curl", "-fsSL", "--max-time", "60", "-A", UA,
                            d["transcribedDocumentUrl"], "-o", pdf],
                           capture_output=True, text=True)
        if p.returncode != 0 or not os.path.exists(pdf):
            rec.update(status="download_failed", slide_text="")
            fail += 1
        else:
            txt = subprocess.run(["pdftotext", pdf, "-"], capture_output=True,
                                 text=True).stdout.strip()
            if len(txt.split()) > 25:
                rec.update(status="text_ok", slide_text=txt)
                ok += 1
            else:
                rec.update(status="no_text_layer", slide_text=txt)
                notext += 1
            os.remove(pdf)
        results.append(rec)
        if i % 25 == 0:
            print(f"{i}/{len(docs)}  ok={ok} no_text={notext} fail={fail}", flush=True)

json.dump(results, open(OUT, "w"), indent=1, ensure_ascii=False)
print(f"\nDONE {len(results)} carousels -> {OUT}")
print(f"  text extracted : {ok}")
print(f"  no text layer  : {notext}  (needs OCR)")
print(f"  download failed: {fail}")
