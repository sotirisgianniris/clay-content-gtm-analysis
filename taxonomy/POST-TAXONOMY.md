# LinkedIn post taxonomy — derived registry

> **Status: v1.1 boundary clarification 2026-09-22.** Derived from 355 real posts, bottom-up,
> then calibrated against 100 posts from that same derivation sample. This is not an independent
> holdout or an accuracy measurement. Reopen only when the full-corpus `other`
> review or measured inter-rater disagreement shows a repeatable missing class or broken boundary.
> This registry covers LinkedIn posts. It was built bottom-up: analyse the posts first, give
> every type a written definition, include fallbacks, and do this for every dimension.

## How it was derived

355 posts sampled from the 10,210-post corpus — capped at 10 per author so six high-volume
accounts could not define the registry, stratified across engagement terciles, with rare formats
topped up. Split into three disjoint slices of ~118 and read by three independent agents that
could not see each other's output. Agreement between them is the evidence the registry is real
and not one model's framing.

**Convergence:** 13 types appeared independently in all three readings. Five appeared in one or
two. The tail was still producing roughly 2 new types per 118 posts, so the common core is solid
but this is **not fully saturated** — expect 1-3 more types when applied at full corpus scale.

---

## The headline finding

All three readings independently measured the same shape, from different posts:

| | Slice 1 | Slice 2 | Slice 3 |
| --- | --- | --- | --- |
| Promotional / no transferable content | 45% | 37% | 38% |
| Contains a reusable method | 29% | — | 25% |
| Opinion without evidence | — | 34% | 22% |
| **Carries a number the author generated** | **4%** | — | **3%** |

**The ecosystem promotes itself more than it teaches, and almost never shows its work.** Slice 1
found only 2 posts in 119 that stated a sample size. That is the opening for an evidence-led content argument: in a category this thin on evidence, evidence is the differentiator.

---

## Primary dimension — CONTENT TYPE

One value per post. Classify by **what the lead and the majority of the body do**, not by the CTA
in the last line. Almost every post has a promotional tail; the tail never decides the type.

### Tier A — teaches something reusable

**1. `workflow_teardown`**
A reproducible build. Names at least two specific tools and states what each does in sequence, so
a reader could rebuild it. A list of optional tools by company stage is a `framework` if its
stages are defined, not one workflow. A single-tool procedure with manual tactics is
`tactical_advice`. If the method is withheld behind a gate, it is `lead_magnet_drop`.
Count literal named products only. Domains, inboxes, AI, email and manual actions are not named
tools. Before assigning this type, identify two product names and each product's sequential job.

**2. `tactical_advice`**
Do-this/don't-do-this instruction about copy, sequencing, targeting or positioning, applied by
hand. Two or more discrete executable actions, but **no tool chain**. If the enumerated items are
criteria or claims rather than actions, it is `pov_argument`.

**3. `framework`**
Introduces a named model, taxonomy or analogy as the payload — "Revenue Tornado", a four-layer
signal taxonomy. Gives a label and explains its parts, rather than steps to execute.
*Weakest boundary in the registry: framework vs tactical_advice vs pov_argument. Tie-break — a
name alone is insufficient. Use `framework` only when the post defines at least two components or
dimensions of the named model. If the payload is executable actions, use `tactical_advice`; if it
is a claim with reasons, use `pov_argument`.*

**4. `results_proof`**
The spine is a quantified outcome the author produced, appearing in the first few lines and
attributed to identified work. Tie-break against `company_hype`: numbers present = proof;
"we booked a call with a big logo" with no numbers = hype.
An unnamed client still qualifies when the author explicitly attributes the result to their own
work and states the measured outcome. Identity affects `proof_mechanism`, not `content_type`:
use `named_client_with_numbers` only when the client is named; otherwise use
`self_reported_number` or `stated_sample_size` as applicable. A general market statistic or a
number borrowed from someone else does not qualify as `results_proof`.

**5. `tool_review`**
Evaluates or recommends named tools without teaching a procedure. Output is a buy/use verdict or
a stack list.

**6. `artifact_teardown`**
Critiques one specific real asset — a cold email received, a competitor's lifecycle flow. A single
identifiable artifact is shown or quoted and assessed.

### Tier B — asserts without evidence

**7. `pov_argument`**
Asserts something is true about the market, the craft or the industry. Core is a claim plus
reasoning, with no reproducible steps and no outcome metrics. Often "everyone says X, actually Y".
*Consistently the largest single category in all three readings.*

### Tier C — promotes

**8. `product_announcement`**
A named product and what it now does are the subject; the reader's action is to try it. Covers the
author's own employer, a partner, or a third party — `speaker_position` disambiguates which.
A free author-built tool or community is still a `product_announcement` when the post explains
what the product does and asks the reader to use it. Free versus paid does not decide the type.
A pricing remark or affiliate discount alone is not enough: the capability must be explained.

**9. `own_launch_or_pitch`**
Sells something commercial belonging to the author: agency, coaching, course, a new offer, a
sponsored placement. After reading, there is a specific thing to buy, book or request.
Use this instead of `product_announcement` when the main action is to hire, book or purchase from
the author and product mechanics are secondary or absent.

**10. `lead_magnet_drop`**
The asset *is* the post — template, list, guide, dataset — released via a gate. Test: strip the
offer and no teaching remains. If the body teaches and then gates a bonus, it is Tier A.
The asset must be a bounded piece of content or data obtained through a gate. A usable standalone
tool, app or community is `product_announcement`; a paid course or service is
`own_launch_or_pitch`.
An inventory of what a gated asset contains does not disclose the method itself.

**11. `owned_media`**
Routes to the author's recurring property: podcast, newsletter, video series, course. The payload
lives in the episode, not the post.

**12. `event`**
A dated event is the subject — promotion with an RSVP, or a recap of one that happened.

**13. `hiring`**
An actual open role, an #OpenToWork appeal, or the author's own new job. A joke about
"hiring" pets or mock team titles is not an open role; classify the visible payload instead.
Generic website navigation such as “careers” is not evidence of an open role. Require the caption
or substantive attachment copy to name a real vacancy, invite applications, state #OpenToWork,
or announce the author's own job.

### Tier D — no transferable content

**14. `company_hype`**
The subject is the author's or their employer's standing: funding, valuation, awards, retreats,
certifications, office openings, partner appreciation. No product mechanics, no takeaway, no role.
Third-party funding or valuation is not the author's `company_hype`: use `pov_argument` if there
is an argued market takeaway, or `quip_filler` for brief praise.

**15. `audience_question`**
Exists to elicit replies. A poll, an open question, a help request. The post asks more than it
states; the author's own position is absent or one line.

**16. `personal_narrative`**
The author's life outside work output — family, travel, health, a career hiatus. Test: the
narrative stays intact if the bolted-on business paragraph is deleted.

**17. `quip_filler`**
Under roughly 50 words of the author's own substance: a joke, a meme, a reaction, a nod to
someone else's post, a bare teaser. No claim, no method, no offer. Absorbs praise/shoutout posts.

**18. `other`**
Explicit fallback. Off-domain or unclassifiable. At sample scale this held recycled third-party
business stories, political endorsements, and group-moderation notices. **Review its contents
after every classification run — a cluster here is a missing type.**
An off-domain post remains `other` even if it teaches a method unrelated to GTM.

---

## Secondary dimensions

All three readings independently insisted the gate mechanic must be **separate** from content
type, because gates appear inside every type. Two agents also independently proposed proof
mechanism. Recording them separately is not optional.

**`extraction_mechanic`** — how the reader is asked to obtain the thing.
`none` · `comment_keyword_gate` · `dm_keyword_gate` · `engagement_gate` (like+follow+comment,
sometimes capped: "first 30 people") · `connect_required` · `link_in_comments` · `in_post_link` ·
`owned_channel_subscribe` · `service_pitch_footer` (a fixed services block appended to unrelated
teaching) · `soft_dm`.

Record exactly one value. When several appear, use the mechanic that controls access to the main
payload. Precedence: `engagement_gate` (requires multiple actions) → `comment_keyword_gate` →
`dm_keyword_gate` → `connect_required` → `owned_channel_subscribe` → `link_in_comments` →
`in_post_link`. Use `service_pitch_footer` only for a separable commercial signature appended to
otherwise complete content. Use `soft_dm` only for an ungated invitation to discuss the post or
ask for help; if the DM requests a resource keyword, it is `dm_keyword_gate`, and if it sells the
author's service, it is `service_pitch_footer`.

Measured against the full corpus, this predicts engagement far better than content type does:
comment-keyword gates average **166.9 comments against a 21.2 baseline — 7.9x**. `link_in_comments`
runs *below* baseline at 9.6, so it is link placement to dodge the algorithm's outbound-link
penalty, **not** a lead-magnet mechanic. Do not merge the two. See `lead-magnets.csv`.

**`proof_mechanism`** — `none` (dominant) · `self_reported_number` · `stated_sample_size` ·
`screenshot_of_artifact` · `named_client_with_numbers` · `third_party_citation`.
Separates a real finding from an identically-shaped assertion. Only 2 posts in 119 stated a sample.
Record exactly one value. Use the strongest available evidence in this order:
`named_client_with_numbers` → `stated_sample_size` → `screenshot_of_artifact` →
`third_party_citation` → `self_reported_number` → `none`. A screenshot counts only when its
contents are available to the classifier; do not infer it from a caption such as "screenshots
below."

**`content_visibility`** — whether the classifier can see the post's substantive payload.
`complete_in_caption` · `attachment_text_available` · `attachment_text_missing`.
Use `attachment_text_available` when extracted slide or image text is included in the input. Use
`attachment_text_missing` when the caption points to an image, document or carousel that appears
to hold material content but that content is absent. In that case classify the visible caption
conservatively, lower confidence, and state the missing attachment in `uncertainty_reason`.
Do not assign `quip_filler` solely because an unavailable attachment contains the likely payload.

**Author relationship fields are registry joins, not model classifications.** Join each post to
`experts.csv` by author identity before aggregation. `clay_employment_status` is one of
`current_employee` · `former_employee` · `former_contractor` · `no_employee_evidence` ·
`unresolved`, supported by `clay_employment_start`, `clay_employment_end`,
`clay_employment_evidence`, and `clay_employment_confidence`. The status must be evaluated against
the post date and stored as `clay_employment_status_at_post`: a present-day former employee may
have been a current employee when an older post was published. Partners, creators and certified
experts are not Clay employees unless employment
evidence exists. The post classifier must not infer employment from pronouns, praise or product
knowledge.

**`clay_mentioned`** (boolean) — 28.8% corpus-wide. Both slice readings put it near 31-35%,
concentrated in build demos, ecosystem news and events. One agent's phrasing: the ecosystem posts
*about* Clay more than it teaches *with* Clay. Worth testing at full scale.

**Flags:** `paid_placement_disclosed` (`#ad`, `#sponsored`, `#LinkedInPartner`, "paid
partnership", or equivalent explicit disclosure) · `language` (corpus includes French and Spanish
posts) · `suspected_generated`
(one post had raw Markdown `##` headers surviving into the body) · `author_is_group`
(10 posts of 10,210 are group posts carrying `author.type: company`, not a person).

`paid_placement_disclosed` records only what is visible in the available post text. `false` means
"no paid-placement disclosure was found"; it never means "confirmed unpaid." Undisclosed or
off-platform commercial arrangements cannot be determined from this dataset.

---

## Calibration output contract

The classifier receives this taxonomy plus up to 20 posts. It returns data only: no memo, totals
or prose outside the JSON object. Every input post must produce exactly one result, in input order.
The same post ID may not appear twice. The classifier must not invent evidence from an unavailable
image, document, link or comment. `evidence_excerpt` must be an exact, contiguous quote from the
visible caption or attachment text, supporting the primary content type. Do not paraphrase or
quote metadata. If the visible text is empty, use an empty excerpt and low confidence.

```json
{
  "type": "object",
  "additionalProperties": false,
  "required": ["taxonomy_version", "results"],
  "properties": {
    "taxonomy_version": {
      "type": "string",
      "enum": ["v1.1-2026-09-22"]
    },
    "results": {
      "type": "array",
      "minItems": 1,
      "maxItems": 20,
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": [
          "id",
          "content_type",
          "extraction_mechanic",
          "proof_mechanism",
          "clay_mentioned",
          "content_visibility",
          "paid_placement_disclosed",
          "language",
          "suspected_generated",
          "author_is_group",
          "confidence",
          "evidence_excerpt",
          "uncertainty_reason"
        ],
        "properties": {
          "id": {"type": "string"},
          "content_type": {
            "type": "string",
            "enum": [
              "workflow_teardown", "tactical_advice", "framework", "results_proof",
              "tool_review", "artifact_teardown", "pov_argument", "product_announcement",
              "own_launch_or_pitch", "lead_magnet_drop", "owned_media", "event", "hiring",
              "company_hype", "audience_question", "personal_narrative", "quip_filler", "other"
            ]
          },
          "extraction_mechanic": {
            "type": "string",
            "enum": [
              "none", "comment_keyword_gate", "dm_keyword_gate", "engagement_gate",
              "connect_required", "link_in_comments", "in_post_link",
              "owned_channel_subscribe", "service_pitch_footer", "soft_dm"
            ]
          },
          "proof_mechanism": {
            "type": "string",
            "enum": [
              "none", "self_reported_number", "stated_sample_size", "screenshot_of_artifact",
              "named_client_with_numbers", "third_party_citation"
            ]
          },
          "clay_mentioned": {"type": "boolean"},
          "content_visibility": {
            "type": "string",
            "enum": [
              "complete_in_caption", "attachment_text_available", "attachment_text_missing"
            ]
          },
          "paid_placement_disclosed": {"type": "boolean"},
          "language": {"type": "string"},
          "suspected_generated": {"type": "boolean"},
          "author_is_group": {"type": "boolean"},
          "confidence": {"type": "string", "enum": ["high", "medium", "low"]},
          "evidence_excerpt": {"type": "string", "maxLength": 200},
          "uncertainty_reason": {"type": ["string", "null"]}
        }
      }
    }
  }
}
```

Validation is mechanical before any aggregate is accepted:

1. `results.length` equals the number of input posts.
2. Result IDs exactly equal input IDs, in the same order, with no duplicates.
3. Every required field is present and every enum value is valid.
4. `uncertainty_reason` is non-null for `low` confidence and for
   `attachment_text_missing`.
5. Each single-select dimension totals to the input row count.
6. Only invalid or missing rows are retried; valid rows remain unchanged.

## V1 calibration decision

The 100-post calibration passed the structural contract: 100 results, 100 unique IDs, exact input
order, and every single-select dimension summing to 100. Manual review covered every row below
high confidence.

- Two carousels had extracted slide text that had not been included in the first classifier input.
  After joining that text, one changed from `pov_argument` to `framework` with a
  `dm_keyword_gate`; the other remained `tactical_advice` and gained its visible
  `link_in_comments` mechanic. Both are now high-confidence and
  `attachment_text_available`.
- The INBOUND Clay-build contest is high-confidence `event`; an RSVP link is not required when
  the event itself is plainly the subject.
- Eight image/video-dependent rows remain medium or low confidence because their attachment
  payload is genuinely unavailable. Their uncertainty is an input limitation, not a taxonomy
  failure, and they stay reviewable rather than being promoted to high confidence.

**Freeze decision:** the calibration exposed an attachment join defect but no repeatable missing
content type or extraction mechanic. V1 is therefore frozen for the guide/template pass and the
full post run. This freezes the operating schema, not its measured accuracy. Review all `other`
rows and all low-confidence rows after that run before accepting aggregate claims, and use a fresh
holdout if an accuracy estimate is needed.

---

## Known weaknesses, stated rather than hidden

- **Not saturated.** New types were still appearing at ~2 per 118 posts. Budget for revision after
  the first full classification run, and read the `other` bucket.
- **Carousels are unclassifiable from post text alone.** Two agents hit posts whose body was two
  lines with the payload entirely in the slides. Of the 252 carousels, 204 have extracted text and
  48 have no usable text layer and need OCR. Until then, mark those 48
  `attachment_text_missing` rather than treating their captions as complete posts.
- **Tier A/B boundary is genuinely hard.** `framework` vs `tactical_advice` vs `pov_argument` drew
  explicit disagreement from two readers on the same post. Expect inter-rater disagreement here and
  measure it before trusting any Tier A/B ratio.
- **Tier labels carry a judgment.** Calling Tier D "no transferable content" is an editorial
  position. It is an analytical position, so it should be argued, not smuggled in.
