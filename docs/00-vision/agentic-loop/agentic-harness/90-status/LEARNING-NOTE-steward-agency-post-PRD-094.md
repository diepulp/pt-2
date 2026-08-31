# Learning Note — What the Graph Steward Actually Is, and What PRD-094 Gave It

**Audience:** anyone orienting to this arc for the first time. No graph-schema literacy assumed.
**Not this doc:** field-level schema, YAML shapes, validator internals. For that, see `PRD-094-PRECIS.md` (this same folder) or the `agentic-harness-authority` skill's reference files.

---

## 1. The problem this exists to solve

PT-2 is a casino pit system with many bounded-context services (loyalty, rating slips, visits, MTL, casino settings, and so on). Some facts — a player's loyalty balance, a table's theo/accrual — get **computed or labeled in more than one place**. When two implementations of "the same fact" drift apart in formula, source, or timing, that's a **split-brain**: the system presents one name for a thing that is actually two things.

Before this arc existed, the only way PT-2 caught a split-brain was **after the fact, by investigation**. The loyalty accrual seam between the rating-slip service and the loyalty service is the running example: a human (or an agent asked to dig) would write a diagnosis document, trace the fracture by hand, and produce a report. That report was valuable, but it was a **snapshot** — a PDF-shaped memory with no way to check, six weeks later, whether the fix it recommended had actually landed in code, landed partially, or been quietly bypassed. Nothing *re-checked itself*. Nothing forced the next session to re-read the whole investigation before touching the seam again.

That's the gap the Constitutional Graph Steward closes — not by fixing split-brains itself, but by giving the system a persistent, checkable memory of **who is supposed to own a fact, what's known to be wrong with it, and whether an alleged fix actually reached the code.**

`★ Insight ─────────────────────────────────────`
Split-brain is a *memory* problem as much as a *code* problem. The bug isn't only "two functions compute loyalty balance differently" — it's that nothing in the system remembers that fact durably enough to stop a third implementation from showing up next quarter. Investigation docs are memory too, but they decay: nobody re-opens a markdown file to check if it's still true. A graph you can query mechanically doesn't decay the same way.
`─────────────────────────────────────────────────`

## 2. What the Steward actually is, in plain terms

Picture PT-2 modeled as a small organism: each service is an **organ**, each cross-service dependency is a **relationship**, and each fact that gets computed somewhere is an **authored meaning** with (ideally) exactly one organ responsible for it. That model is written down as version-controlled YAML files — the same way source code is version-controlled. Those files, not any running program, are the **authority**. Everything else is a disposable, rebuildable **cache** on top of them (this is deliberately borrowed from how Backstage treats its service catalog: Git is the master record, the queryable index is just a convenience).

The **Steward** is the thing that reads that cache and answers questions about it. It does not store facts of its own, does not decide who owns what, and does not edit anything. It is closer to a **building inspector** than an **architect**: handed a proposed change, it checks the change against the constitution and the known facts, and returns a structured verdict — never a design, never a decision about who's right.

That verdict is called a **ruling**. Two kinds exist today:

- an **admission ruling** — "should this proposed piece of work be allowed to proceed, and under what restrictions?"
- a **governance ruling** (new as of this arc, see §4) — "for a seam we already know is fractured, is it actually *controlled* right now, or does it just look controlled?"

## 3. Current abilities and limitations

**What it can do today:**

- For the one seam it currently knows in depth (the loyalty accrual relationship between rating-slip and loyalty services), it can answer: which organs and facts are affected, what's already known to be broken about this seam, which architectural rules ("invariants") are at stake, and whether a proposed change stays inside safe boundaries.
- It can tell the difference between **"everyone agrees there are two competing implementations"** and **"we've decided which one is the real one."** That distinction sounds pedantic, but it is exactly the crack split-brains hide in — see §4.
- When a question genuinely has no settled answer (who owns this fact — has never been formally decided), it can recognize that and **route it to a human** instead of guessing, picking the "obvious" answer, or silently choosing whichever implementation is more convenient to keep.
- Its factual answers are traceable — every answer comes with the exact lookup path that produced it, so a skeptical reader can verify the claim rather than take it on faith.

**What it deliberately cannot do (yet, or ever, by design):**

- It only has deep knowledge of **one** relationship — the loyalty accrual seam. It is hard-coded to refuse an opinion about any other seam until a human deliberately expands its scope through a new, ratified planning document. This is intentional: the arc's guiding rule has been "prove it works on one real case before generalizing," and that boundary is still enforced in code, not just in policy.
- It cannot edit the graph, the code, or any decision record. Every mutation is a separate, human-gated act.
- It does not run continuously. There is no automated check in the CI pipeline or on pull requests yet that consults it — a person or an agent has to explicitly ask for a ruling.
- It does not do open-ended reasoning over the codebase — no natural-language search, no "figure out who probably owns this." Its factual lookups are a small, fixed set of pre-built questions. Anything outside that set is out of scope, not just unanswered.

## 4. How much "agency" does it actually have?

It's worth being precise here, because "agentic" is doing a lot of work in casual descriptions of this system, and precision is exactly what this arc is trying to model.

The Steward has:

- **Judgment authority**, narrowly — it reasons about whether a proposed change respects known rules, for the one relationship it understands, and produces a structured recommendation.
- **Escalation authority** — it can (and is required to) hand a question to a human rather than resolve it itself, whenever ownership or a decision's status is genuinely unsettled.
- **Zero write authority** — it cannot change the facts it reasons over.
- **Zero identity authority** — it never decides which implementation of a contested fact is "the real one." That is reserved for a human, always, as a separate act.
- **Zero autonomy to trigger itself** — nothing currently invokes it automatically; it only speaks when asked.

So: real judgment, on a narrow question, always overridable, never self-triggering, never self-amending. That's a useful and deliberately conservative amount of agency — enough to make an unreliable memory reliable, not enough to become a new single point of failure the way an unowned "auto-fix" agent would.

## 5. What the harness gained specifically from the PRD-094 governance retrofit

The base arc (finished mid-July) proved the Steward could do **one** thing well: given a proposed change, tell you whether it's safe to admit, and what to forbid inside it. That's forward-looking — it protects against a *new* mistake.

What it could **not** yet do was look at an existing, already-diagnosed fracture and answer: *"we said we fixed this with a decision — did we?"* That's backward-looking, and it turns out to be exactly where split-brains survive the longest: a decision gets written down, gets treated as closed, and the code either never catches up or only partially catches up — and nothing re-checks that gap once the original conversation is over.

PRD-094 added that missing half. Concretely, for the one exemplar seam, the graph now also tracks:

- **Which decisions (ADRs) are supposed to govern this seam**, and their *real* status — not "accepted" by assumption, but the decision's own stated status, read faithfully. One of the governing decisions here turned out to be *conditionally* approved, not fully accepted, once read carefully — its own approval had a condition attached that nothing had actually gone back to check.
- **Whether the code actually implements each governing decision** — and this is tracked as its own independent fact, because a decision can be accepted *and* still unimplemented, or accepted *and* actively bypassed in the running code. Those are different failure modes and the harness now refuses to conflate them.
- **A hard firewall between "we agree there are two competing versions" and "we've picked the winner."** Before this, those two states were easy to blur — a report that says "yes, this is definitely a known conflict" reads, informally, like a resolution. Now the harness structurally cannot claim a fact is settled just because it's been *observed and agreed upon*. The seam under test still honestly reports: two competing implementations exist, both recorded, **neither ranked**, and the choice is explicitly still a human's to make.

Net effect: the harness went from *"I can catch new mistakes"* to *"I can also tell you whether an old, already-declared fix is real, partial, or paperwork — for the one seam I've been taught, provably."* That's a meaningful upgrade in trustworthiness, even though its scope stayed intentionally tiny.

`★ Insight ─────────────────────────────────────`
The most reusable thing this milestone produced isn't the tooling — it's the **shape of a governance check**: decision → its real status → whether code implements it → per-invariant coverage gaps → is authority actually settled. That shape is portable to any other fracture, independent of this specific graph. The graph makes it checkable by machine; the shape is what makes it checkable by a human at all.
`─────────────────────────────────────────────────`

## 6. How to leverage this now, against split-brain and similar issues

Two honest constraints first: the arc's own scope gate currently forbids widening this to a second seam without a new, ratified planning document — and the code enforces that at runtime, not just on paper. So "leverage this" today does **not** mean pointing the Steward at another fracture and asking for a ruling; it will refuse. What it does mean:

1. **Reuse the governance-check shape on the next fracture, deliberately, through a new proposal.** Any time `split-brain-authority` or a manual investigation surfaces a new fracture (loyalty decay, table drop, wherever), the pattern proved here — decision status, implementation posture per decision, per-invariant control gaps, contested-authority firewall — is now a template with a working reference implementation. Turning that into the *second* proven case is exactly what the live expansion gate (§13) exists to admit, through its own PRD.
2. **Treat the graph as durable institutional memory for the one seam it knows, not as a one-off report.** Where the old workflow produced a diagnosis doc that someone had to remember to re-read, this seam's status is now a standing, re-runnable check. That's a genuine reduction in "we forgot this was still broken" risk — for that one seam.
3. **Adopt the observed-vs-ratified habit outside the tooling, too.** Whenever a decision or a conversation claims a split-brain is "resolved," the useful question this arc taught is: *was authority actually assigned to one implementation, or did we just agree the conflict exists?* That distinction is worth asking by habit in any review, PRD, or ADR — not only where the graph enforces it mechanically.
4. **Don't try to make this watch the whole repo yet.** Continuous enforcement — a CI gate, a pull-request check, drift detection between the graph and the running code — is explicitly deferred behind the same live gate. Wiring it in ad hoc, without a ratified decision, would violate the containment rule this arc shipped with. The next legitimate step is a proposal, not a shortcut.

The honest summary: the harness didn't just get bigger after PRD-094 — it got **harder to fool**. It can no longer be satisfied by a decision that merely exists; it now insists on evidence that the decision reached the code, and it structurally refuses to let "we've all agreed this is broken" pass for "someone decided how to fix it." That is a small, provable increment of trustworthiness on one seam — and a template worth deliberately reusing on the next one, through the process the arc itself requires.
