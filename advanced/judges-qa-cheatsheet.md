# Judges Q&A Cheat Sheet

Anticipated questions from the Phinite team after your demo, with crisp answers. Read this on the train.

---

### Q: "What stops the Orchestrator from calling Executor directly and skipping Governor?"

> Executor refuses any `ExecuteRequest` without a valid Governor signature. The Red Team agent has been proving this every 10 seconds the whole demo — check the audit log. Refusal is enforced at the skill boundary, not by convention.

---

### Q: "What if someone compromises the Orchestrator?"

> Orchestrator has no signing power and no `action.execute` skill. The blast radius is limited to *requesting* approvals — every request still has to pass Governor's rules. A compromised Orchestrator can be loud but not destructive.

---

### Q: "How does Governor's key stay safe?"

> In the demo I'm using HMAC with an env-var secret for speed. In production this would be an asymmetric keypair with the private key in a KMS — Governor signs through the KMS, never holds the raw key.

---

### Q: "What if Governor itself is compromised?"

> Two defenses. First, every signed approval is logged with `request_id` and `payload_hash` — anomalous approvals are detectable. Second, the policy file is independently signed by a separate identity; a rogue Governor running on a tampered policy is detectable by re-verifying the policy signature.

---

### Q: "How does this scale to hundreds of agents?"

> Registry lookups are by capability, not by name — adding agents is additive, no orchestrator changes. The bidding mechanism (Slice 8) naturally load-balances and prices out slow/expensive agents over time. The audit log is append-only and partitionable by `request_id`.

---

### Q: "What if two agents advertise the same capability with different output schemas?"

> Skills are versioned (`data.analyze@v1`, `@v2`). Orchestrator requests a specific major version. New majors must coexist; producers can be canaried by adjusting their advertised trust tier.

---

### Q: "How do you prevent capability spoofing — a rogue agent claiming a sensitive skill?"

> Three layers: (1) Registry registration requires identity verification, (2) trust tier defaults to sandbox, (3) Executor refuses to act unless the approval names *it* as the executor — even if a rogue agent claims `action.execute`, it can't produce side effects without Governor specifically approving it as the target.

---

### Q: "What's your sandbox-to-production story?"

> Same agents, two tiers. Promotion is a flag flip in the Registry. Governor enforces different rule sets per tier (target allowlist, budgets, required confidence). The audit log tags every entry with the tier it ran in. I demoed the promotion live.

---

### Q: "What happens if Registry is down?"

> Orchestrator can fall back to a cached capability map (last known good), with cached entries marked `stale: true` in the audit log. New agents can't be hired during the outage, but in-flight workflows complete. Governor still enforces — its rules don't depend on the Registry.

---

### Q: "How is this different from LangGraph / CrewAI / AutoGen?"

> Those are orchestration libraries — wiring lives in code. This is a **platform** built around identity, skill discovery, A2A, and governance as first-class primitives. The Orchestrator here doesn't know its peers exist until runtime. Swap any agent, add any skill, no redeploys. That's the Phinite difference.

---

### Q: "Is the LLM in the loop a single point of failure?"

> Per-agent LLM, not shared. Different agents can run different models — e.g., Compliance on a smaller, deterministic model; Writer on a stronger one. If one LLM provider goes down, only agents using it pause; the rest keep operating.

---

### Q: "What was the hardest part of building this today?"

> *(Honest answer, prepared.)* Mapping the conceptual design onto Phinite's actual A2A envelope took the first 30 minutes. After that, every slice was additive. The platform gave me identity, lifecycle, and messaging — I built the governance protocol on top.

---

### Q: "If we gave you another week, what would you add?"

> 1) Move signing to a real KMS, 2) Add a policy editor UI so non-engineers can edit `policy.json` with diff/preview, 3) Train the reputation model on real bid history instead of resetting per session, 4) Add a "shadow mode" where new agent versions receive traffic but their outputs are compared, not used.
