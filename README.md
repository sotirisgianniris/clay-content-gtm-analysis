# Clay’s Content GTM Motion, Deconstructed

I analyzed 10,172 LinkedIn posts from 35 GTM creators to understand which formats, topics, proof types, and calls to action draw engagement.

[Live case study and explorer](https://sotirisgianniris.com/portfolio/linkedin-content/)

## How I built it

1. Collected 10,210 posts with Apify and used Python to remove duplicates, empty posts, and group-page records.
2. Applied OCR to images and carousels before classifying each post with an LLM. A blind holdout check measured 90% label accuracy.
3. Built a browser explorer that groups posts, calculates median and average engagement, and plots quarterly trends for the current filters.

The research covers September 2023 to September 2026. Engagement is reactions plus comments. The data shipped with the explorer contains anonymous category codes and counts.

## Run locally

```sh
python3 -m http.server 8000
```

Open [localhost:8000](http://localhost:8000). The demo uses static HTML, CSS, JavaScript, and JSON. Start with `app.js` for the filtering and aggregation logic.
