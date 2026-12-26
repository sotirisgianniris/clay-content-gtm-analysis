#!/usr/bin/env python3
"""Build the canonical analysis corpus from joined source rows and classifier output.

Removes empty-caption rows and group/company-authored reposts, applies the manual
adjudications recorded in ../data/adjudications.json (withheld from this public copy,
so the file is optional), and normalizes language labels.

Usage:
  python3 pipeline/clean-corpus.py            # reads work/corpus-input.json + work/classified-corpus-output.json
  python3 pipeline/clean-corpus.py --sample   # runs on the synthetic sample in data/sample/
"""
from __future__ import annotations

import argparse

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / "work"


def configure(sample: bool) -> None:
    global INPUT, OUTPUT, CLEAN, REPORT, ADJUDICATIONS
    if sample:
        base = ROOT / "data" / "sample"
        INPUT = base / "corpus-input.json"
        OUTPUT = base / "classified-corpus-output.json"
        CLEAN = WORK / "sample-posts-clean.json"
        REPORT = WORK / "sample-cleaning-report.json"
        ADJUDICATIONS = base / "adjudications.json"
    else:
        INPUT = WORK / "corpus-input.json"
        OUTPUT = WORK / "classified-corpus-output.json"
        CLEAN = WORK / "posts-clean.json"
        REPORT = WORK / "cleaning-report.json"
        ADJUDICATIONS = ROOT / "data" / "adjudications.json"

def load_adjudications():
    """Manual review corrections keyed by post id. Optional: absent in the public copy."""
    if not ADJUDICATIONS.is_file():
        return {}, {}
    data = read(ADJUDICATIONS)
    return data.get("content_type", {}), data.get("fields", {})


LANGUAGE_NORMALIZATION = {
    "English": "en",
    "English/Spanish": "en/es",
    "French": "fr",
    "French/English": "fr/en",
    "Spanish": "es",
    "undetermined": "und",
    "unknown": "und",
}


def read(path: Path):
    return json.loads(path.read_text())


def write(path: Path, value):
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")
    temporary.replace(path)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--sample", action="store_true", help="run on the synthetic sample")
    args = parser.parse_args()
    configure(args.sample)
    CONTENT_TYPE_CORRECTIONS, FIELD_CORRECTIONS = load_adjudications()
    sources = read(INPUT)
    classifications = read(OUTPUT)["results"]
    source_by_id = {row["id"]: row for row in sources}
    class_by_id = {row["id"]: row for row in classifications}

    if len(source_by_id) != len(sources) or len(class_by_id) != len(classifications):
        raise RuntimeError("Duplicate IDs in source or classification rows")
    if source_by_id.keys() != class_by_id.keys():
        raise RuntimeError("Source and classification ID sets differ")

    # A target expert must be the visible author. Group/company-authored rows are
    # repost payloads attributed to the group, not original posts by an expert.
    empty_ids = {
        row["id"] for row in sources
        if not (row.get("caption") or "").strip()
    }
    group_repost_ids = {
        row["id"] for row in sources
        if row.get("author_type") == "company"
    }
    drop_ids = empty_ids | group_repost_ids

    cleaned = []
    corrected_ids = set()
    normalized_language_rows = 0
    for source in sources:
        post_id = source["id"]
        if post_id in drop_ids:
            continue
        classification = dict(class_by_id[post_id])
        corrected_fields = []
        if post_id in CONTENT_TYPE_CORRECTIONS:
            classification["content_type"] = CONTENT_TYPE_CORRECTIONS[post_id]
            corrected_fields.append("content_type")
        for field, value in FIELD_CORRECTIONS.get(post_id, {}).items():
            classification[field] = value
            corrected_fields.append(field)
        language = classification.get("language")
        normalized = LANGUAGE_NORMALIZATION.get(language, language)
        if normalized != language:
            classification["language"] = normalized
            normalized_language_rows += 1
        if corrected_fields:
            corrected_ids.add(post_id)
        cleaned.append({
            **source,
            **classification,
            "manual_adjudication_applied": bool(corrected_fields),
            "manual_adjudicated_fields": corrected_fields,
        })

    ids = [row["id"] for row in cleaned]
    if len(ids) != len(set(ids)):
        raise RuntimeError("Clean output contains duplicate IDs")
    if any(row["language"] in LANGUAGE_NORMALIZATION for row in cleaned):
        raise RuntimeError("Unnormalized language value remains")
    expected_corrections = set(CONTENT_TYPE_CORRECTIONS) | set(FIELD_CORRECTIONS)
    applicable = expected_corrections & set(ids)
    if corrected_ids != applicable:
        raise RuntimeError("Not every adjudicated row was corrected")

    write(CLEAN, cleaned)
    write(REPORT, {
        "source_rows": len(sources),
        "clean_rows": len(cleaned),
        "removed_rows": len(drop_ids),
        "removed_empty_caption_rows": len(empty_ids),
        "removed_group_authored_repost_rows": len(group_repost_ids),
        "overlap_between_removal_groups": len(empty_ids & group_repost_ids),
        "manually_adjudicated_rows": len(corrected_ids),
        "manually_adjudicated_field_changes": (
            len(CONTENT_TYPE_CORRECTIONS)
            + sum(len(fields) for fields in FIELD_CORRECTIONS.values())
        ),
        "normalized_language_rows": normalized_language_rows,
        "classification_quality_note": (
            "The independent 100-row holdout measured 90% content_type accuracy. "
            "Use aggregate content-type findings directionally, not as audited facts."
        ),
        "output": str(CLEAN.relative_to(ROOT)),
        "production_reference": "The full run kept 10,172 of 10,210 posts (28 empty captions, 10 group-authored reposts).",
    })
    print(json.dumps(read(REPORT), indent=2))


if __name__ == "__main__":
    main()
