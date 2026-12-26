# Clay's Content GTM Motion, Deconstructed

I scraped and classified **10,172 LinkedIn posts from 35 GTM creators** (September 2023 to September 2026) to see which kinds of posts earn engagement and which do not.

**Live case study and explorer:** https://sotirisgianniris.com/portfolio/linkedin-content/

| posts analysed | creators | reactions | comments | label accuracy (blind holdout) |
| --- | --- | --- | --- | --- |
| 10,172 | 35 | 780,735 | 242,529 | 90% |

## What the project does

1. **Scrape.** 10,210 posts were pulled from 35 creator profiles with an Apify LinkedIn actor. Reposts were excluded at collection; quote posts were kept.
2. **Clean.** Empty-caption rows and group/company-authored reposts were removed, leaving 10,172 posts.
3. **Read the images.** Text inside images and carousels was extracted (carousel PDF text layer first, Apple Vision OCR where there was none), so the classifier sees what readers see.
4. **Classify.** An LLM labels each post on a taxonomy derived bottom-up from 355 sampled posts: content type, extraction mechanic (call to action), proof mechanism, and supporting flags. Every label must carry an exact evidence quote from the visible text.
5. **Evaluate.** A blind 100-post holdout, disjoint from the taxonomy derivation sample, measured 90% content-type accuracy.
6. **Publish.** The explorer groups posts, computes median and average engagement, and plots quarterly trends. It ships only anonymous category codes and counts.

Engagement is reactions plus comments. It measures attention, not revenue.

## Architecture

```mermaid
flowchart LR
  A[35 creator profiles] -->|Apify LinkedIn actor| B[(raw posts<br/>10,210)]
  B --> C[extract-carousels.py<br/>carousel PDF text]
  B --> D[ocr-missing-carousels.py<br/>Apple Vision OCR]
  B --> E[ocr-post-images.py<br/>Apple Vision OCR]
  B --> F[classify-posts.py<br/>prepare-corpus]
  C --> F
  D --> F
  E --> F
  F --> G[(joined corpus input)]
  T[taxonomy/POST-TAXONOMY.md<br/>definitions + JSON schema] --> H[classify-posts.py<br/>run-corpus]
  G --> H
  H -->|strict JSON schema,<br/>evidence-quote check,<br/>checkpoints, spend guard| I[(classified corpus)]
  G --> J[clean-corpus.py]
  I --> J
  J --> K[(clean corpus<br/>10,172)]
  K --> L[build_explorer_data.py<br/>drops names, captions, links]
  L --> M[demo/<br/>interactive explorer]
```

## Repository layout

```
pipeline/
  extract-carousels.py      carousel PDF text extraction
  ocr-missing-carousels.py  OCR for carousels without a text layer (macOS)
  ocr-post-images.py        checkpointed OCR for post images (macOS)
  vision-ocr.swift          Apple Vision OCR runner used by the OCR scripts
  classify-posts.py         join OCR text, classify with an LLM, validate output
  clean-corpus.py           drop empty/group rows, apply adjudications, normalize language
  build_explorer_data.py    export the anonymous dataset the explorer reads
taxonomy/POST-TAXONOMY.md   label definitions, boundary rules, output schema
data/sample/                synthetic posts and example outputs (no real creators or posts)
demo/                       the public case study and explorer
docs/evaluation.md          how label accuracy was measured
tests/test_pipeline.py      offline checks on the synthetic sample
```

## Run it

The cleaning, joining and export steps use only the Python standard library (3.10+).

```sh
# 1. Join raw posts with OCR text
python3 pipeline/classify-posts.py prepare-corpus --sample

# 2. Classify (calls the OpenAI API; needs OPENAI_API_KEY)
cp .env.example .env   # then put your key in .env
python3 pipeline/classify-posts.py run-corpus --sample

# 3. Check the stored labels against the schema
python3 pipeline/classify-posts.py validate-output --sample

# 4. Clean, then export the anonymous explorer dataset
python3 pipeline/clean-corpus.py --sample
python3 pipeline/build_explorer_data.py work/sample-posts-clean.json --sample -o work/sample-explorer-data.json

# 5. Open the explorer
python3 -m http.server 8000 --directory demo
```

Drop `--sample` to run on the full corpus: put raw scraper output in `data/posts/` and OCR outputs in `work/`.

The OCR scripts call a compiled Swift runner and only work on macOS:

```sh
swiftc pipeline/vision-ocr.swift -o work/vision-ocr
python3 pipeline/ocr-post-images.py
```

Run the offline tests:

```sh
python3 -m unittest discover -s tests -v
```

## Data and privacy

- The raw corpus, creator roster and post captions are **not** included. Creator names, captions and links were left out of the public explorer on purpose.
- `data/sample/` is entirely synthetic: placeholder authors, invented captions, `example.com` links.
- `demo/data.json` is the same anonymous dataset the live portfolio page serves.
- Manual adjudication decisions from the original run were keyed to real post IDs and are withheld; `clean-corpus.py` loads them from `data/adjudications.json` if present.

## Limits

- Public posts show observed engagement, not conversion or revenue.
- 90% content-type accuracy means aggregate findings are directional, not audited facts.
- The OCR scripts depend on Apple Vision and do not run on Linux.
