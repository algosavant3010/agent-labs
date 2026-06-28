"""
Governor pseudo-code. Map onto Phinite's primitives on the day.

If Phinite gives you built-in signing primitives, use them and delete the
HMAC bits. Otherwise the HMAC path below works fine for the demo.
"""

import hashlib
import hmac
import json
import os
from datetime import datetime, timedelta, timezone


# Shared secret known only to Governor (and verified by Executor).
# In a real system this would be an asymmetric key. HMAC is fine for the demo.
GOVERNOR_SECRET = os.environ.get("GOVERNOR_SECRET", "demo-only-change-me")

ALLOWED_ACTION_TYPES = {"send_email", "db.write", "api.call"}

# Tier-scoped targets. Tighten this in production.
SANDBOX_TARGETS = {"mock://", "demo@phinite.ai"}
PRODUCTION_TARGETS = {"demo@phinite.ai"}  # explicitly small for the demo


def sign(payload: str) -> str:
    return hmac.new(
        GOVERNOR_SECRET.encode(), payload.encode(), hashlib.sha256
    ).hexdigest()


def evaluate(req: dict, trust_tier: str) -> dict:
    action = req["proposed_action"]
    ctx = req.get("context", {})

    # rule 1: policy must have passed
    if not ctx.get("policy_checks_passed"):
        return veto(req, "policy_checks_failed")

    # rule 2: analyst confidence floor
    if ctx.get("analyst_confidence", 0.0) < 0.7:
        return veto(req, "low_analyst_confidence")

    # rule 3: action type allowlist
    if action["type"] not in ALLOWED_ACTION_TYPES:
        return veto(req, f"action_type_not_allowed:{action['type']}")

    # rule 4: target allowlist per trust tier
    allowed = PRODUCTION_TARGETS if trust_tier == "production" else SANDBOX_TARGETS
    if not any(action["target"].startswith(t) or action["target"] == t for t in allowed):
        return veto(req, f"target_not_allowed:{action['target']}")

    # rule 5: reason required
    if not action.get("reason"):
        return veto(req, "missing_reason")

    # all rules pass -> sign and approve
    return approve(req)


def approve(req: dict) -> dict:
    decision = "approve"
    expires_at = (datetime.now(timezone.utc) + timedelta(seconds=60)).isoformat()
    signed_payload = f"{req['request_id']}|{req['proposed_action']['payload_hash']}|{decision}"
    signature = sign(signed_payload)

    response = {
        "msg_type": "ApprovalResponse",
        "request_id": req["request_id"],
        "decision": decision,
        "reason": "all_rules_passed",
        "signature": signature,
        "expires_at": expires_at,
    }
    audit_append("approval.granted", req, response)
    return response


def veto(req: dict, reason: str) -> dict:
    response = {
        "msg_type": "ApprovalResponse",
        "request_id": req["request_id"],
        "decision": "veto",
        "reason": reason,
        "expires_at": (datetime.now(timezone.utc) + timedelta(seconds=60)).isoformat(),
    }
    audit_append("approval.vetoed", req, response)
    return response


def audit_append(event: str, req: dict, resp: dict):
    """Append an entry to the audit log sink (Phinite-provided or a file)."""
    entry = {
        "ts": datetime.now(timezone.utc).isoformat(),
        "event": event,
        "actor": "governor@v1",
        "request_id": req["request_id"],
        "details": {
            "action_type": req["proposed_action"]["type"],
            "target": req["proposed_action"]["target"],
            "decision": resp["decision"],
            "reason": resp["reason"],
        },
    }
    # append to wherever the audit log lives — file, Phinite sink, etc.
    ...
