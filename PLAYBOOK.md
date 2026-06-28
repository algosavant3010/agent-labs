# Detailed Playbook — Exactly What You Do, Step by Step

> **Read this top to bottom once tonight. Then follow it on the day.**
> Every step says: what to do, why, and how long it should take.

---

# PART A — TONIGHT (Saturday, ~45 minutes total)

## Step A1 — Open this folder in VS Code  *(2 min)*
- Open VS Code → File → Open Folder → `C:\Users\dimplagarwal\agent-marketplace-prep`.
- You should see folders: `agents/`, `schemas/`, `registry/`, `demo/`, `skeleton/`, `advanced/`.

## Step A2 — Read these 4 files, in order  *(15 min)*
1. [README.md](C:/Users/dimplagarwal/agent-marketplace-prep/README.md) — the master plan
2. [build-order.md](C:/Users/dimplagarwal/agent-marketplace-prep/build-order.md) — the 5 slices
3. [demo-script.md](C:/Users/dimplagarwal/agent-marketplace-prep/demo-script.md) — the 60-second demo
4. [advanced/judges-qa-cheatsheet.md](C:/Users/dimplagarwal/agent-marketplace-prep/advanced/judges-qa-cheatsheet.md) — anticipated questions

Don't try to memorize. Just understand the shape.

## Step A3 — Rehearse the demo OUT LOUD, 3 times  *(15 min)*
- Open [demo-script.md](C:/Users/dimplagarwal/agent-marketplace-prep/demo-script.md).
- Use your phone's stopwatch. Target: ≤ 60 seconds.
- Say it standing up, like you're at the event.
- If it's over 70s, cut words from your phrasing — never cut the kill shot.

## Step A4 — Pack your bag  *(5 min)*
- [ ] Laptop + charger
- [ ] Phone + charger
- [ ] Notebook + 2 pens (for taking notes during the Phinite walkthrough)
- [ ] Water bottle + snack
- [ ] Headphones (in case the room is loud)
- [ ] Government ID (some events check)

## Step A5 — Back up the prep folder  *(5 min)*
Pick ONE:
- USB stick: copy the whole `agent-marketplace-prep` folder to it.
- OR Google Drive / OneDrive: upload the folder.
- OR email it to yourself as a ZIP.

If your laptop dies mid-event, you can pull it from anywhere.

## Step A6 — Sleep  *(non-negotiable)*
Tomorrow is a 4.5-hour build session. A tired brain loses contests.

---

# PART B — SUNDAY MORNING, BEFORE YOU LEAVE

## Step B1 — Final check  *(5 min)*
- [ ] Laptop fully charged
- [ ] Phone fully charged
- [ ] Folder is on the laptop AND on your backup
- [ ] You can repeat the one-line pitch from memory:
> *"Agents don't get wired together by developers anymore — they hire each other at runtime through the Registry, governed by a veto agent that enforces least privilege."*

## Step B2 — Leave early
Mumbai traffic. Aim to arrive 30 minutes before 11:00 to claim a good seat near a power outlet.

---

# PART C — AT THE EVENT, FIRST 60 MINUTES

## Step C1 — Settle in  *(5 min)*
- Find a seat near a power outlet.
- Plug in your laptop.
- Connect to wifi.
- Open VS Code with the prep folder.
- Open a browser tab — wait for Phinite to share their console URL.

## Step C2 — Get your Phinite credits  *(when offered)*
Whatever they hand out (account, credits, console access) — grab it immediately and log in. Don't wait until you "need" them.

## Step C3 — Sit through the live walkthrough  *(~30–45 min)*
**Take notes on these 6 specific things.** Use the page below.

### Notes to take during the walkthrough

| Question | Answer (fill in during walkthrough) |
|---|---|
| 1. How do I register an agent? (URL / API / button) | |
| 2. How do I advertise a skill on an agent? | |
| 3. How do I send an A2A message between two agents? (sync? async? what's the envelope shape?) | |
| 4. How do I query the Registry by capability? | |
| 5. How do I promote an agent from sandbox → production? | |
| 6. Do they provide signing/approval primitives, or do I roll my own (HMAC)? | |

**Tip:** if they show code samples, screenshot them with your phone.

## Step C4 — 5-minute mapping pause  *(5 min)*
Before you start building, sit quietly for 5 minutes and ask yourself:
- "Where in Phinite's UI/SDK does the **agent prompt** go?" (That's where `agents/*.md` files get pasted.)
- "Where does the **A2A message body** get defined?" (That's where `schemas/*.json` shapes get used.)
- "Where does **Registry skill metadata** live?" (That's where `registry/all-agents.json` info gets entered.)

If anything is unclear, **ask the Phinite team on the floor**. They are there specifically to help.

---

# PART D — BUILD: SLICE 1 (your first deployed agent)

> **Goal:** One agent live in production. ~20 minutes.

## D1 — Create the Analyst agent in Phinite
1. Click "New Agent" (or equivalent).
2. Name: `analyst`.
3. Open [agents/analyst.md](C:/Users/dimplagarwal/agent-marketplace-prep/agents/analyst.md) in VS Code.
4. Copy everything from "You are the **Analyst**..." through the "Output Schema" code block.
5. Paste into Phinite's "system prompt" field.

## D2 — Add the skill
1. Find Phinite's "skills" or "capabilities" field.
2. Add skill: `data.analyze`.
3. Description: `Analyze a dataset and produce structured findings`.

## D3 — Deploy to production
1. Promote / deploy → production tier.
2. Wait for "live" / "ready" status.

## D4 — Smoke test
1. Find Phinite's "test message" or "send to agent" UI.
2. Send a test message: `{ "dataset_ref": "test", "question": "What is 2+2?" }`.
3. You should get a structured JSON response back.

**If this works → mark Slice 1 done on [checklist.md](C:/Users/dimplagarwal/agent-marketplace-prep/checklist.md). Move to Slice 2.**

**If this fails → ask the Phinite team. Don't move on until it works.**

---

# PART E — BUILD: SLICE 2 (multi-agent pipeline = ELIGIBILITY)

> **Goal:** Orchestrator + Analyst + Writer talking via A2A. ~30 minutes.
> **This is the eligibility gate.** Once Slice 2 is deployed, you qualify for the prize.

## E1 — Create the Writer agent
- Same process as D1–D4, but use [agents/writer.md](C:/Users/dimplagarwal/agent-marketplace-prep/agents/writer.md).
- Skill: `report.generate`.

## E2 — Create the Orchestrator agent
- Same process, using [agents/orchestrator.md](C:/Users/dimplagarwal/agent-marketplace-prep/agents/orchestrator.md).
- Skills: `goal.decompose`, `workflow.run`.

## E3 — Wire up A2A (hardcoded for now)
In the Orchestrator's logic (Phinite's flow builder / code editor / SDK — whichever they provide):
1. When a goal arrives → send a `TaskRequest` to `analyst@v1`.
2. When Analyst returns → send a `TaskRequest` to `writer@v1` with the analyst's findings as payload.
3. When Writer returns → return the report to the user.

**Message shape:** use [schemas/task-request.json](C:/Users/dimplagarwal/agent-marketplace-prep/schemas/task-request.json) and [schemas/task-result.json](C:/Users/dimplagarwal/agent-marketplace-prep/schemas/task-result.json).

## E4 — Deploy all three to production

## E5 — End-to-end test
1. Open [demo/sample-input.json](C:/Users/dimplagarwal/agent-marketplace-prep/demo/sample-input.json).
2. Copy the `happy_path.goal` text + dataset.
3. Submit to your Orchestrator.
4. You should get a written report back.

**If this works → YOU ARE ELIGIBLE FOR THE PRIZE.** Take a 5-minute break. You earned it.

---

# PART F — BUILD: SLICE 3 (governance)

> **Goal:** Separation of duties enforced by signatures. ~45 minutes.

## F1 — Create the Compliance agent
- Use [agents/compliance.md](C:/Users/dimplagarwal/agent-marketplace-prep/agents/compliance.md).
- Skills: `policy.check`, `policy.explain`.

## F2 — Create the Governor agent
- Use [agents/governor.md](C:/Users/dimplagarwal/agent-marketplace-prep/agents/governor.md).
- Skills: `action.approve`, `action.veto`, `audit.log`.
- **Important:** set a shared secret as an environment variable (or Phinite secret) named `GOVERNOR_SECRET`. Pick a random string.

## F3 — Create the Executor agent
- Use [agents/executor.md](C:/Users/dimplagarwal/agent-marketplace-prep/agents/executor.md).
- Skill: `action.execute`.
- Give it the **same** `GOVERNOR_SECRET` env var.

## F4 — Implement Governor's signing logic
- Reference: [skeleton/governor_pseudocode.py](C:/Users/dimplagarwal/agent-marketplace-prep/skeleton/governor_pseudocode.py).
- Translate the `evaluate()`, `approve()`, `veto()` functions into Phinite's runtime (Python / JS / whatever they support).
- HMAC sign over `request_id|payload_hash|decision`.

## F5 — Implement Executor's verification logic
- Reference: [skeleton/executor_pseudocode.py](C:/Users/dimplagarwal/agent-marketplace-prep/skeleton/executor_pseudocode.py).
- Translate the `verify()` and `handle_execute_request()` functions.
- On any verification failure → return `{ "status": "refused", "reason": "..." }`.

## F6 — Update Orchestrator
Insert two new steps in its flow:
1. After Analyst + Writer → call Compliance with the proposed output.
2. Before any side effect → call Governor for approval.
3. Forward approval + action to Executor.

Message shapes: [schemas/approval-request.json](C:/Users/dimplagarwal/agent-marketplace-prep/schemas/approval-request.json), [schemas/approval-response.json](C:/Users/dimplagarwal/agent-marketplace-prep/schemas/approval-response.json), [schemas/execute-request.json](C:/Users/dimplagarwal/agent-marketplace-prep/schemas/execute-request.json).

## F7 — Deploy all 6 agents

## F8 — Test both paths
**Happy path:**
1. Submit `happy_path.goal` → full flow runs → email is "sent" (mock) → audit log shows everything.

**Refusal path:**
1. Modify Orchestrator (or send a manual message) per `tampered_path` in [demo/sample-input.json](C:/Users/dimplagarwal/agent-marketplace-prep/demo/sample-input.json) — strip the signature before sending to Executor.
2. Executor should return `status: refused`.

**If both work → governance is real. Move to Slice 4.**

---

# PART G — BUILD: SLICE 4 (dynamic discovery)

> **Goal:** Orchestrator stops hardcoding peers, uses Registry queries. ~20 minutes.

## G1 — Replace hardcoded peer IDs in Orchestrator
- In Orchestrator's code, wherever you have `to: "analyst@v1"` hardcoded:
  - Replace with: `to = registry.find(capability="data.analyze", trust="production").best().agent_id`.
- Same for Writer, Compliance, Executor.
- Reference: [skeleton/orchestrator_pseudocode.py](C:/Users/dimplagarwal/agent-marketplace-prep/skeleton/orchestrator_pseudocode.py), the `registry_lookup_one()` function.

## G2 — Re-deploy Orchestrator

## G3 — Test
- Submit `happy_path.goal` → should behave identically to Slice 3.
- **Then:** in Phinite's Registry, rename `analyst@v1` to `analyst@v1-renamed`.
- Re-submit. Should still work (Orchestrator finds it via capability, not name).

---

# PART H — BUILD: SLICE 5 (the kill shot)

> **Goal:** Demonstrate adding a new capability mid-demo with zero code changes.
> **DO NOT** do this until your demo. Practice it ONCE to verify, then leave it ready.

## H1 — Rehearse once now
1. Open [demo/translator-agent.md](C:/Users/dimplagarwal/agent-marketplace-prep/demo/translator-agent.md).
2. Create the Translator agent on Phinite using the prompt + skill from that file.
3. Deploy to production.
4. Submit `translate_demo.goal` from `sample-input.json`.
5. Orchestrator should discover Translator and use it.

## H2 — Now DELETE the Translator agent
- After verifying it works, **delete it** from Phinite.
- You will re-register it LIVE during the demo. That's the moment.

---

# PART I — ADVANCED (only if time remains)

Open [advanced/README.md](C:/Users/dimplagarwal/agent-marketplace-prep/advanced/README.md). Pick in this order:

## I1 — Slice 6 (Red Team) — ~15 min, biggest wow
Follow [advanced/slice-6-red-team.md](C:/Users/dimplagarwal/agent-marketplace-prep/advanced/slice-6-red-team.md). This single addition transforms the demo from "I built a system" to "I built a system and proved it's robust."

## I2 — Slice 9 (Policy hot-reload) — ~10 min
Follow [advanced/slice-9-policy-as-code.md](C:/Users/dimplagarwal/agent-marketplace-prep/advanced/slice-9-policy-as-code.md). Use the policy file at [advanced/policies/policy.json](C:/Users/dimplagarwal/agent-marketplace-prep/advanced/policies/policy.json).

## I3 — Slice 10 (Budget) — ~10 min
Follow [advanced/slice-10-budget.md](C:/Users/dimplagarwal/agent-marketplace-prep/advanced/slice-10-budget.md). Stacks on top of Slice 9 cleanly.

## I4 — Slice 7 / 8 — only if you still have 30+ min each
Skip these unless you're flying.

---

# PART J — PRE-DEMO (30 minutes before judging)

## J1 — Stop building  *(this is the hardest step)*
Whatever you've built — **stop adding things now.** Polish beats new features at demo time.

## J2 — One full dry run
- Run the entire demo end-to-end **alone**, using [demo-script.md](C:/Users/dimplagarwal/agent-marketplace-prep/demo-script.md).
- Time it.
- Note what windows you need open.

## J3 — Set up demo windows
Arrange before judges arrive:
- **Window 1:** Phinite Registry (showing all your agents live)
- **Window 2:** Audit log (live tail)
- **Window 3:** Input panel (where you submit goals)
- **Window 4:** VS Code with [demo/translator-agent.md](C:/Users/dimplagarwal/agent-marketplace-prep/demo/translator-agent.md) open, ready to paste for the kill shot

## J4 — Have these copy-paste ready in scratch
- The `happy_path.goal` text
- The `translate_demo.goal` text
- The Translator registration JSON
- (If S9 done) The edited policy.json showing `min_analyst_confidence: 0.95`

## J5 — Re-read [judges-qa-cheatsheet.md](C:/Users/dimplagarwal/agent-marketplace-prep/advanced/judges-qa-cheatsheet.md)
You will get questions. These are the answers. Skim, don't memorize.

## J6 — Drink water. Breathe. You've got this.

---

# PART K — THE DEMO  *(≤60 seconds, follow demo-script.md exactly)*

Just follow [demo-script.md](C:/Users/dimplagarwal/agent-marketplace-prep/demo-script.md). It's already written word-for-word.

**Three rules:**
1. **Open with the one-line pitch.** Memorized, confident.
2. **Don't apologize more than once** if something breaks. Move on.
3. **Close strong.** Even if the kill shot fails, end with: *"Six identities, scoped skills, A2A negotiation, governance, full lifecycle. Built today on Phinite."*

---

# PART L — AFTER THE DEMO

## L1 — Q&A
Use [judges-qa-cheatsheet.md](C:/Users/dimplagarwal/agent-marketplace-prep/advanced/judges-qa-cheatsheet.md). For any question you don't have a prepared answer for, say:
> *"Honest answer — I haven't solved that yet. My instinct would be [your best guess]. What's Phinite's recommended pattern?"*

This is the strongest possible answer to a hard question. It shows honesty + technical instinct + curiosity about their platform.

## L2 — Thank the Phinite team
By name, if you remember. They're judging — and they're also people you might work with later.

## L3 — Take a photo of your live agents in the Registry
Whether you win or not, this is portfolio material.

---

# Time Budget Summary

| Block | Time | What |
|---|---|---|
| Walkthrough + notes | 0:00 – 0:45 | Listen, take notes, ask questions |
| Slice 1 | 0:45 – 1:05 | One agent live |
| Slice 2 | 1:05 – 1:35 | **Eligibility secured** |
| Slice 3 | 1:35 – 2:20 | Governance enforced |
| Slice 4 | 2:20 – 2:40 | Dynamic discovery |
| Slice 5 prep | 2:40 – 2:55 | Rehearse the kill shot, then delete |
| Lunch / break | 2:55 – 3:15 | Eat. Don't skip this. |
| Advanced (S6, S9, S10) | 3:15 – 4:00 | Big wins per minute |
| Pre-demo polish | 4:00 – 4:30 | Stop building. Dry run. Windows. |

Doors at 11:00, ends 15:30 = 4.5 hours. This plan fits with ~30 min of buffer.

---

# What to Do If You Fall Behind

| Where you are at 14:00 | Action |
|---|---|
| Still on Slice 1–2 | **Drop everything else.** Get Slice 2 deployed, period. Eligibility is the prize gate. |
| Done Slice 3 | Skip Slice 4, jump to Slice 6 (Red Team). More dramatic. |
| Done Slice 4 | Skip Slice 5 prep, do Slice 6. The kill shot is nice; the Red Team is nicer. |
| Done Slice 5 | Add Slice 6. Stop. Polish. |

**Golden rule:** at 14:30 sharp, **stop building**. The last hour is for polish, dry runs, and resting your voice for the demo.
