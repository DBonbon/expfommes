Updated version, with the supplied references kept **inside the relevant entries**.

# Bootstrap Memory

**Project:** Fommes

**Maintained by:** [name]

**Started:** 2026-09-17

**Purpose:** Working record of open questions, evidence, hypotheses, and ruled-out approaches during the pre-institutional / bootstrap phase. Not a governance record. Nothing here is a decision.

---

## Entry types

| Tag       | Meaning                                                                         |
| --------- | ------------------------------------------------------------------------------- |
| `[Q]`     | Question — something to investigate or resolve                                  |
| `[E]`     | Evidence — external source, research, precedent, data                           |
| `[I]`     | Idea — possibility worth retaining                                              |
| `[O]`     | Observation — something noticed during the work                                 |
| `[H]`     | Hypothesis — provisional interpretation or emerging position                    |
| `[R]`     | Requirement candidate — something that may belong in the eventual specification |
| `[REF]`   | Reference — source/resource worth returning to                                  |
| `[ISSUE]` | Problem, tension, ambiguity, dependency or risk                                 |
| `[X]`     | Rejected/dropped — something considered and currently ruled out                 |
| `[S]`     | Supersedes — later thinking replacing an earlier entry                          |
| `[NOTE]`  | Anything useful that does not yet deserve stronger classification               |

Tags describe the entry **now**. They do not determine what it may become later.

---

## Rules

1. One file. All entries appended, never edited in place.
2. Every entry is dated and tagged.
3. To revise an entry, add a new one referencing it by date — original stays untouched.
4. Before starting new work, scan open `[Q]` and all `[X]` entries first.
5. An entry that matures into an actual decision is rewritten fresh in `decisions.md` or as a formal record — it is not moved or promoted in place; the log entry stays as history.
6. Periodic review may prune stale `[Q]`/`[H]`; `[E]` and `[X]` are never pruned.

---

## Log

### 2026-09-17

**[E] — CommunityRule: describe current governance**

CommunityRule explicitly tells communities to start by describing **how they actually operate now**, rather than writing an idealized future constitution.

Reference: [CommunityRule](https://communityrule.info/?utm_source=chatgpt.com)

---

**[E] — W3C: charter, working material and decisions are distinct**

W3C separates this further. A group's **charter** records mission, scope, success criteria, duration, deliverables, milestones, approval process and dependencies. The actual work then happens through discussions/issues/PRs; formal decisions are recorded when the group resolves something.

These systems do **not** produce a formal governance decision for every action.

They distinguish roughly:

**authority/mandate** → what may this person/group do?

**working material** → research, discussion, plans, issues, drafts, meetings

**decision/outcome** → something was actually settled

**standing rule** → a reusable constraint/process was established

---

**[E] — Webpack: Bootstrap Governance**

Webpack explicitly calls its corresponding package **“Bootstrap Governance.”** Once a working group is authorized, it inherits initial governance/contribution/conduct documents and can subsequently change them through its own governance process.

---

**[E] — Cooperative development: deliberation phase**

The temporary steering group repeatedly investigates something, records/finds evidence, presents it, and then makes a **“decision whether to continue.”** Only after feasibility has been established does it move into implementation and permanent institutional structure.

Its sequence is essentially:

**need → investigate → evidence → continue/stop decision → deeper investigation → continue/stop → implementation → permanent institution.**

---

**[Q] — Investigate what the following findings mean for Fommes and its needs**

Status: open

### Finding 1 — First artifact: questions/assumptions, not decisions

Community Canvas is unusually explicit here. Its framework consists of **questions**, with worksheets for answering them. For young communities it deliberately reduces the full 17-theme framework to the **nine questions considered most crucial at the start**.

The authors explain why: a full community design is overwhelming when you're just starting. Their Minimum Viable Community is therefore a **one-page working document that members can update collaboratively over time**.

That gives the current conversation a recognizable artifact type:

**Bootstrap inquiry / working canvas**

It records things such as:

* question being investigated;
* what is already established;
* current hypothesis/possible approaches;
* evidence or precedents found;
* what remains unknown;
* what eventually requires a decision.

**It is not itself a governance Decision.**

That distinction is strongly supported by these sources, although “Bootstrap Inquiry” would be our label, not a standardized industry term.

### Finding 2 — What questions have priority?

Community Canvas provides an actual priority structure rather than an invented list.

Its first four questions are deliberately grouped as foundational:

**Purpose → Audience → Values → Goals/success.**

Then:

**Experience → Roles → Rules → Governance → Communication.**

The authors specifically say questions 1–4 establish the community's foundational DNA; **Experience should begin as a first draft, be tested and changed**; Roles/Rules/Governance need early attention because they have long-term implications; and technology/communication should be kept simple initially rather than becoming an early obsession.

This is important for Fommes because **Purpose and Values are largely already supplied by the Social Contract and Constitution**.

So Fommes does not restart at question 1.

The first major empirical unknown is much closer to:

**Who is this actually for / who are the first participants?**

followed closely by:

**What do they actually do here?**

Community Canvas calls those **Audience** and **Experience**. Its fuller model puts *member identity* at the heart of Identity, followed by selection, joining/leaving, shared experiences, content, roles and rules. Only then does its Structure section deal with longer-term organization, governance, finance, platforms and data.

This is more useful than “write membership policy first.”

Fommes does not yet know enough to write the mature membership policy.

The initial member/participant proposition needs to be understood.

### Finding 3 — Early decisions should therefore be gates, not comprehensive designs

This is perhaps the most useful finding from the cooperative material.

**References for this inquiry:**

[Community Canvas](https://community-canvas.org/?utm_source=chatgpt.com)

[Minimum Viable Community Canvas](https://medium.com/together-institute/introducing-the-minimum-viable-community-canvas-summarizing-the-core-elements-of-a-community-on-1-c7c9bde8ea99?utm_source=chatgpt.com)

[Commons Library — Community Canvas](https://commonslibrary.org/community-canvas/?utm_source=chatgpt.com)

---

**[Q] — Should the first-artifact finding become a Fommes Principle?**

Status: open

Should **“questions/assumptions, not decisions” as the first artifact** be added as a principle in the Fommes Principles list?

Related to: `[Q] — Investigate what the following findings mean for Fommes and its needs`

---

**[Q] — Bootstrap working/inquiry record and portfolio**

Status: open

**What should be in the bootstrap working/inquiry record itself, and how do organizations manage a portfolio/backlog of these questions so the Steward knows what to investigate first, second and later without prematurely turning them into governance?**

---

**[Q] — Next learning step**

Status: open

**What must exist to enable the next learning step?**

---

**[I] — Minimum bootstrap project state**

Possible minimum starting state:

1. **Backlog** — everything currently known to require work: membership space, governance infrastructure, leadership formation, public space, handover, etc. These are work areas, not solutions.
2. **Issues** — concrete questions/problems discovered under those areas. Each becomes a unit that can be investigated and closed.
3. **Current state** — what already exists and is usable. This prevents repeatedly reopening settled foundations or infrastructure.
4. **Dependencies** — which issues require another issue to be resolved first. This is what produces the working order.
5. **Decisions** — when work on an issue results in an authoritative choice, it enters the existing Governance Registry.
6. **Roadmap / milestones** — a small number of observable bootstrap stages. Issues are assigned to the stage they enable.

---

**[Q] — Bootstrap/formation methodologies**

Status: open

Investigate **bootstrap/formation methodologies**, particularly:

* cooperative incubation;
* organizational capability/design methods;
* institutional design;
* community incubation.

Relevant starting references:

[Community Canvas](https://community-canvas.org/?utm_source=chatgpt.com)

[Minimum Viable Community Canvas](https://medium.com/together-institute/introducing-the-minimum-viable-community-canvas-summarizing-the-core-elements-of-a-community-on-1-c7c9bde8ea99?utm_source=chatgpt.com)

[Commons Library — Community Canvas](https://commonslibrary.org/community-canvas/?utm_source=chatgpt.com)

---

## List of logs

### 2026-09-17

* `[E]` CommunityRule: describe current governance
* `[E]` W3C: charter, working material and decisions are distinct
* `[E]` Webpack: Bootstrap Governance
* `[E]` Cooperative development: deliberation phase
* `[Q]` Investigate what Community Canvas/cooperative findings mean for Fommes
* `[Q]` Should the first-artifact finding become a Fommes Principle?
* `[Q]` Bootstrap working/inquiry record and portfolio
* `[Q]` Next learning step
* `[I]` Minimum bootstrap project state
* `[Q]` Bootstrap/formation methodologies
