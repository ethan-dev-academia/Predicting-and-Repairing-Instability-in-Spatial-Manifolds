"""Compare the original and revised parsers on saved PRISM native responses."""

import argparse
import json
import re
from collections import Counter, defaultdict
from pathlib import Path


FIELDS = {
    "FINAL": r"([01])",
    "VALUES": r"v1\s*=\s*([01])\s*,\s*v2\s*=\s*([01])\s*,\s*v3\s*=\s*([01])",
}


def extract(response, name):
    """Ignore empty headings and require one answer-bearing field."""
    lines = [line.strip() for line in response.splitlines() if line.strip()]
    candidates = []
    heading = False
    for index, line in enumerate(lines):
        if re.fullmatch(r"(?:Final(?: answer| values)?|Values)\s*:", line, re.I):
            heading |= line.upper().startswith(name)
            continue
        plain = re.fullmatch(rf"{name}\s*:\s*(.+)", line, re.I)
        latex = re.fullmatch(rf"\\text\{{{name}\s*:\s*\}}\s*(.+)", line, re.I)
        if plain:
            candidates.append(plain[1])
        if latex and 0 < index < len(lines) - 1:
            if lines[index - 1] == r"\[" and lines[index + 1] == r"\]":
                candidates.append(latex[1])

    if len(candidates) > 1:
        return "ambiguous", None
    if not candidates:
        return ("malformed" if heading else "missing"), None
    match = re.fullmatch(FIELDS[name], candidates[0])
    return ("ok", tuple(map(int, match.groups()))) if match else ("malformed", None)


def expected(bits):
    v1, v2, v3 = bits
    return {
        "v1": v1, "v2": v2, "v3": v3,
        "AND": int(all(bits)), "OR": int(any(bits)),
        "majority": int(sum(bits) >= 2), "XOR": sum(bits) % 2,
    }


def summarize(records, *, revised):
    counts = Counter()
    correct_by_label = Counter()
    total_by_label = Counter()
    for truth, query, raw in records:
        if revised:
            answer_status, final = extract(raw["response"], "FINAL")
            answer = final[0] if final is not None else None
            values_status, values = extract(raw["response"], "VALUES")
        else:
            answer_status, answer = raw["answer_status"], raw["answer"]
            values_status, values = raw["values_status"], raw["values"]

        label = expected(truth)[query]
        total_by_label[label] += 1
        correct_by_label[label] += answer == label
        counts[f"answer_{answer_status}"] += 1
        counts[f"values_{values_status}"] += 1
        counts["at_cap"] += raw["stop"] == "cap"
        if values is not None:
            counts["computation_n"] += 1
            counts["computation_errors"] += tuple(values) != tuple(truth)
            if answer is not None:
                counts["composition_n"] += 1
                counts["composition_errors"] += answer != expected(values)[query]

    n = len(records)
    accuracy = sum(correct_by_label.values()) / n
    balanced_accuracy = None
    if len(total_by_label) == 2:
        balanced_accuracy = sum(correct_by_label[bit] / total_by_label[bit] for bit in (0, 1)) / 2
    return {
        "responses": n,
        "extraction_rate": counts["answer_ok"] / n,
        "accuracy": accuracy,
        "balanced_accuracy": balanced_accuracy,
        "counts": dict(counts),
    }


def audit_run(run_dir, phase):
    expected_prefixes = 24 if phase == "diagnostic" else 288
    bank = {}
    for inputs in sorted((run_dir / phase).glob("*/native-*/inputs.json")):
        rows = [
            row
            for path in sorted(inputs.parent.glob("[0-9]*.json"))
            for row in json.loads(path.read_text(encoding="utf-8"))
        ]
        if not rows:
            continue
        groups = defaultdict(list)
        for row in rows:
            kind = row["kind"]
            for query, answer in row["outputs"].items():
                record = row["truth"], query, answer
                groups[kind].append(record)
                groups[f"{kind}.{query}"].append(record)
                if kind == "graph":
                    groups[f"template.{row['template']}"].append(record)
        bank[str(inputs.parent.relative_to(run_dir))] = {
            "saved_prefixes": len(rows),
            "expected_prefixes": expected_prefixes,
            "complete": len(rows) == expected_prefixes,
            "scores": {
                name: {"original": summarize(records, revised=False),
                       "revised": summarize(records, revised=True)}
                for name, records in groups.items()
            },
        }
    return bank


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run_dir", type=Path)
    parser.add_argument("--phase", choices=("diagnostic", "exploration", "qualification"), default="exploration")
    args = parser.parse_args()
    report = audit_run(args.run_dir, args.phase)
    if not report:
        parser.error(f"No saved {args.phase} native responses in {args.run_dir}")
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
