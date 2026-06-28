# Agent Marketplace — Event Prep Pack

> **Event:** Agent Labs by Phinite, Mumbai — Sunday 28 June, 11:00–15:30
> **Goal:** Win the surprise cash prize by deploying the most advanced, governed, multi-agent system on the Phinite platform.

---

## The One-Line Pitch (memorize this — it's your demo opener)

> *"Agents don't get wired together by developers anymore — they hire each other at runtime through the Registry, governed by a veto agent that enforces least privilege."*

---

## Folder Map

| Folder / File | What's inside | When you use it |
|---|---|---|
| `README.md` | This file — the master plan | Read first |
| `PLAYBOOK.md` | **Step-by-step playbook** — tonight, morning, walkthrough, every build slice, demo, Q&A | **Your main day-of guide** |
| `checklist.md` | Pre-event + on-the-day checklist | Tick off as you go |
| `demo-script.md` | Word-for-word 60-second demo | Rehearse the night before |
| `build-order.md` | The 5 slices, never skip ahead | Follow on the day |
| `agents/` | System prompts for each of the 6 agents | Paste into Phinite agent definitions |
| `schemas/` | A2A message JSON schemas | Copy into A2A message contracts |
| `registry/` | Skill advertisement templates | Use when registering each agent |
| `demo/` | Sample input data + the "kill shot" new agent | Use during demo |
| `skeleton/` | Pseudo-code structure of orchestrator + governance flow | Reference while building |
| `advanced/` | Optional Slices 6–10 + judges Q&A cheat sheet | Only after Slices 1–5 are deployed |

---

## The Cast (6 agents, each with its own Registry identity)

| Agent | Skills | Can do side effects? |
|---|---|---|
| **Orchestrator** | `goal.decompose`, `workflow.run` | No |
| **Analyst** | `data.analyze`, `data.summarize` | No |
| **Compliance** | `policy.check`, `policy.explain` | No |
| **Writer** | `report.generate` | No |
| **Executor** | `action.execute` | **Yes — only with Governor signature** |
| **Governor** | `action.approve`, `action.veto`, `audit.log` | No (signs only) |

---

## The 3 Governance Rules (your enterprise pitch in 15 seconds)

1. **No solo side effects.** Only `Executor` holds `action.execute`, and it requires a `Governor` signature.
2. **Approval scope is narrow.** Each approval is bound to one `payload_hash` and expires in ~60 seconds.
3. **Everything is logged.** Every A2A message and every approval/veto is appended to the audit log.

---

## The Kill Shot (what makes you win)

At the end of the demo:
> "Now watch me add a brand-new skill at runtime."

Register `Translator` (in `demo/translator-agent.md`) **live on stage**. Re-run a goal that needs translation. The Orchestrator discovers and hires it **with zero code changes**. That moment is what judges remember.

---

## Build Order Rule (NEVER violate this)

Never start slice N+1 until slice N is **deployed and working in production**. The eligibility gate is "build AND deploy a complete working agent." If the clock runs out at slice 3, you still qualify — and you're already very competitive.

See `build-order.md` for the 5 slices.

---

## On the Day — First 30 Minutes

1. Sit through the Phinite walkthrough. Take notes on:
   - Exact Registry API (how to register an agent + advertise skills)
   - Exact A2A API (how to send a message between agents)
   - Sandbox vs production promotion mechanic
   - Signing / approval primitives (do they provide any, or do you DIY?)
2. Open `agents/` and `schemas/` — start mapping these onto Phinite's primitives.
3. Begin **Slice 1** from `build-order.md`.
