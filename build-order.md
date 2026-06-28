# Build Order — Never Skip Ahead

**The rule:** never start slice N+1 until slice N is **deployed to production and working**. This guarantees you always have something deployable, which is the eligibility gate.

---

## Slice 1 — Hello, Registry  *(smallest possible)*

**Goal:** Prove you can register an agent and deploy it to production.

- [ ] Create one agent on Phinite (call it `analyst`)
- [ ] Give it identity + one skill: `data.analyze`
- [ ] Use the system prompt from `agents/analyst.md`
- [ ] Deploy to production
- [ ] Send it a test message, get a response back

**Done when:** Phinite console shows `analyst` live in production and responding.

---

## Slice 2 — Static Pipeline  *(eligibility secured)*

**Goal:** A working multi-agent flow, even if wiring is hardcoded.

- [ ] Add `orchestrator` agent (prompt: `agents/orchestrator.md`)
- [ ] Add `writer` agent (prompt: `agents/writer.md`)
- [ ] Hardcode the flow: `Orchestrator → Analyst → Writer → final output`
- [ ] Use A2A messages per `schemas/task-request.json` + `schemas/task-result.json`
- [ ] Deploy all three to production
- [ ] Run end-to-end with `demo/sample-input.json`

**Done when:** you submit a goal and get a written report back. **You are now eligible for the prize.**

---

## Slice 3 — Governor + Executor  *(governance story complete)*

**Goal:** Separation of duties is visible and enforced.

- [ ] Add `compliance` agent (prompt: `agents/compliance.md`)
- [ ] Add `executor` agent (prompt: `agents/executor.md`)
- [ ] Add `governor` agent (prompt: `agents/governor.md`)
- [ ] Insert compliance check between Analyst and Writer
- [ ] Before any final action: Orchestrator sends `ApprovalRequest` to Governor (`schemas/approval-request.json`)
- [ ] Governor returns `ApprovalResponse` with signature (`schemas/approval-response.json`)
- [ ] Executor verifies signature before acting (`schemas/execute-request.json`)
- [ ] Governor appends to audit log on every decision
- [ ] Deploy all six

**Done when:** full happy path runs, AND a tampered request to Executor is refused.

**If signing primitives aren't built into Phinite:** use HMAC with a shared secret stored on Governor. Executor verifies. Simple, works, demos identically.

---

## Slice 4 — Dynamic Discovery  *(the advanced moment)*

**Goal:** Orchestrator stops hardcoding peers, queries the Registry instead.

- [ ] In Orchestrator, replace hardcoded peer IDs with a Registry lookup by `capability`
- [ ] For each step in the workflow, look up agents advertising that capability
- [ ] Pick highest-trust match, send `TaskRequest`
- [ ] Re-deploy Orchestrator
- [ ] Re-run the full flow — should behave identically

**Done when:** you can delete a peer agent and re-register it under a different name, and Orchestrator still finds it.

---

## Slice 5 — Live Extensibility  *(the kill shot)*

**Goal:** Add a new capability mid-demo with no code changes.

- [ ] Have `demo/translator-agent.md` ready to paste
- [ ] Have a goal pre-written that requires translation (in `demo/sample-input.json`, the `translate_demo` field)
- [ ] During the demo: register Translator → submit the translation goal → watch Orchestrator discover and hire it

**Done when:** rehearsed at least once and works in under 60 seconds.

---

## Time Pressure Triage

If running short on time, the priority order is:
1. **Slice 1 + Slice 2** — non-negotiable (eligibility)
2. **Slice 3** — non-negotiable (governance is half the pitch)
3. **Slice 4** — strongly preferred (the "advanced" claim depends on this)
4. **Slice 5** — bonus (the kill shot, but Slice 4 alone is already a strong demo)

If you only finish through Slice 3: pitch it as "governed multi-agent with full lifecycle." Still very competitive.
