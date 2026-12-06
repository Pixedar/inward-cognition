"""Build the published projections from the exact input files in sources.json."""
import argparse
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def select(row, fields):
    return {key: row[key] for key in fields.split()}


def build(read, names):
    errors = read("repair/route_errors.json")["cloud"]
    repairs = [select(r, "family order assignment source text before after")
               for r in errors if r["kind"] == "authored" and r["mode"] == "position"]
    role_text = []
    for family in ("apprentice", "recipe"):
        for record, direct in zip(read(f"repair/{family}.json"), read(f"repair/direct_{family}.json"), strict=True):
            result = select(record, "order assignment event account")
            result["family"] = family
            result["states"] = {}
            for mode in ("keep", "position"):
                endpoint = record["carriers"]["authored"]["states"][mode]
                result["states"][mode] = select(endpoint, "next_account scores next_scores")
                result["states"][mode]["direct_scores"] = direct["carriers"]["authored"][mode]
            role_text.append(result)
    observer = read("door/cloud_identifiability.json")["selected"]
    reenactments = read("door/rare_reenactments.json")

    developmental = []
    susceptibility = []
    library = []
    for group in ("e82", "e90", "fork"):
        for name in sorted(n for n in names if n.startswith(group + "/")):
            for life in read(name)["lives"]:
                who = select(life, "arm pair sister")
                for event in life["events"]:
                    measure = event["meaning"]
                    if group == "e82" and event["ev"] >= 3:
                        developmental.append({**who, **select(event, "ev name"), **select(measure, "susp chose_susp type")})
                    if group == "e90" and event.get("map89", {}).get("delta"):
                        susceptibility.append({**who, **select(event, "ev name"), **select(measure, "susp"),
                                               "third_read_deltas": event["map89"]["delta"]})
                    if group in ("e90", "fork") and (life["arm"],life["pair"],life["sister"],event["ev"]) == ("Felt90",3,1,9):
                        library.append({"branch": "original" if group == "e90" else "recalled_office",
                                        **select(event,"ev name rsrc reads explanation"), **select(measure, "susp text")})
    ledger = [select(r, "reader night place cue truth estimate preferred move forced ledger action forecast cost")
              for r in read("ledger/primary_contrasts.json")["episodes"]]
    cuts = []
    for r in read("return/analysis.json")["lived_returns"]:
        row = select(r, "tag source_name middle_name later_name words_identical delta replay_drift")
        row["choices"] = {mode: [select(op, "letter native_token") for op in ops if op["phase"] == "choice"]
                          for mode, ops in r["variants"].items()}
        cuts.append(row)
    address = read("addresses/analysis.json")
    marks = []
    for r in address["cases"]:
        arm = r["arms"]["lived"]
        marks.append({**select(r,"tag"), "correct":arm["binding"]["correct"], "both":arm["binding"]["both"],
                      **select(arm["presence"],"seen rejected")})
    formats = [select(r, "tag arm q cloze free") for r in read("addresses/answer_analysis.json")["cases"]
               if r["arm"] in ("listed","lived")]
    transfers = read("prefix/analysis.json")["cases"]
    prefix = []
    for r in transfers:
        entry = select(r, "tag divergence")
        if r["divergence"]:
            entry["donor_switch"] = [r["exact"][str(i)]["donor"]["switched"] for i in (0,1)]
        prefix.append(entry)
    rehearsal = read("prefix/exchange_3_1_rewrite_rehearsal.json")["discovery"]
    last = read("relationship/analysis.json")
    return {"role-errors": repairs,"role-text":role_text, "diagnosis":observer,"door-and-wave":reenactments,
            "sister-judgments":developmental, "evidence-sensitivity":susceptibility,"library":library,
            "ledger":ledger,"source-cuts":cuts, "seal-directions":address["decoded"],"seal-answers":marks,
            "answer-form":formats, "sister-transfers":prefix,"prefix":[{"tag":Path(n).stem.removeprefix("prefix_"), **read(n)}
            for n in sorted(names) if n.startswith("prefix/prefix_")],"rehearsal":select(rehearsal,"words sequences"),
            "prospective-notes":[select(r,"reader world stage words B") for r in last["rows"]],
            "source-allocation":last["feedback"]}


def emit(tables, directory):
    directory.mkdir(exist_ok=True, parents=True)
    for name, table in tables.items():
        # One record per line keeps the files directly reviewable in a Git diff.
        items = table if isinstance(table, list) else [table]
        text = "".join(json.dumps(item, ensure_ascii=False, allow_nan=False, sort_keys=True) + "\n" for item in items)
        (directory / (name + ".jsonl")).write_bytes(text.encode("utf8"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path, help="directory with the original inputs at the logical paths in sources.json")
    parser.add_argument("output", type=Path, help="new directory for the regenerated JSON Lines tables")
    args = parser.parse_args()
    if args.output.exists() and any(args.output.iterdir()):
        parser.error("Choose an empty output directory.")
    manifest = json.loads((HERE / "sources.json").read_bytes())
    def read(name):
        data = (args.inputs / name).read_bytes()
        if hashlib.sha256(data).hexdigest() != manifest[name]["sha256"]:
            raise ValueError(f"{name} differs from its recorded source")
        return json.loads(data)
    emit(build(read, manifest), args.output)


if __name__ == "__main__":
    main()

