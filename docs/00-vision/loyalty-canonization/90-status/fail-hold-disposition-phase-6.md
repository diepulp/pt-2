The architecture is not disproven; the governance process is no longer trustworthy enough to keep freezing decisions.

The integrity sweep found three failure classes in the current harness:

Semantic collision was discovered too late. Terms such as settled, abandoned, projection, eligibility, and complete already carry meanings elsewhere in canon. The arc repeatedly achieved local consistency first, then discovered global conflicts afterward.
Scope containment was one-directional. H-4.4 successfully blocked upstream creep into Visit/Player lifecycle, but the sweep still found sideways, downstream, and ownership creep: lock discipline reaching redemption, shared RLS effects, consumer redesign, and accidental reassignment of CasinoService-owned parameter meaning.
Evidence classification itself drifted. The audit corrected its own earlier conflation of ledger inserters with balance writers—the same “writer of a table vs author of a meaning” error the arc was trying to eliminate.

That is enough to justify:

Phase 6 → INTEGRITY HOLD.
Preserve the rulings whose substance survived the sweep, but stop freezing additional H-4/H-5 governance until the harness can perform global semantic and boundary checks before a ruling is proposed.

The reason for the hold is therefore not “we found several bad words.” It is:

The current single-agent/local-evidence workflow cannot reliably prove that a locally coherent ruling is globally coherent with the application’s existing semantic and service graph.

That is the tooling problem to solve.

Harness improvement direction

The sweep gives us concrete requirements rather than a vague call for “better agents.”

The harness needs four capabilities working together:

semantic retrieval
    ↓
find related terms / concepts across canon

typed application graph
    ↓
resolve owner, writers, consumers, ADRs, service boundaries

deterministic integrity rules
    ↓
reject unauthorized ownership / boundary / persistence changes

independent agent lanes
    ↓
challenge the same proposal from different perspectives
1. Semantic retrieval layer

Add lexical + embedding/vector retrieval over governance and implementation artifacts.

Its job is to answer before drafting:

“What existing concepts are semantically close to the term I am about to canonize?”

For example, proposing settled_theo should have surfaced every existing use of settled, settlement authority, settlement value, etc., not merely exact references to theo.

This directly addresses the audit's “reusing a word another canon governs” failure mode.

2. Holistic typed graph

The graph needs to connect at least:

term
→ semantic class
→ owning service
→ ADR
→ table/column
→ writer
→ consumer
→ RPC
→ bounded context

Then a proposal such as:

“PM owns house_edge”

can mechanically expose:

house_edge
→ game_settings
→ CasinoService owner

before the RFC accidentally transfers meaning.

Similarly, “change the balance projection lock discipline” should reveal every writer and every adjacent domain before the proposal is accepted.

3. Deterministic scope/semantic gates

The audit already discovered the first rule set.

Every proposal should be checked for four kinds of boundary movement:

UPSTREAM
Does this require another context to produce different inputs?

SIDEWAYS
Does this alter sibling operations sharing storage/policy?

DOWNSTREAM
Does this redesign a consumer rather than adapt it?

OWNERSHIP
Does it transfer meaning away from its existing owner?

And semantic checks should include:

Is the proposed canonical term already governed elsewhere?
Does its proposed class match its persistence/use?
Is an existing meaning getting a second author?
Is a derived value being persisted?
Are table writers being mistaken for semantic authors?

These should fail closed before human ratification.

4. Multi-agent evidence lanes

The next version should stop asking one agent to maintain the whole system in focal attention.

A useful minimum topology is:

Domain lane
    checks local architecture

Semantic lane
    checks vocabulary and canonical meaning collisions

Boundary lane
    checks cross-context scope movement

Implementation lane
    checks live writers/readers/dependencies

Blast-radius lane
    checks affected consumers and sibling operations

Adversarial lane
    attempts to falsify the combined proposal

          ↓
       join gate

The coordinator should receive evidence packages and contradictions, not independently reconstruct the entire application again.

A disagreement between lanes should itself block the gate.

What Phase 6 becomes

The Loyalty arc should now serve as the empirical test fixture for this harness upgrade.

We already have real defects to replay:

settled collision;
abandoned discriminator drift;
balance_projection class mismatch;
CasinoService → PM ownership creep;
lock-discipline sideways creep;
direct base_accrual alternate authors;
ledger-writer vs balance-writer evidence conflation.

A successful upgraded harness should surface these before seeing the integrity-audit answers.

That gives us a measurable acceptance criterion:

Feed the pre-sweep Phase-6 artifacts into the upgraded harness. It must independently rediscover the known semantic collisions, ownership violations, and scope crossings with concrete evidence.

Only after it can do that should Phase 6 resume.

So the arc is not being abandoned. It is being paused at the point where it exposed the next missing layer of the agentic architecture: global semantic recall + typed graph traversal + independent adversarial coordination.

That is a much more defensible reason to stop than continuing to patch each newly discovered ambiguity one RFC at a time.