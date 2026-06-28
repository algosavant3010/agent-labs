"""
Executor pseudo-code. Verifies Governor's signature BEFORE doing anything.
This file mirrors governor_pseudocode.py — same HMAC scheme.
"""

import hashlib
import hmac
import json
import os
from datetime import datetime, timezone


GOVERNOR_SECRET = os.environ.get("GOVERNOR_SECRET", "demo-only-change-me")


def canonical_hash(obj: dict) -> str:
    return hashlib.sha256(
        json.dumps(obj, sort_keys=True, separators=(",", ":")).encode()
    ).hexdigest()


def verify(approval: dict, action: dict) -> tuple[bool, str]:
    if approval.get("decision") != "approve":
        return False, "not_approved"
    if "signature" not in approval:
        return False, "missing_signature"

    # not expired?
    try:
        expires = datetime.fromisoformat(approval["expires_at"])
        if expires <= datetime.now(timezone.utc):
            return False, "expired"
    except Exception:
        return False, "bad_expiry"

    # payload hash matches?
    expected_hash = canonical_hash(action.get("payload", {}))
    # signature is over (request_id | payload_hash | decision)
    signed_payload = f"{approval['request_id']}|{expected_hash}|approve"
    expected_sig = hmac.new(
        GOVERNOR_SECRET.encode(), signed_payload.encode(), hashlib.sha256
    ).hexdigest()
    if not hmac.compare_digest(expected_sig, approval["signature"]):
        return False, "invalid_signature"

    return True, "ok"


def handle_execute_request(msg: dict) -> dict:
    action = msg["action"]
    approval = msg["approval"]

    ok, reason = verify(approval, action)
    if not ok:
        audit_refuse(msg, reason)
        return {"status": "refused", "reason": reason}

    # ---- perform the side effect ----
    # sandbox: route to mock; production: route to real (but safe) endpoint
    result = perform_action(action)
    audit_succeed(msg, result)
    return {"status": "ok", "result": result}


def perform_action(action: dict) -> dict:
    """Actually do the thing. Stub per action.type."""
    t = action["type"]
    if t == "send_email":
        ...  # call email provider (or mock)
    elif t == "db.write":
        ...
    elif t == "api.call":
        ...
    return {"performed": True}


def audit_refuse(msg, reason):
    ...

def audit_succeed(msg, result):
    ...
