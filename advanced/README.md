# Advanced Layers — Optional Slices 6–10

Add these **only after Slices 1–5 are deployed and working**. Each is self-contained: you can do any subset, in any order. Pick by remaining time and demo impact.

---

## Impact-vs-Effort Map

| Slice | What it adds | Demo wow | Effort | Recommendation |
|---|---|---|---|---|
| **S6 — Red Team Agent** | A 7th agent that actively tries to bypass governance — and fails publicly | **★★★★★** | Low | **Do this first.** Biggest wow per minute. |
| **S7 — Signed Provenance Chain** | Every artifact carries a chain of signatures from every agent that touched it | ★★★★ | Medium | Enterprise gold. Pair with Red Team for max effect. |
| **S8 — Capability Bidding** | Multiple agents compete for each task; cheapest/fastest wins | ★★★★ | Medium | Makes "marketplace" literal. |
| **S9 — Policy-as-Code + Hot Reload** | Governor's rules live in a versioned, signed policy file; update mid-demo | ★★★ | Low | Cheap, looks professional. |
| **S10 — Budget Enforcement** | Each agent reports cost; Governor vetoes if budget exceeded | ★★★ | Low | Enterprise loves cost controls. |

Files for each slice live in this folder. Each includes: prompt(s), schema additions, demo line, and how to fit it into the existing system.

---

## Recommended Order if You Have Time

1. **S6 (Red Team)** — 15 min build, transforms the demo
2. **S9 (Policy hot-reload)** — 10 min build, slips into S6 demo naturally
3. **S10 (Budget)** — 10 min build, adds another veto reason
4. **S7 (Provenance)** — 30 min, only if you have it
5. **S8 (Bidding)** — 30 min, only if you have it

---

## Updated Demo Order (if you do S6 + S9 + S10)

After the original kill shot:

> "One more thing. This agent — the Red Team — has been trying to break my system the whole demo. Look at the audit log."
>
> *Scroll audit log — show every bypass attempt blocked.*
>
> "And the policy enforcing all of this? Versioned, signed, hot-reloadable."
>
> *Update the policy file live → Governor picks it up → next request enforces new rule.*
>
> "Six identities became eight. Governance held. **That's production-ready multi-agent.**"
