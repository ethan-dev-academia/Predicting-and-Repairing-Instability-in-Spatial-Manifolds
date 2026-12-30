"""Compute the frozen parser sensitivity results from the saved model replies."""
import sys
from pathlib import Path

helper = Path(__file__).with_name("summary.py")
namespace = {}
exec(helper.read_text().split("selection = root", 1)[0], namespace)

root = namespace["root"]
ns = namespace["ns"]
parser_source = root / "selected-native-parser.py"
parser = {}
exec(parser_source.read_text(), parser)
sha256 = ns["sha256"]
read_json = ns["read_json"]
report = read_json(root / "interface-report.json")
frozen = read_json(root / "frozen-selection.json")
if ns["digest"](frozen) != report["frozen_selection_sha256"]:
    raise ValueError("The final report disagrees with the frozen selection.")
parser_hash = sha256(parser_source.read_bytes()).hexdigest()
if parser_hash != (root / "selected-native-parser.sha256").read_text().split()[0]:
    raise ValueError("The selected parser hash differs from its frozen hash.")
first_qualification = min(path.stat().st_mtime_ns for path in (root / "qualification").rglob("0000.json"))
if parser_source.stat().st_mtime_ns >= first_qualification:
    raise ValueError("The selected parser was not frozen before qualification.")

result = {"parser_sha256": parser_hash, "interface_report_sha256": sha256((root / "interface-report.json").read_bytes()).hexdigest(),
          "selection": {}, "qualification": {}}
for partition in ("exploration", "qualification"):
    for model, selection in frozen["selection"].items():
        budget = selection["methods"]["native"]["budget"]
        path = root / partition / model / f"native-{budget}"
        rows = namespace["rows_for"](path)
        assert len(rows) == 288
        strict = ns["summarized"](rows, "native")
        answer = ns["summarized"](namespace["with_parser"](rows, parser["extract"]), "native")
        value = {"budget": budget, "strict": strict, "selected_parser": answer}
        if partition == "qualification":
            saved = report["qualification"][model]["native"]
            if ns["digest"](saved["summary"]) != ns["digest"](strict):
                raise ValueError("The saved strict metrics disagree with the raw qualification responses.")
            trajectory_pass = all(check["pass"] for check in saved["trajectory_checks"].values())
            value["sampled_trajectory_pass"] = trajectory_pass
            value["passes_sampled_gates"] = trajectory_pass and not answer["behavioral_failures"]
            result["qualification"][model] = value
        else:
            result["selection"][model] = value
ns["write_json"](root / "selected-native-results.json", result)
