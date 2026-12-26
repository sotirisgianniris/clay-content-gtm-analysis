# How label accuracy was measured

1. **Taxonomy derivation.** 355 posts were sampled from the 10,210-post corpus, capped at 10 per author, stratified across engagement terciles, with rare formats topped up. Three disjoint slices of about 118 posts were read independently, and 13 content types appeared in all three readings.
2. **Calibration.** 100 posts from that same derivation sample were classified and reviewed. This tuned boundaries; it is not an accuracy measurement.
3. **Blind holdout.** A fresh 100-post sample was drawn from posts that were not in the derivation sample or earlier tests, with format quotas (40 image, 35 text/link/poll, 15 video, 10 carousel) and a per-author cap. OCR text was joined for image posts and carousels.
4. **Review.** Every holdout row was reviewed by hand against the taxonomy definitions. Content-type accuracy was **90%**.

Output guardrails that support this:

- The response must match a strict JSON schema; enum values outside the taxonomy are rejected.
- Result IDs must match the input batch exactly, with no missing or duplicate rows.
- Each label carries an evidence excerpt that must be an exact contiguous quote from the visible caption or attachment text. A paraphrased excerpt is replaced by the closest exact source sentence and flagged `evidence_repaired`.
- Low-confidence labels and labels whose attachment text is missing must state an uncertainty reason.

Aggregate content-type findings should be read as directional.
