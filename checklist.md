# Checklist

## Night Before
- [ ] Read `README.md` once start-to-finish
- [ ] Rehearse `demo-script.md` out loud at least 3 times (target ≤ 60 seconds)
- [ ] Skim every agent prompt in `agents/`
- [ ] Make sure laptop is charged + charger packed
- [ ] Phinite account credentials ready (or note that they're given on the day)
- [ ] This entire folder copied to laptop AND to USB / cloud as backup

## Arrival
- [ ] Get free Phinite credits redeemed early
- [ ] Find power outlet + stable wifi
- [ ] Open this folder in VS Code
- [ ] Open Phinite docs / console in browser

## During Walkthrough — Take Notes On
- [ ] How to register an agent + advertise skills in the Registry
- [ ] How to send an A2A message (sync? async? what's the message envelope?)
- [ ] How to query the Registry for agents by capability
- [ ] How sandbox → production promotion works
- [ ] Do they provide signing / approval primitives, or do I roll my own?
- [ ] Where the audit / observability dashboard lives (great for the demo)

## Build (follow `build-order.md` strictly)
- [ ] Slice 1: Hello Registry — one agent deployed to production
- [ ] Slice 2: Static pipeline — Orchestrator + Analyst + Writer deployed
- [ ] Slice 3: Governor + Executor — separation of duties enforced
- [ ] Slice 4: Dynamic discovery — Registry lookups replace hardcoded wiring
- [ ] Slice 5: Live extensibility — new agent registered mid-demo

## Pre-Demo (30 min before judging)
- [ ] One full dry-run end-to-end
- [ ] Audit log visible on a second tab/window
- [ ] `demo/translator-agent.md` ready to paste for the kill shot
- [ ] Sample input from `demo/sample-input.json` loaded
- [ ] Backup: if dynamic discovery breaks, fall back to slice 3 (still impressive)

## Demo
- [ ] Open with the one-line pitch
- [ ] Run the happy path
- [ ] Run the veto / refusal moment
- [ ] Do the kill shot (register new agent live)
- [ ] Close with: "Six identities, scoped skills, A2A negotiation, governance, full lifecycle. Built today on Phinite."
