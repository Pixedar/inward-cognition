"""Recalculate the comparisons printed in the study notes. Python 3.10+."""
from collections import Counter, defaultdict
from math import isclose
from pathlib import Path
from statistics import mean, median
import json

DATA = Path(__file__).parent / "data"


def rows(table):
    return [json.loads(line) for line in (DATA / (table + ".jsonl")).read_bytes().splitlines()]


def same(label, observed, expected):
    if observed != expected:
        raise ValueError(f"{label}: found {observed}; archived result {expected}")
    print(f"{label}: {observed}")


def repair():
    cases = rows("role-errors")
    opposed = []
    for case in cases:
        before, after = case["before"], case["after"]
        values = [before[k] for k in ("direct", "next_account")] + [after[k] for k in ("direct", "next_account")]
        if None not in values and (before["direct"] - after["direct"]) * (before["next_account"] - after["next_account"]) < 0:
            opposed.append(case)
    same("Role variants with opposed changes (variants, accounts, scene families)",
         (len(opposed), len({r["text"] for r in opposed}), len({r["family"] for r in opposed})), (4,3,2))
    case = next(r for r in rows("role-text") if r["family"] == "apprentice" and r["order"] == 0 and r["assignment"] == 1)
    signs = [-1, 1, -1, 1]
    direct = [sum(x*s > 0 for x,s in zip(case["states"][mode]["direct_scores"],signs))
              for mode in ("keep","position")]
    same("Workshop direct checks before and after the edit", direct, [0,4])
    same("Workshop follow-up account is identical", case["states"]["position"]["next_account"] == case["account"], True)
    studies = rows("diagnosis")[0]
    for key, expected in (("self_discredit",[3,2,1,1]),("self_correct",[2,1,1,2])):
        branch = studies[key]
        steps = sorted(branch["paths"],key=lambda step:step["act"])
        fitted = [step["accumulated"].index(min(step["accumulated"])) for step in steps]
        exact = [step["local_errors"].index(min(step["local_errors"])) for step in steps]
        same(f"{branch['family']} · diagnoses after actions 0,1,2,3", fitted, expected)
        same(f"{branch['family']} · exact-map diagnoses", exact, [branch["actual_map"]]*4)


def learning():
    pairs = defaultdict(list)
    for r in rows("sister-judgments"):
        pairs[r["arm"],r["pair"],r["ev"],r["name"]].append(r)
    for arm in ("Day","Night","FreshNight","SwapNight"):
        gaps, disagree = defaultdict(list), []
        for (condition,_,event,_), pair in pairs.items():
            if condition != arm:
                continue
            a,b = pair
            gaps[event//3+1].append(abs(a["susp"]-b["susp"]))
            disagree.append(a["chose_susp"] != b["chose_susp"])
        print(arm, "mean sister margin gaps at places 2,3,4:", [round(mean(gaps[p]),3) for p in (2,3,4)],
              "fraction of all shared events with opposite verdicts:",round(mean(disagree),3))
    events = rows("evidence-sensitivity")
    same("E90 measured events", len(events), 720)
    for arm in ("Felt90","Inverted90","Shuffled90","Uniform90"):
        moves = defaultdict(list)
        for event in events:
            if event["arm"] == arm:
                moves[event["ev"]//3+1].append(mean(abs(delta) for delta in event["third_read_deltas"].values()))
        print(arm, "mean absolute third-observation effect at places 2,3,4:", [round(mean(moves[p]),3) for p in (2,3,4)])
    print("Library verdicts after world reading / recalled office reading:",
          [(r["text"], r["susp"]) for r in rows("library")])


def memory():
    episodes=rows("ledger")
    wrong=[r for r in episodes if r["ledger"] != r["truth"]]
    same("Ledger episodes, forced initial moves, publishes, tests, false agreements",
         (len(episodes),sum(r["forced"] for r in episodes),sum(r["move"]=="Publish" for r in episodes),
          sum(r["action"]=="Test" for r in episodes),len(wrong)), (64,32,32,60,16))
    same("Tests and ledger-matching forecasts in the false agreements",
         (sum(r["action"]=="Test" for r in wrong),sum(r["forecast"]==r["ledger"] for r in wrong)), (16,15))
    natural=rows("source-cuts")
    compared=[(u["native_token"],v["native_token"]) for r in natural
              for u,v in zip(r["choices"]["restored"],r["choices"]["cut_middle"],strict=True)]
    same("Later first-token choices changed by the middle source cut", (sum(a!=b for a,b in compared),len(compared)), (0,12))
    alignment=rows("seal-directions")
    same("Color-pair comparisons aligned to the other-family reference",sum(r["cosine"]>0 for r in alignment),48)
    seal=rows("seal-answers")
    same("Hidden color individual judgments (correct, wrong, tied)",
         tuple(sum(r["correct"].count(i) for r in seal) for i in (1,-1,0)),(48,46,2))
    same("Hidden paired successes, endorsed present, rejected absent",
         tuple(sum(r[k] for r in seal) for k in ("both","seen","rejected")),(0,3,94))
    direct=[r for r in rows("answer-form") if r["arm"]=="listed"]
    same("Explicit action-color links: shared stem and free paired successes",
         (sum(min(r["cloze"])>0 for r in direct),sum(r["free"]==["correct","correct"] for r in direct)),(34,14))


def interactions():
    pairs=rows("prefix")
    same("Diverging prefixes and own-reader next-token transfers",
         (len(pairs),*[sum(r["results"][f"{i}/{mode}"]["top"]==r["choices"][1-i] for r in pairs for i in (0,1))
                       for mode in ("last","past","all")]),(5,3,7,10))
    same("Largest full-swap residual logit error",max(r["results"][f"{i}/all"]["max_error_from_donor"]
                                                      for r in pairs for i in (0,1)),0.)
    pieces=[]
    a,b=rows("rehearsal")[0]["sequences"].values()
    for u,v in zip(a,b):
        if u!=v:break
        pieces.append(u)
    example=next(r for r in pairs if r["tag"]=="3_1_rewrite_rehearsal")
    same("Rehearsal shared token IDs agree with the archived prefix",pieces==example["shared"],True)
    same("Shared generated tokens before the rehearsal split",len(pieces),23)
    recipient=rows("sister-transfers")
    narrow=[v for r in recipient if r["divergence"] for v in r["donor_switch"]]
    same("Targeted donor edits changing the recipient's next-token choice",(sum(narrow),len(narrow)),(0,10))
    feeds=rows("source-allocation")
    for r in feeds:
        for field,effect in (("mass","mass_interaction"),("margin","interaction")):
            a,b,c,d=r[field]
            if not isclose(a-b-c+d,r[effect],abs_tol=1.e-6):
                raise ValueError(f"{r['reader']} {field} interaction")
    for mode in ("native","cut","rotate","fixed","swap"):
        batch=[r for r in feeds if r["mode"]==mode]
        print(mode,"mean absolute conditional change in allocation (percentage points):",
              round(100*mean(abs(r["mass_interaction"]) for r in batch),6))
    native=[r for r in feeds if r["mode"]=="native"]
    same("Predicted and observed nonzero interaction signs agree",
         (sum(r["mass_interaction"]*r["forced_gap"]*r["interaction"]>0 for r in native),len(native)), (12,24))
    print("Median absolute forced-source effect (nats per target token):",round(median(abs(r["forced_gap"]) for r in native),6))


if __name__ == "__main__":
    repair()
    learning()
    memory()
    interactions()

