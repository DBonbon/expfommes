# FOMMES — Dedicated Tools Dev Cost Estimation

*Public good offer — honest market-rate reference*

---

## Rate Calibration

| Rate type | Hourly rate | Context |
|---|---|---|
| NGO / indie freelancer | €30–50/hr | Discounted or volunteered |
| Mid freelancer | €65/hr | Reference rate used below |
| Senior freelancer (W. Europe) | €80–100/hr | Realistic market |
| Small agency | €120–150/hr | Full market rate |

> The market value column below uses **€120/hr** (agency rate) as the benchmark for what these tools would cost if commissioned commercially.

---

## Tool-by-Tool Estimate

*(at €65/hr reference rate — adjust multiplier for your actual rate)*

---

### 1. Search & Campaign Data Fetcher
**What it does:** Parametric search across published content — filter by topic, tag, geography, date. Returns structured results for campaign use.

**Complexity:** Medium

| | Hours | At €65/hr | Market value (€120/hr) |
|---|---|---|---|
| Low estimate | 20 hrs | €1,300 | €2,400 |
| High estimate | 40 hrs | €2,600 | €4,800 |

**Edge cases:**
- If cross-site or external data is needed, add API integration layer (+15–30 hrs)
- Wagtail search is built-in — but custom faceted filtering needs extra work
- Pagination + debouncing + mobile UX often doubles naive estimate

---

### 2. Awareness Quizzes
**What it does:** JS quiz engine: multiple choice, true/false, scored or educational mode. Embeddable per campaign page.

**Complexity:** Medium

| | Hours | At €65/hr | Market value (€120/hr) |
|---|---|---|---|
| Low estimate | 25 hrs | €1,625 | €3,000 |
| High estimate | 55 hrs | €3,575 | €6,600 |

**Edge cases:**
- Results storage/analytics adds 15–20 hrs if aggregate data is needed
- Share-to-social on result screen is technically simple but requires og:image generation
- Wagtail quiz block creation (CMS-editable questions) adds ~20 hrs vs. hardcoded

---

### 3. Gender-Free Dictionary
**What it does:** User-submittable word entries with definition, motivation, etymology. Admin moderation queue. Display in styled dictionary format.

**Complexity:** High

| | Hours | At €65/hr | Market value (€120/hr) |
|---|---|---|---|
| Low estimate | 40 hrs | €2,600 | €4,800 |
| High estimate | 80 hrs | €5,200 | €9,600 |

**Edge cases:**
- User submission + moderation workflow is the core complexity — not the display
- Wagtail snippet model for terms is clean, but front-end submission form needs custom Django view or API endpoint
- Spam/abuse surface: requires moderation queue, possibly CAPTCHA
- If multilingual (terms in multiple languages), complexity doubles

---

### 4. Word Cloud / Image Mask Generator
**What it does:** User uploads image, defines mask zone, selects word list, generates stylized word cloud image for social sharing.

**Complexity:** High

| | Hours | At €65/hr | Market value (€120/hr) |
|---|---|---|---|
| Low estimate | 60 hrs | €3,900 | €7,200 |
| High estimate | 120 hrs | €7,800 | €14,400 |

**Edge cases:**
- Core dependency: wordcloud2.js or Python wordcloud library — test first, both have mask quirks
- Client-side (Canvas API) vs. server-side (Python PIL) is a major fork — server-side is more reliable but needs a worker queue
- Image upload + resize + CORS + storage is a significant surface
- Social output (exact px for Instagram/Twitter) requires precise canvas export — finicky
- **This is the highest-risk tool: prototype the mask + export pipeline before scoping**

---

### 5. Lipsync / Short Clip Creator
**What it does:** Users record or upload short video, add auto-synced text overlay or audio track, export for social media.

**Complexity:** High

| | Hours | At €65/hr | Market value (€120/hr) |
|---|---|---|---|
| Low estimate | 80 hrs | €5,200 | €9,600 |
| High estimate | 180 hrs | €11,700 | €21,600 |

**Edge cases:**
- This is the most complex tool in the suite — treat as a mini-product
- Browser-based video processing (WebCodecs / ffmpeg.wasm) is possible but heavy and slow on mobile
- Server-side ffmpeg is more robust but requires async job queue (Celery + Redis or similar)
- Lipsync specifically (auto-align speech to mouth movement) requires ML model — significant scope jump
- If "lipsync" means text-on-video with timing, that's more feasible but still 80–120 hrs
- File size limits, storage costs, and export time must be designed in from day one

---

### 6. Small Campaign Games
**What it does:** Simple browser games: word sorting, myth vs. fact, image association. Lightweight, educational, shareable.

**Complexity:** Medium

| | Hours | At €65/hr | Market value (€120/hr) |
|---|---|---|---|
| Low estimate | 30 hrs | €1,950 | €3,600 |
| High estimate | 70 hrs | €4,550 | €8,400 |

**Edge cases:**
- Per-game estimate: 15–35 hrs each — budget is per game, not for the category
- Shared game engine reduces cost for game #2 onwards
- Score persistence and leaderboard adds 15–20 hrs
- Accessibility (keyboard nav, screen reader) for games is often skipped — decide upfront

---

### 7. Shared Infrastructure
**What it does:** Auth (if tools are member-only), shared API layer, analytics events, mobile-responsive shell, deployment pipeline for tool branch.

**Complexity:** Medium

| | Hours | At €65/hr | Market value (€120/hr) |
|---|---|---|---|
| Low estimate | 30 hrs | €1,950 | €3,600 |
| High estimate | 60 hrs | €3,900 | €7,200 |

**Edge cases:**
- If tools are public (no login), this drops significantly
- If tools share one Wagtail branch and Next.js routing, infra is mostly already in place
- Per-tool analytics (who used what, conversion rates) is invisible work that takes real time

---

## Full Suite Summary

| | Hours | At €65/hr | Market value (€120/hr) |
|---|---|---|---|
| Low estimate | 285 hrs | €18,525 | €34,200 |
| High estimate | 605 hrs | €39,325 | €72,600 |

> **What to tell them:** "You're receiving a suite of dedicated campaign tools worth €34,000–€72,000 in market-rate development — delivered as a contribution to the cause."

---

## Build Options

| Approach | Scope | Cost at €65/hr |
|---|---|---|
| **Recommended — Phase by phase** | Start with quiz + dictionary, validate, then build next. Lower risk, feedback improves later tools. | €7,150–€17,225 (first phase) |
| **Full suite, one sprint** | All tools in sequence over one contract. Higher coordination, coherent architecture. | €18,525–€39,325 |
| **Conservative — Wagtail-native only** | Search + quiz + dictionary only. Skip wordcloud, lipsync, games. Reliable and maintainable. | €5,525–€11,375 |
| **Hybrid — outsource heavy tools** | Use existing SaaS (Canva API, Kapwing embed) for media tools. Build only data + quiz + dictionary custom. | €4,550–€9,750 |

---

## Key Risks to Flag Upfront

1. **Mobile first** — these tools will be used on phones by activists in the field. Any tool involving file upload, canvas, or video must be tested on mid-range Android before it's promised.
2. **Wordcloud mask pipeline** — looks simple, often eats two weeks. Prototype before committing scope.
3. **Lipsync definition** — if it means actual facial animation to audio, that's ML territory and should be an integration or dropped. If it means synced text overlay, it's buildable.
4. **Moderation surface** — the dictionary requires a real moderation workflow. Spam/abuse is not optional to design for.
5. **Multilingual** — if any tool needs to work in multiple languages, scope roughly doubles for that tool.

---

*Estimation methodology: hours based on solo senior freelancer working in an existing Wagtail/Next.js codebase. Does not include design (assumed provided), content, or ongoing maintenance. Market rate benchmark: €120/hr (small agency, Western Europe).*