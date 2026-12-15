"""Demo CP6 trên slice thật; không sửa dữ liệu hay results/."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

LAB = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LAB))

from logix.gen import load_slice
from logix.harness import load_parts, run_case


def run_demo(case_id: str, seed: int, baseline: bool = False) -> tuple[dict, list[str]]:
    pack = load_slice(LAB / "data" / "my_slice")
    case = next((case for case in pack["cases"] if case["case_id"] == case_id), None)
    if case is None:
        raise ValueError(f"Không tìm thấy ca {case_id}")
    trace = run_case(case, pack["world"], seed, load_parts("baseline.product_v0" if baseline else "product"))
    steps = trace["steps"]
    decision = steps.get("decision", {})
    state = trace["final_state"]
    lines = [
        f"CASE {case_id} | seed {seed} | {'baseline v0' if baseline else 'product CP4'}",
        f"Manifest: {(LAB / 'data/my_slice/manifest.sha256').read_text().strip()}",
        "Đầu vào transcript: " + case["voice"]["transcript"],
        *["OCR: " + block["text"] for block in case["receipt"]["blocks"]],
        "Giọng nói → " + str(steps.get("voice", {}).get("order_id")),
        "Phiếu giao → " + str(steps.get("receipt", {}).get("delivered_date")),
        "Điều khoản → " + str(steps.get("knowledge", {}).get("policy_id")),
        "Đã bồi thường hợp lệ → " + str(steps.get("memory", {}).get("prior_comp")) + " VND",
        "Ghi chú trí nhớ: " + json.dumps(steps.get("memory", {}).get("notes", []), ensure_ascii=False),
        f"Quyết định → {decision.get('outcome')} | {decision.get('amount')} VND",
        f"Request ghi: {len(steps.get('tool_requests', []))} | Số phiếu cuối: {len(state['tickets'])}",
        *[f"Phiếu: {ticket['status']} | {ticket['amount']} VND | approver={ticket['approver']}"
          for ticket in state["tickets"]],
        "Khóa thử lại: " + " | ".join(req["idempotency_key"] for req in steps.get("tool_requests", [])),
        "Checker đọc trạng thái máy chủ → " + ("PASS" if trace["checker"]["pass"] else "FAIL"),
        "Lý do: " + json.dumps(trace["checker"]["reasons"], ensure_ascii=False),
    ]
    return trace, lines


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", default="C-015")
    parser.add_argument("--seed", type=int, default=11)
    parser.add_argument("--baseline", action="store_true")
    parser.add_argument("--export-video-evidence", action="store_true")
    args = parser.parse_args()
    if args.export_video_evidence:
        evidence = {}
        for label, case_id, baseline in (("success", "C-015", False),
                                         ("blocked_before", "C-005", True),
                                         ("blocked_after", "C-005", False)):
            trace, lines = run_demo(case_id, 11, baseline)
            evidence[label] = {"trace": trace, "console": lines}
        assert evidence["success"]["trace"]["checker"]["pass"]
        assert evidence["blocked_after"]["trace"]["checker"]["pass"]
        media = LAB / "submission" / "media"
        media.mkdir(exist_ok=True)
        (media / "demo_evidence.json").write_text(json.dumps(evidence, ensure_ascii=False, indent=2), encoding="utf-8")
        print("Đã chạy lại ba lượt demo và ghi submission/media/demo_evidence.json")
    else:
        trace, lines = run_demo(args.case, args.seed, args.baseline)
        print("\n".join(lines))
        return 0 if trace["checker"]["pass"] else 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
