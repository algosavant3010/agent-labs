# Slice 8 — Capability Bidding

Instead of the Orchestrator picking the first matching agent from the Registry, **all matching agents bid** on the task. The Orchestrator picks the best bid. This makes "marketplace" literal.

---

## Why this wins

Phinite's pitch is that the Registry is a marketplace. Most demos treat it as a phonebook. This slice treats it as an actual market — with competing bids, scoring, and selection. Hard to ignore.

---

## How It Works

1. Orchestrator broadcasts a `CapabilityCall` for a required capability:
   ```
   "I need data.analyze on this dataset. Bids open for 2 seconds."
   ```
2. Every agent advertising `data.analyze` may respond with a `Bid`:
   ```json
   {
     "msg_type": "Bid",
     "task_id": "uuid",
     "from": "analyst@v1",
     "estimated_cost_units": 3,
     "estimated_latency_ms": 1200,
     "self_reported_confidence": 0.9,
     "trust_score": 0.85
   }
   ```
3. After the bid window closes, Orchestrator scores each bid:
   ```
   score = (confidence * trust_score) / (cost * latency)
   ```
4. Highest-scoring bid wins. Orchestrator sends the `TaskRequest` to that bidder only.

---

## New Schemas

### `CapabilityCall` (broadcast)
```json
{
  "msg_type": "CapabilityCall",
  "task_id": "uuid",
  "from": "orchestrator@v1",
  "capability": "data.analyze",
  "payload_preview": { "size_bytes": 1234, "kind": "tabular" },
  "bid_window_ms": 2000
}
```

### `Bid` (response)
```json
{
  "msg_type": "Bid",
  "task_id": "uuid",
  "from": "analyst@v1",
  "estimated_cost_units": 3,
  "estimated_latency_ms": 1200,
  "self_reported_confidence": 0.9
}
```

---

## Reputation Loop (the cherry on top)

Track each agent's **realized vs. estimated** performance:
- If they bid `latency=1200ms` and actually delivered in 800ms → trust goes up.
- If they bid `confidence=0.9` but Compliance later flagged their output → trust goes down.

Persist trust scores on Governor (it already has audit-log access). Orchestrator reads them at bid-scoring time.

> **Now your marketplace has memory.** Bad bidders get priced out.

---

## Demo Line

> "Watch this. Three analysts in the Registry — two I deployed earlier, one a teammate registered. Orchestrator broadcasts the task. All three bid. Cheapest, fastest, most trusted wins."
>
> *Show the bid table and the winning selection.*
>
> "And if a bidder lies about their latency or confidence, the Governor remembers, and their trust score drops. **The marketplace polices itself.**"

---

## Effort Warning

This one is the most work of the advanced slices. Do **S6, S9, S10 first.** Only attempt S8 if those are deployed and you have 30+ minutes left.
