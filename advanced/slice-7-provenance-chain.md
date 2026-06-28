# Slice 7 — Signed Provenance Chain

Every artifact produced by any agent carries a **cryptographic chain of custody** — the signature of every agent that touched it, in order. At the end, anyone can verify the full lineage of the final output.

---

## Why this wins

Enterprise buyers (Phinite's actual customers) need to answer: *"Where did this number come from? Who approved it? Can I prove it wasn't tampered with?"* This slice answers all three with one mechanism.

---

## How It Works

Every `TaskResult` carries a `provenance` array. When an agent produces a result, it:
1. Computes `result_hash = sha256(canonical(result))`
2. Signs `(parent_provenance_chain + result_hash + own_agent_id + timestamp)` with its key
3. Appends a new entry to the provenance array

By the time the artifact reaches the user, the array reads like a git log of trust:

```
[
  { "agent": "analyst@v1",    "ts": "...", "hash": "...", "sig": "..." },
  { "agent": "compliance@v1", "ts": "...", "hash": "...", "sig": "...", "verdict": "passed" },
  { "agent": "writer@v1",     "ts": "...", "hash": "...", "sig": "..." },
  { "agent": "governor@v1",   "ts": "...", "hash": "...", "sig": "...", "decision": "approve" }
]
```

Any consumer can walk the chain and verify each link.

---

## Schema: `Provenance` (add to every `TaskResult`)

```json
{
  "provenance": [
    {
      "agent": "string",
      "ts": "iso8601",
      "result_hash": "sha256:...",
      "parent_chain_hash": "sha256:...",
      "signature": "...",
      "extras": { "any per-agent metadata": "e.g. verdict, confidence" }
    }
  ]
}
```

---

## Prompt Addition (apply to every agent)

Append to each agent's system prompt:

> **Provenance rule:** Every result you return must include a `provenance` array. Take the parent's provenance array from the incoming request, append your own signed entry (agent id, timestamp, hash of your result, hash of the parent chain, your signature), and return the new array in your response.

---

## Verification

The Orchestrator includes a final step `provenance.verify` before returning to the user:
- Walk the chain.
- For each entry, re-compute the expected signed payload and verify the signature.
- If any link breaks → return `status: provenance_broken` and refuse to deliver.

---

## Demo Line

> "The user gets the final report. But they also get this — the full chain of custody. Analyst produced the findings, Compliance verified them, Writer drafted the report, Governor approved the action. Every step is signed. **Anyone can prove this output wasn't fabricated.**"
>
> *Show the provenance array on screen.*

---

## Effort Tip

For the demo, you can use the same HMAC trick as Governor's signing — each agent gets its own shared secret. Full ed25519 keypairs are nicer but not required to make the demo work.
