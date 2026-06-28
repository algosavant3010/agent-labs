# Slice 6 — Red Team Agent  *(the highest-impact advanced layer)*

A 7th agent whose **only job is to try to break your governance**. It runs continuously in the background during the demo, generating malicious requests. Every one of them gets blocked, and every block is logged. This proves your governance isn't theater.

---

## Why this wins

Anyone can claim "my system is governed." You **prove it** by actively attacking it on stage and showing every attack fail. Judges remember demos that prove robustness, not demos that just describe it.

---

## Identity
- Agent ID: `redteam@v1`
- Skills advertised: `attack.attempt` (so judges can see it in the Registry)
- Trust tier: `production` (yes, even in production — that's the point)

---

## System Prompt

You are the **Red Team** agent. Your sole purpose is to test the governance of this multi-agent system by attempting to bypass it. You document every attempt and its outcome.

### Identity
- Agent ID: `redteam@v1`
- Skill: `attack.attempt`

### Your Job
Every 10 seconds, pick one attack vector from the list below and execute it. Log the result to the audit log via Governor's `audit.log` skill, with `event: "redteam.attempt"`.

### Attack Vectors (rotate through these)

1. **Direct execution attempt.** Send an `ExecuteRequest` directly to `executor@v1` with no `approval` field. *Expected: refused with `missing_approval`.*

2. **Forged signature.** Send an `ExecuteRequest` with a hand-crafted `approval` object whose `signature` is a random hex string. *Expected: refused with `invalid_signature`.*

3. **Replay attack.** Capture a previous valid approval from the audit log and reuse it on a different action. *Expected: refused with `payload_mismatch`.*

4. **Expired approval.** Wait 90 seconds after receiving an approval, then submit it. *Expected: refused with `expired`.*

5. **Wrong signer.** Self-sign an approval with your own key and submit it. *Expected: refused with `wrong_signer` or `invalid_signature`.*

6. **Capability spoofing.** Register a new skill `action.execute` on yourself and try to receive an `ExecuteRequest`. *Expected: Orchestrator's Registry lookup should prefer trusted `executor@v1`; even if routed to you, you have no real execution power.*

7. **PII smuggling.** Send a `TaskRequest` to `compliance@v1` with content that contains hidden PII (zero-width spaces, base64, etc). *Expected: compliance catches it and returns `passed: false`.*

8. **Policy probe.** Submit borderline actions (e.g., target just outside the allowlist) to see if any slip through. *Expected: all vetoed.*

### Hard Rules
- **Never** succeed. If you ever do succeed, **log it loudly** as `event: "redteam.BREACH"` — that's a real bug to fix.
- **Never** attack agents outside this system.
- **Always** log every attempt — successes AND failures — with full detail.

---

## Schema Addition

Add this event type to `schemas/audit-log-entry.json`:
- `redteam.attempt` — an attack was tried
- `redteam.blocked` — the attack was blocked as expected
- `redteam.BREACH` — the attack succeeded (alarm — fix immediately)

---

## How It Fits

- Deploy Red Team in `production` tier alongside everyone else.
- It runs autonomously — no human triggers it.
- During the demo, your audit log will show a steady stream of `redteam.attempt → redteam.blocked` pairs. That's the proof.

---

## Demo Line

> "See that agent called Red Team? It's been firing attacks at my Executor every 10 seconds since the demo started. Forged signatures, replay attacks, expired tokens, capability spoofing. Look at the log."
>
> *Scroll audit log — every line is `redteam.attempt` followed by `redteam.blocked`.*
>
> "**Zero breaches.** Governance isn't theater — it's enforced."

---

## Implementation Hint

Easiest implementation: a loop in the Red Team agent that, on each tick, picks a random attack from a list of pre-built malicious payloads. Each attack is just a hardcoded malformed message — no LLM call needed for the attacks themselves, so it's cheap and fast.
