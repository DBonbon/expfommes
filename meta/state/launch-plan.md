**CANVAS CONTEXT — v1.0 — FULL PLAN**

---

**FOMMES LAUNCH PLAN**
**Target: June 1, 2026**
**Daily commitment: 6h/day**
**Total available: 84h over 14 days**

---

**WORKSTREAMS**

1. **PLAN** — Defines launch criteria, g-day targets, acceptable levels, daily structure
2. **WEBSITE CONTENT** — Structuring fommes.org to launch-acceptable level
3. **CODE** — Wagtail + Next.js, production on Render + Vercel, latency, features
4. **OUTREACH** — Legal entity, university students, pitch, roadmaps. Experts post-launch.

---

**CODE WORKSTREAM**

| Item | Low | High | Status | When |
|---|---|---|---|---|
| Infrastructure | 0 | 0 | ✅ done | — |
| Testing must-work list | 1h | 1h | this week | Wednesday |
| Testing execution | 2h | 2h | this week | Wed–Fri |
| Frontend latency | 2h | 4h | this week | Thu |
| Admin latency | 1h | 3h | culprit likely found | Fri |
| Group pages | 3h | 4h | good-to-have #1 | Week 2 |
| Member search | 3h | 6h | good-to-have #2 | Week 2 if time |
| Site search | 4h | 8h | droppable | post-launch |
| **Subtotal** | **16h** | **28h** | | |

**refs:** admin latency `07a8ffe0`, member search `ffbc9ded`

---

**CONTENT WORKSTREAM**

**Launch-required sections:**

| Section | State | Priority |
|---|---|---|
| Homepage | needs work | own session, last |
| About | needs work | high |
| Irreversible | needs work | high |
| Manas | needs work | high |
| Knowledge | needs work | high |
| Voices | needs work | high |
| Tools | needs work | high |
| Out of the box | mostly in place | light work |
| Dedicated tools | mostly in place | light work |
| Website | mostly in place | light work |

| Item | Low | High | Notes |
|---|---|---|---|
| Page mapping + state estimation | 0 | 4h | tomorrow |
| Launch-critical vs. wait decisions | 0 | 2h | tomorrow |
| Content algorithm setup | 0 | 1h | define once with Claude |
| First draft — 20 priority pages | 5h | 8h | ~10 already in good shape |
| Governance decision | 0 | 3h | pre-launch decision only |
| Governance execution | — | — | post-launch |
| Second draft — 10 pages top-down | 4h | 6h | sweet spot |
| Homepage | 2h | 4h | dedicated session, week 2 |
| **Subtotal** | **17h** | **26h** | |

**Content algorithm:** skeleton → style definition with Claude → scale to paragraph → first draft → second draft top-down
**Reduction order:** 3rd generation pages → 2nd → 1st → homepage
**Key risk:** ⚠️ governance if pulled into pre-launch scope

---

**OUTREACH WORKSTREAM**

**Dependency map:**
```
Code + Content (initial) → Student needs → University proposal
Code + Content (initial) → Fommes pitch → Oral pitch
Code + Content (structure) → Roadmaps → Activist engagement (post-launch)
```

| Item | Low | High | When | Notes |
|---|---|---|---|---|
| University contact | 1h | 2h | tomorrow, first | before content mapping |
| Activist list mapping | 2h | 2h | week 1 | ref `69fe4742` |
| University proposal | 1.5 days | 2 days | week 2 | after initial content |
| Student pitch per discipline | 40min | 1h | week 2 | follow-up of fommes pitch |
| Legal entity — association | 4h | 6h | outside 6h/day | target sign May 25th |
| Oral pitch — fommes core <90 sec | 4h | 5h | week 2 | first usable version |
| Oral pitch — student version | 2h | 4h | week 2 | small regular chunks |
| Roadmap: community + milestones | 2h | 3h | week 2 | after content structure |
| Roadmap: tech + content flow | 2h | 3h | week 2 | after content structure |
| Activist engagement prep | TBD | TBD | post-launch | experts after students |
| **Subtotal** | **17h** | **29h** | | |

**Association micro-plan:**
- Contact person 3 this week
- If person 2 + 3 unavailable → find person 4
- All conversations done by Friday May 23rd
- Documents signed: **Sunday May 25th** ✅
- Gives legal structure before week 2 outreach activities

---

**ESTIMATE SUMMARY**

| Workstream | Low | High |
|---|---|---|
| Code | 16h | 28h |
| Content | 17h | 26h |
| Outreach | 17h | 29h |
| **Total** | **50h** | **83h** |

- **Low = launch minimum** (no good-to-haves)
- **High = launch + all good-to-haves**
- **Sweet spot ~65h → ~19h buffer**
- **84h available**

**Sweet spot decisions:**
- Code: group pages ✅, member search optional, site search dropped
- Content: 10-page second draft
- Outreach: roadmaps after university proposal

---

**LAUNCH CRITERIA — what "good enough" means**

| Workstream | Minimum for launch |
|---|---|
| Code | Stable, tested, latency verified, admin latency resolved |
| Content | Homepage done, 9 required sections complete, governance decision made |
| Outreach | University contact made, proposal drafted, association signed, fommes pitch written + oral, student pitch ready |
| Governance | Decision only pre-launch, execution post-launch |
| Experts/activists | Post-launch, students are phase 1 |

---

**14-DAY SCHEDULE**

**WEEK 1 — May 19–23: Foundation**

| Day | Focus | Hours | Output |
|---|---|---|---|
| Mon May 19 | University contact + content mapping start | 6h | University criteria known, mapping started |
| Tue May 20 | Content mapping complete + algorithm setup + first drafts start | 6h | 20 priority pages identified, algorithm set, first 3–5 pages drafted |
| Wed May 21 | Testing must-work list (1h) + testing execution (2h) + first drafts | 6h | Must-work list done, testing complete, ~8–10 pages drafted |
| Thu May 22 | Frontend latency check (2–4h) + first drafts continue | 6h | Latency verified, ~15 pages drafted |
| Fri May 23 | Admin latency fix (1–3h) + first drafts complete | 6h | All 20 pages at first draft, latency resolved |
| Sun May 25 | Association documents signed | outside 6h | ✅ Legal entity created |

**Week 1 target: code health confirmed, all 20 pages at first draft, legal entity signed**

---

**WEEK 2 — May 26–30: Build toward launch**

| Day | Focus | Hours | Output |
|---|---|---|---|
| Mon May 26 | Second draft top-down start + group pages (code) | 6h | Homepage second draft started, group pages done |
| Tue May 27 | Second draft continues + university proposal start | 6h | 5 pages second draft done, proposal v1 drafted |
| Wed May 28 | Second draft continues + oral pitch first session | 6h | 10 pages second draft done, pitch first version |
| Thu May 29 | Homepage dedicated session + roadmaps | 6h | Homepage done, roadmaps drafted |
| Fri May 30 | Buffer + loose ends + final checks | 6h | Everything launch-ready |

**June 1st: 🚀 Launch**

---

**KEY RISKS**

| Risk | Likelihood | Mitigation |
|---|---|---|
| Testing finds significant bugs | Medium | Address immediately week 1, adjust timeline if needed |
| High-end estimates across board | Low-medium | Sweet spot targeting leaves 19h buffer |
| Governance pulled pre-launch | Low | Decision only, execution post-launch |
| Association signing delayed | Low | Backup person 4 identified if needed |
| Content mapping reveals more than 20 pages needed | Low | Reduction strategy contains this |

---

**NAVIGATION — global ↔ local plans**

- **This CC** = global plan, updated on request, append-only
- **Per-workstream detail** = referenced chats (`07a8ffe0`, `ffbc9ded`, `69fe4742`) + new chats as needed
- **Daily check-in** = at start of each session, note which workstream, which items, flag if estimate is drifting
- **Weekly review** = end of week 1 (May 23rd), reassess week 2 schedule based on actuals

---

**UNKNOWNS ALGORITHM**

For any item that is a structural unknown (don't know how to approach it):
1. **Time-box a diagnostic session** — max 2–3h
2. **Output must be:** either a plannable item with estimate, or a decision to drop
3. **Never leave an unknown open** — convert or drop before it hits the schedule
4. **Flag immediately** if an unknown appears mid-week — reassess buffer