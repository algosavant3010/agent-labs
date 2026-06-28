# Demo Script — Target: ≤ 60 seconds

Rehearse this OUT LOUD at least 3 times. Time yourself.

---

## Setup (have on screen before you start)
- **Window 1:** Phinite Registry view — shows all 6 agents live in production
- **Window 2:** Audit log (tail -f style, or whatever Phinite provides)
- **Window 3:** Your input panel where you submit goals

---

## The Script

**[0:00 — opener, 8 seconds]**
> "Most multi-agent systems hardcode which agent calls which. Mine doesn't. **Agents hire each other at runtime through the Registry, governed by a veto agent that enforces least privilege.**"

**[0:08 — happy path, 15 seconds]**
> "I submit a goal: analyze this dataset, check it against policy, write a report, and email it."
>
> *Submit `demo/sample-input.json` → happy_path*
>
> "Watch the Registry — Orchestrator queries for `data.analyze`, `policy.check`, `report.generate`, `action.execute`. It opens A2A channels. Analyst runs. Compliance approves. Writer drafts."

**[0:23 — governance moment, 12 seconds]**
> "Before the email goes out, Orchestrator asks the Governor to sign off. Governor signs. **Only then** does the Executor act. Every step is in the audit log."
>
> *Point at audit log*

**[0:35 — refusal moment, 10 seconds]**
> "Now watch what happens without a signature."
>
> *Submit `demo/sample-input.json` → tampered_path (strips signature)*
>
> "Executor refuses. Logged. **No single agent can both approve and act.**"

**[0:45 — kill shot, 12 seconds]**
> "Last thing. I'm going to add a new skill **right now**, mid-demo."
>
> *Paste `demo/translator-agent.md` content into Phinite, hit deploy*
>
> "New goal — same Orchestrator, no code changes."
>
> *Submit `demo/sample-input.json` → translate_demo*
>
> "It discovered the Translator. It hired it. **That's the marketplace.**"

**[0:57 — close, 3 seconds]**
> "Six identities, scoped skills, A2A negotiation, governance, full lifecycle. Built today on Phinite."

---

## If Something Breaks Mid-Demo

| If this breaks | Fall back to |
|---|---|
| Kill shot (Slice 5) | Skip it. Close on the governance moment. Still strong. |
| Dynamic discovery (Slice 4) | Say "I'll show this on the static wiring" — re-run with Slice 3. |
| Anything before Slice 3 | Apologize once, run whatever does work, lean hard on the architecture. |

**Never** apologize more than once. Confidence sells the architecture even if the live run wobbles.
