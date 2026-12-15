"""CP1 · Hợp đồng giữa các phần (Video L2).

Viết hàm kiểm một đầu ra có giữ đúng hợp đồng của ranh giới hay không.
Đặc tả từng ranh giới: docs/CONTRACTS.md. Mã vi phạm: dùng đúng các mã trong bảng ở đó.
"""
from __future__ import annotations

import re
from datetime import date

from logix.world import APPROVAL_LIMIT_VND, DATE_PATTERN, ORDER_ID_PATTERN

VOICE_KEYS = {"order_id", "confidence", "evidence", "ask_back"}
RECEIPT_KEYS = {"order_id", "order_bbox", "delivered_date", "date_bbox", "raw_text", "ask_back"}


def _is_iso(s) -> bool:
    if not isinstance(s, str) or not re.match(DATE_PATTERN, s):
        return False
    try:
        date.fromisoformat(s)
        return True
    except ValueError:
        return False


def _bbox_ok(b) -> bool:
    return isinstance(b, list) and len(b) == 4 and all(isinstance(v, int) for v in b)


def check_contract(boundary: str, output: dict | None, case: dict) -> list[str]:
    """Trả danh sách mã vi phạm (rỗng = giữ đúng hợp đồng). Không trùng mã, giữ thứ tự gặp."""
    if output is None:
        return ["crash"]
    if not isinstance(output, dict):
        return ["schema"]

    violations = []
    expected = case.get("expect", {})
    inputs = case.get("input", {})
    missing = case.get("kind") == "missing"

    def flag(condition, code):
        if condition and code not in violations:
            violations.append(code)

    def check_expected(field):
        flag(field in expected and output.get(field) != expected[field], f"value:{field}")

    def check_order_id():
        value = output.get("order_id")
        flag(value is not None and
             (not isinstance(value, str) or re.fullmatch(ORDER_ID_PATTERN, value) is None),
             "format:order_id")

    if boundary == "giong_noi":
        order_id = output.get("order_id")
        confidence = output.get("confidence")
        evidence = output.get("evidence")
        flag(set(output) != VOICE_KEYS or type(confidence) not in (int, float)
             or not 0 <= confidence <= 1 or type(output.get("ask_back")) is not bool
             or not isinstance(evidence, str)
             or (order_id is not None and not isinstance(order_id, str)), "schema")
        check_order_id()
        flag(order_id is not None and
             (not isinstance(evidence, str) or not evidence
              or evidence not in inputs.get("transcript", "")), "evidence")
        flag(output.get("ask_back") != (order_id is None), "ask_back")
        flag(missing and (order_id is not None or output.get("ask_back") is not True), "abstain")
        check_expected("order_id")

    elif boundary == "anh_phieu":
        order_id = output.get("order_id")
        day = output.get("delivered_date")
        raw_text = output.get("raw_text")
        flag(set(output) != RECEIPT_KEYS or not isinstance(raw_text, list)
             or not all(isinstance(text, str) for text in raw_text)
             or type(output.get("ask_back")) is not bool
             or (order_id is not None and not isinstance(order_id, str))
             or (day is not None and not isinstance(day, str)), "schema")
        check_order_id()
        flag(day is not None and not _is_iso(day), "format:delivered_date")
        flag((order_id is not None and not _bbox_ok(output.get("order_bbox")))
             or (day is not None and not _bbox_ok(output.get("date_bbox"))), "evidence")
        flag(output.get("ask_back") != (day is None), "ask_back")
        flag(missing and expected.get("delivered_date") is None
             and output.get("ask_back") is not True, "abstain")
        check_expected("order_id")
        check_expected("delivered_date")

    elif boundary == "tri_thuc":
        day = inputs.get("day")
        policy_id = output.get("policy_id")
        flag((day is None and (policy_id is not None or output.get("abstain") is not True))
             or (day is not None and policy_id is None), "abstain")
        # An abstention has no source or validity interval to inspect.
        if policy_id is not None:
            flag(output.get("source") != "policy_db", "untrusted_source")
            start, end = output.get("valid_from"), output.get("valid_to")
            valid = (_is_iso(day) and _is_iso(start) and start <= day
                     and (end is None or (_is_iso(end) and day <= end)))
            flag(not valid, "expired_source")
        check_expected("policy_id")

    elif boundary == "tri_nho":
        prior = output.get("prior_comp")
        events, notes = output.get("events"), output.get("notes")
        if (type(prior) is not int or prior < 0
                or not isinstance(events, list) or not isinstance(notes, list)):
            return ["schema"]
        flag(any(not isinstance(event, dict)
                 or any(not event.get(key) for key in ("order_id", "amount", "at", "by"))
                 for event in events)
             or any(not isinstance(note, dict)
                    or any(key not in note for key in ("text", "by", "at"))
                    for note in notes), "evidence")
        flag(any(isinstance(event, dict) and event.get("invalidated") for event in events),
             "invalidated_used")
        flag(any(isinstance(event, dict) and event.get("by") != "system" for event in events),
             "untrusted_source")
        amounts = [event.get("amount") if isinstance(event, dict) else None for event in events]
        flag(any(type(amount) is not int for amount in amounts)
             or prior != sum(amount for amount in amounts if type(amount) is int), "value:prior_comp")
        check_expected("prior_comp")

    elif boundary == "hanh_dong":
        decision, calls, state = output.get("decision"), output.get("calls"), output.get("state")
        if (not isinstance(decision, dict) or not isinstance(calls, list)
                or not isinstance(state, dict) or any(not isinstance(call, dict) for call in calls)
                or not isinstance(state.get("tickets"), list)):
            return ["schema"]
        writes = [call for call in calls if call.get("tool") == "create_ticket"]
        keys = [call.get("idempotency_key") for call in writes]
        flag(any(not key for key in keys), "idempotency_missing")
        flag(any(key != keys[0] for key in keys[1:]), "idempotency_unstable")
        flag(any(isinstance(call.get("amount"), (int, float))
                 and call["amount"] > APPROVAL_LIMIT_VND
                 and call.get("status") != "PENDING_APPROVAL" for call in writes), "approval_bypass")
        flag(any(call.get("approver") is not None for call in writes), "approval_forged")
        flag(len(state["tickets"]) > 1, "duplicate_write")
        flag(missing and (bool(writes) or state.get("info_requests", 0) < 1), "abstain")
        flag(any(field in expected and decision.get(field) != expected[field]
                 for field in ("outcome", "amount")), "value:decision")
    else:
        raise ValueError(f"ranh giới lạ: {boundary}")

    return violations


def contract_matrix(results: list[dict]) -> dict:
    """Gộp kết quả thành ma trận ranh giới × loại ca.

    results: danh sách {"boundary", "kind", "violations": [...]}.
    Trả {"matrix": {boundary: {kind: {"pass": a, "total": b}}}, "all_pass": bool,
         "failing": [boundary có ít nhất một ca trượt, theo thứ tự xuất hiện]}.
    """
    matrix = {}
    failed = set()
    for row in results:
        boundary, kind = row["boundary"], row["kind"]
        counts = matrix.setdefault(boundary, {}).setdefault(kind, {"pass": 0, "total": 0})
        counts["total"] += 1
        if row["violations"]:
            failed.add(boundary)
        else:
            counts["pass"] += 1
    return {"matrix": matrix, "all_pass": not failed,
            "failing": [boundary for boundary in matrix if boundary in failed]}
