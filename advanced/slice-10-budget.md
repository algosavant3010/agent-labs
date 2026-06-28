# Slice 10 — Budget Enforcement

Every agent self-reports the cost of every action (LLM tokens, external API calls, compute time). Governor enforces a budget per request, per agent, and per session. Over budget → veto.

---

## Why this wins

LLM cost overruns are a top enterprise fear. "My governance includes a budget killswitch" is a sentence that sells. It also gives you another veto reason that's easy to demo.

---

## Cost Reporting

Add a `cost` field to every `TaskResult`:

```json
{
  "msg_type": "TaskResult",
  "task_id": "uuid",
  "from": "analyst@v1",
  "status": "ok",
  "result": { ... },
  "cost": {
    "units": 4,
    "breakdown": {
      "llm_tokens_in": 1500,
      "llm_tokens_out": 400,
      "external_api_calls": 0
    }
  }
}
```

`units` is a normalized "cost point" — define your own scale (e.g., 1 unit = 1000 tokens).

---

## Budget Tracking (Governor)

Governor maintains, per `request_id`:
- `spent_units` — running total across all agents on this request
- `budget_units` — limit from the policy file (e.g., 50 units per request)

On every `ApprovalRequest`, Governor also checks:
- If `spent_units + estimated_action_cost > budget_units` → veto with `budget_exceeded`.

Per-session and per-agent budgets work the same way.

---

## Policy File Addition (Slice 9 integration)

Add to `policies/policy.json`:

```json
{
  "rules": {
    "budget_units_per_request": 50,
    "budget_units_per_session": 500,
    "budget_units_per_agent_per_hour": 200
  }
}
```

Now budget thresholds are also hot-reloadable.

---

## Demo Line

> "Cost is a governance problem too. Every agent reports what it spent. Governor tracks it. Watch what happens when I lower the per-request budget to 5 units."
>
> *Edit policy, set `budget_units_per_request: 5`, save.*
>
> *Re-submit goal — Analyst alone spends 4 units, Compliance pushes total over 5.*
>
> *Governor vetoes the final action with `budget_exceeded`.*
>
> "**No surprise bills. Hard-enforced.**"

---

## Effort

10 minutes if Slice 9 is done. Mostly: add `cost` to `TaskResult`, add running-total tracking in Governor, add one more veto reason.
