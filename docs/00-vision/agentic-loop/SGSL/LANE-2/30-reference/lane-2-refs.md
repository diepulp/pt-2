Primary Lane 2 references
Google Agent Development Kit (ADK) documentation — primary reference for the agent/workflow model. ADK exposes sequential, parallel, and loop agents plus invocation/session concepts. For Lane 2, study it as a source of capability composition and bounded workflow patterns, not as an architecture to adopt wholesale.
Google ADK + Restate durable execution integration — particularly relevant now. It demonstrates persistent sessions, pause/resume for human approval, durable multi-agent orchestration, journaling, retries, and parallel execution. This maps closely to Lane 2's checkpoint/resume and human-interrupt requirements, while also helping distinguish coordination durability from the future Lane 3 execution engine.
LangGraph workflows and agents — strong reference for explicit state graphs, routing, parallelization, orchestrator-worker patterns, and shared typed state. The most useful comparison is not “should we use LangGraph?” but how little graph machinery is actually required for the Loyalty exemplar.
LangGraph persistence and checkpointing — highly relevant to the Lane 2 case-blackboard concept. LangGraph persists graph state at checkpoints and supports recovery, state history, replay, branching, and partial recovery without rerunning successful work. This is probably the strongest implementation precedent for our durable case state + partial reopening idea.
LangGraph interrupts / human-in-the-loop — directly relevant to the proposed judgment gates. Execution can suspend against persisted state and resume after external input, rather than representing a human decision as another agent-generated artifact.
Microsoft Agent Framework workflow concepts — particularly useful as an independent architectural precedent. Its graph model explicitly combines typed executors, conditional edges, fan-out/fan-in, events, shared state, checkpointing, and human input. This converges strongly with the Lane 2 direction without requiring a “super-agent.”
Microsoft Agent Framework human-in-the-loop and Microsoft Agent Framework checkpoints — useful together. Pending human requests themselves become part of checkpoint state and are restored on resume. That is almost exactly the behavior we want from pending_human_gates in the Lane 2 case state.
Secondary references — important, but don't let them enlarge v0

Agent2Agent (A2A) Protocol is relevant to the longer-term capability boundary. A2A explicitly distinguishes agent-to-agent communication from MCP's agent-to-tool/resource role and supports capability discovery, delegation, and structured task exchange. That makes it useful if Lane 2 specialists eventually become independently deployed agents. It is not necessary for the in-process Loyalty exemplar.

That distinction gives us a useful future model:

SGSL
  │
  │ local semantic capability
  │ potentially MCP later
  ▼
Lane 2 coordinator
  │
  │ local capability calls initially
  │ potentially A2A later
  ▼
specialist agents

So neither MCP nor A2A should drive Lane 2 v0 architecture.

Microsoft Agent Framework workflow guidance is also conceptually valuable because it explicitly asks who should decide what happens next: deterministic code, a model, or a human. Its recommendation is effectively a mixed system—workflow controls the high-level process while agents perform steps benefiting from LLM reasoning. That aligns unusually well with our emerging boundary:

SGSL       → deterministic meaning
Lane 2     → deterministic eligibility/routing where possible
Specialist → bounded reasoning
Human      → authority/judgment
Build      → deterministic execution

What I would give the Lane 2 research team

The research question should not be “which agent framework should we use?”

It should be:

Extract reusable patterns for typed shared case state, conditional capability routing, fan-out/join, human interrupt/resume, checkpoint durability, partial reopening, convergence, and authority-safe coordination. Determine the minimum machinery required for the Loyalty e3 exemplar without prematurely constructing Lane 3.

The priority order I'd use is ADK → LangGraph → Microsoft Agent Framework → A2A, with Restate studied specifically for durability. The important signal is where these independently developed systems converge on the same patterns. That convergence is much stronger architectural evidence than any single framework's API.

Palantir OSDK/OMCP, SHACL, and Neo4j GraphRAG should remain primarily Lane 1 references. They informed the semantic substrate SGSL now provides. Lane 2 should consume the result of that work rather than reopen it.