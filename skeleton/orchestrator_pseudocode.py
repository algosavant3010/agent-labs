"""
Orchestrator pseudo-code.

This is NOT runnable. It is a structural reference you map onto Phinite's
SDK / primitives on the day. The function names assume a Phinite-like client
called `phinite`. Replace with whatever they actually expose.

The shape of the logic, the order of steps, and the governance gate are
what matter — keep those identical no matter what their API looks like.
"""

import hashlib
import json
import uuid


# ---------- helpers ----------

def canonical_hash(obj: dict) -> str:
    """Stable sha256 of a JSON object — used for approval payload_hash."""
    return hashlib.sha256(
        json.dumps(obj, sort_keys=True, separators=(",", ":")).encode()
    ).hexdigest()


def decompose_goal(goal_text: str) -> list[dict]:
    """
    Ask the LLM (your own prompt) to turn a goal into an ordered list of steps.
    Each step has: { "capability": "...", "input": {...} }
    The final step may be of capability 'action.execute'.
    """
    ...  # LLM call here


# ---------- main orchestration ----------

def run(goal_text: str, user_id: str):
    steps = decompose_goal(goal_text)
    context = {"user_id": user_id, "results": []}
    analyst_confidence = None
    policy_passed = None

    for step in steps:
        capability = step["capability"]

        # ---- governance gate before any side effect ----
        if capability == "action.execute":
            approval = request_approval(
                action=step["input"],
                context={
                    "policy_checks_passed": bool(policy_passed),
                    "analyst_confidence": analyst_confidence or 0.0,
                },
            )
            if approval["decision"] != "approve":
                return {"status": "vetoed", "reason": approval["reason"]}

            executor_id = registry_lookup_one("action.execute")
            result = a2a_send(
                to=executor_id,
                msg={
                    "msg_type": "ExecuteRequest",
                    "action": step["input"],
                    "approval": approval,
                },
            )
            context["results"].append(result)
            continue

        # ---- normal specialist hiring via Registry ----
        peer_id = registry_lookup_one(capability)  # highest-trust match
        audit("registry.hired", actor="orchestrator@v1",
              details={"capability": capability, "peer": peer_id})

        result = a2a_send(
            to=peer_id,
            msg={
                "msg_type": "TaskRequest",
                "task_id": str(uuid.uuid4()),
                "from": "orchestrator@v1",
                "to": peer_id,
                "capability": capability,
                "payload": step["input"],
                "deadline_ms": 15000,
            },
        )

        if result["status"] != "ok":
            # retry once with next-best peer
            peer_id = registry_lookup_next(capability, exclude=[peer_id])
            if peer_id is None:
                return {"status": "error",
                        "reason": f"no_peer_for:{capability}"}
            result = a2a_send(to=peer_id, msg={...})

        # track signals used by Governor later
        if capability == "data.analyze":
            analyst_confidence = result["result"].get("confidence", 0.0)
        if capability == "policy.check":
            policy_passed = result["result"].get("passed", False)

        context["results"].append(result)

    return {"status": "ok", "context": context}


# ---------- governance ----------

def request_approval(action: dict, context: dict) -> dict:
    """Send an ApprovalRequest to Governor. Returns the ApprovalResponse."""
    req = {
        "msg_type": "ApprovalRequest",
        "request_id": str(uuid.uuid4()),
        "from": "orchestrator@v1",
        "to": "governor@v1",
        "proposed_action": {
            "type": action["type"],
            "target": action["target"],
            "payload_hash": canonical_hash(action.get("payload", {})),
            "reason": action.get("reason", "no reason given"),
        },
        "context": context,
    }
    audit("approval.requested", actor="orchestrator@v1",
          request_id=req["request_id"])
    return a2a_send(to="governor@v1", msg=req)


# ---------- Registry + A2A + audit (Phinite primitives — map on the day) ----------

def registry_lookup_one(capability: str) -> str:
    """phinite.registry.find(capability=..., trust='production').best()"""
    ...

def registry_lookup_next(capability: str, exclude: list[str]) -> str | None:
    ...

def a2a_send(to: str, msg: dict) -> dict:
    """phinite.a2a.send(to=..., msg=...) -> response dict"""
    ...

def audit(event: str, actor: str, **kw):
    """Call Governor's audit.log skill, or Phinite's built-in audit sink."""
    ...
