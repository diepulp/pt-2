# Lane 2 Control-Plane — Evidence Notes

**Evidence only. Decides nothing, authorizes nothing.** Three verified findings that support FIB
§J item 2(c)–(f). The ADR that acts on them is authored by the feature pipeline, not here.

**1. Documentation retrieval returns the forbidden product surface.** Asking a live docs index how
to fork from a prior checkpoint — the E3-R6 criterion that selected this runtime — returned the
LangGraph **Server/Platform client API** (`ThreadsClient`, `get_client(url=…)`) as the top result.
The same question against the OSS in-process docs returned the correct pattern. The determining
variable was which documentation surface was queried, not how the question was phrased. An
implementer working unsupervised from retrieval can wire Lane 2 to the denied surface without
seeing a warning. *(Verified 2026-09-02.)*

**2. The evidence packet is unpinned.** `30-reference/LANE-2-LANGGRAPH-OSS-EVIDENCE-PACKET.md`
carries zero version pins and zero commit SHAs, yet every §3–§7 claim is version-relative,
including bare file-path citations. LangGraph has since reached 1.0.x. FIB §N Q13 ("what evidence
would demonstrate LangGraph OSS is insufficient") is unanswerable without a baseline. Its §2 license
basis also rests on forum and third-party pricing sources rather than primary license text.

**3. Packet §7 mis-describes reopening.** It calls `update_state` an *overwrite* at a prior
checkpoint. Current documentation: it *"creates a new checkpoint that **branches** from the
specified point, and it does **not roll back** the original execution history, which remains
intact."* The mechanism holds; the word is wrong. Overwrite-vs-branch decides whether selective
reopening destroys or preserves the prior lawful audit trail.
