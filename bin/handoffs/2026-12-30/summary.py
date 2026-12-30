import json
from pathlib import Path
from sys import argv

root = Path("runs/interface-pilot")
ns = {}
notebook = json.loads(Path("PRISM_Measurement_Interface.ipynb").read_text())
for cell in notebook["cells"][:-1]:
    if cell["cell_type"] == "code":
        exec(compile("".join(cell["source"]), cell["id"], "exec"), ns)
path = root / "parser-sensitivity.py"
audit = {"__file__": str(path.resolve())}
exec(path.read_text().split("for path in sorted(root.glob", 1)[0], audit)


def rows_for(path):
    files = sorted(path.glob("[0-9]*.json"))
    return [row for file in files for row in json.loads(file.read_text())]


def with_parser(rows, extract):
    revised = []
    for raw in rows:
        outputs = {}
        for key, answer in raw["outputs"].items():
            status, final = extract(answer["response"], "FINAL")
            value_status, values = extract(answer["response"], "VALUES")
            outputs[key] = {**answer, "answer_status": status, "answer": final[0] if final is not None else None,
                            "values_status": value_status, "values": values}
        revised.append({**raw, "outputs": outputs})
    return revised


def brief(title, score):
    graph = score["graph"]
    print(title, "accuracy", f"{graph['accuracy']:.1%}", "cap", f"{graph['cap_rate']:.1%}",
          "parse", graph["answer_parse_failures"], "low mass", graph.get("low_mass_rate"))
    print(" readouts:", {q: round(score["by_query"][q]["accuracy"], 3) for q in ns["stage0"]["OUTPUTS"]})
    print(" consumers:", {q: round(score["by_query"][q]["balanced_accuracy"], 3) for q in ns["consumers"]})
    print(" controls:", {q: round(score["explicit"][q]["balanced_accuracy"], 3) for q in ns["consumers"]})
    if "decomposition" in score:
        print(" computation and composition:", score["decomposition"]["graph"], score["decomposition"]["consumers"])
        print(" extraction failure by template:", {q: round(g["extraction_failure_rate"], 3)
                                                    for q, g in score["by_template"].items()})
        print(" extraction varies within case across templates:", score["parse_success_varies_by_template"])
    print(" failed gates:", " ".join(score["behavioral_failures"]))


selection = root / "frozen-selection.json"
selected = {}
exec((root / "selected-native-parser.py").read_text(), selected)
if selection.exists():
    print("selection", {m: (r["preferred_method"], {k:v["budget"] for k,v in r["methods"].items()})
                        for m,r in json.loads(selection.read_text())["selection"].items()})
for path in sorted((root / argv[1]).glob("*/*/inputs.json")):
    parsed = rows_for(path.parent)
    if len(parsed) != 288:
        continue
    title = str(path.parent.relative_to(root))
    if "/native-" in title:
        brief(title + " strict", ns["summarized"](parsed, "native"))
        brief(title + " sensitivity", ns["summarized"](with_parser(parsed, audit["extract"]), "native"))
        brief(title + " selected parser", ns["summarized"](with_parser(parsed, selected["extract"]), "native"))
    else:
        brief(title, ns["summarized"](parsed, "constrained"))
    for f in sorted(path.parent.glob("mechanics-depth*.json")):
        saved = json.loads(f.read_text())
        failures = [k for k, v in saved.get("checks", {}).items() if not v["pass"]]
        print(f.stem, saved["pass"], failures, saved.get("assertion",""))
