# Slice 9 — Policy-as-Code + Hot Reload

Governor's approval rules are not hardcoded — they live in a **versioned, signed policy file** that can be updated **live, mid-demo**, without redeploying any agent.

---

## Why this wins

Real enterprises change policy weekly. Redeploying agents every time policy changes is a non-starter. Showing Governor pick up a new policy version live is a clean, believable enterprise story.

---

## Policy File Format

```json
{
  "policy_version": "2026-06-28.v3",
  "signed_by": "policy-owner@phinite-event",
  "signature": "...",
  "rules": {
    "min_analyst_confidence": 0.7,
    "require_policy_check_passed": true,
    "allowed_action_types": ["send_email", "db.write", "api.call"],
    "target_allowlist": {
      "sandbox": ["mock://", "demo@phinite.ai"],
      "production": ["demo@phinite.ai"]
    },
    "max_action_value_usd": 100000,
    "require_reason_min_length": 10
  }
}
```

Save as `policies/policy.json`.

---

## Governor Changes

In Governor's prompt + skeleton:
1. On every `ApprovalRequest`, **re-read** `policies/policy.json` (or poll every 5s).
2. Verify the file's signature against the policy owner's public key. If invalid → reject all approvals until fixed.
3. Apply the rules from the file, not from hardcoded values.
4. Log the `policy_version` used in every audit entry.

---

## Demo Line

> "One last thing. The rules Governor enforces aren't baked into Governor's code. They live here." *Open `policies/policy.json`.*
>
> "Current version: `2026-06-28.v3`. Let me tighten it." *Edit `min_analyst_confidence` from 0.7 to 0.95, re-sign, save.*
>
> "Re-run the same goal. The Analyst returned 0.85 confidence — under our previous rule that passed, now it fails." *Submit goal → Governor vetoes with `low_analyst_confidence`.*
>
> "**Policy changed in production. Zero redeploys. Full audit trail.**"

---

## Effort

About 10 minutes. Mostly a refactor of Governor to read rules from a file instead of constants. Add the signature check last if time allows.
