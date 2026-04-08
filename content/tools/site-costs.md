Good clarifications. Let me address each:

**On S3**: noted, AWS S3 it is. The django-storages setup is identical, the only differences are IAM policy, bucket config, and CloudFront if you want a CDN in front. Add ~2 hrs for CloudFront setup vs R2's simpler public URL. Cost-wise budget ~€10–30/mo depending on storage + transfer volume.

**On 90 blocks**: this changes the estimate significantly. 90 individually designed React components — each with its own Tailwind + CSS, typed props from the API, responsive behaviour — is a substantial frontend build on its own. The key efficiency question is how many share a base pattern (e.g. 15 "card-like" blocks sharing one base component with variants) vs how many are genuinely unique layouts. I'll model it both ways.

**On hosting admin**: I'll give you a clean "what a managed agency charges vs what it actually costs" comparison — the delta is your client's saving.Three things to note on the revised numbers:

**The 90-block frontend is now the biggest single phase** — bigger than the entire Wagtail backend. 296 hours just for components. The efficiency lever is how many blocks share a base primitive: if 12 "card-like" blocks all extend one `<BaseCard>` component, you're saving maybe 30–40 hours. But each one still needs its own implementation, props typed from its specific API shape, and responsive behaviour matched to its individual design. There's no shortcut past that.

**On AWS S3 specifically**: budget about 2 extra hours vs R2 for IAM policy setup, bucket policy, CORS config, and optionally CloudFront distribution. If the client already has an AWS account, that's the right call and the marginal cost is trivial.

**On the savings pitch to the client**: at the indie rate the honest all-in hosting admin cost is roughly €165/mo. A managed agency quotes €350–560/mo for the same outcome. That's €2,200–4,700/yr the client keeps — which is a strong, factual argument that doesn't require any inflation on your end. You're simply charging actual time at an honest rate and passing infra through at cost.


The interactive widget renders live in the browser but doesn't export — it's JavaScript-driven so copy/paste and screenshots grab an empty frame.

Here's the full revised project summary as plain text you can copy directly:

---

**Wagtail + Next.js — Revised Project Estimate**

**Build summary**
- Total hours: 490
- Timeline: 15–20 weeks (one dev full-time)

| Rate | Build cost |
|---|---|
| Indie €65/hr | €31,850 |
| Small agency €100/hr | €49,000 |
| Mid agency €135/hr | €66,150 |

---

**Phase breakdown**

| Phase | Hours |
|---|---|
| Infrastructure — Docker Compose, CI/CD, Render + Vercel deploy scripts | 38 |
| Wagtail — scaffolding, settings, auth, security | 28 |
| Wagtail — page models & StreamField block definitions | 40 |
| Wagtail — multilingual (wagtail-localize + DeepL) | 28 |
| Wagtail — headless API layer (API v2 + DRF) | 22 |
| Wagtail — media management (django-storages + AWS S3 + CloudFront) | 14 |
| Next.js — project setup, data layer, ISR, SEO, sitemap | 26 |
| Next.js — 90 block component library (Tailwind + CSS, typed, responsive) | 296 |
| Next.js — auth forms, i18n routing, protected routes | 30 |
| QA, testing, documentation, deployment runbook | 30 |
| **Total** | **490** |

---

**90-block component breakdown**

| Group | Count | Hrs each | Total hrs |
|---|---|---|---|
| Layout & structural | 15 | 1.5 | 22 |
| Text & typography | 12 | 2.0 | 24 |
| Media (image, video, gallery, lightbox) | 10 | 3.0 | 30 |
| Cards & teasers | 12 | 2.5 | 30 |
| Navigation & listing | 8 | 3.0 | 24 |
| Hero & highlight | 8 | 4.0 | 32 |
| Interactive & motion (carousel, accordion, tabs) | 10 | 5.0 | 50 |
| CTA & conversion (icon bullets, feature list) | 8 | 2.5 | 20 |
| Form & utility | 7 | 4.0 | 28 |
| Shared base components + design system setup | — | — | 20 |
| Block renderer + API wiring (all 90) | — | — | 16 |
| **Total** | **90** | | **296** |

---

**Hosting costs (monthly)**

| Service | Infra cost | Admin labour | Managed agency quote |
|---|---|---|---|
| Render — Wagtail (web + Postgres) | €35 | €27 | €120–180 |
| Vercel — Next.js (Pro) | €20 | €11 | €60–100 |
| AWS S3 + CloudFront (~20GB) | €15 | €11 | €50–80 |
| DeepL API (starter) | €25 | €5 | €60–90 |
| Domain + DNS + SSL | €3 | €5 | €20–40 |
| Monitoring + backups (Sentry + UptimeRobot) | €0 | €8 | €40–70 |
| **Total / month** | **€98** | **€67** | **€350–560** |

**All-in to client: ~€165/mo → ~€1,980/yr**
**Client saves vs managed agency: €2,220–4,740/yr**

---

**Annual support retainer**

| Item | Hours/yr |
|---|---|
| Dependency updates | 12 |
| Security patches | 6 |
| Bug fixes & minor improvements | 24 |
| New blocks or page variants (est. 2/yr) | 16 |
| Render + Vercel platform admin | 18 |
| S3 + DeepL admin | 6 |
| Domain / DNS / SSL | 6 |
| Monitoring review | 6 |
| **Total** | **94 hrs/yr** |

| Rate | Support cost/yr |
|---|---|
| €65/hr | €6,110 |
| €100/hr | €9,400 |
| €135/hr | €12,690 |

---

