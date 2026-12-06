import json
from pathlib import Path
import numpy as np
from learn import Law,load,WORLDS


def forks(data):
    n=len(data)
    rows=[]
    for t in range(n):
        old=[(t-2)%n,(t-1)%n]
        law=Law([e for i,e in enumerate(data) if i not in old+[t]])
        for order in (0,1):
            a,b=[data[i][order] for i in old]
            dest=data[t][order]
            target=dest["acts"][0]["answers"]
            for lesion in range(4):
                for act in range(4):
                    first_obs=a["acts"][act^lesion]["receipt"]
                    initial=law.errors(a,act,first_obs,"live")
                    first=int(np.argmin(initial))
                    paths=[]
                    for trial in range(4):
                        second_obs=b["acts"][trial^lesion]["receipt"]
                        losses=initial+law.errors(b,trial,second_obs,"live")
                        m=int(np.argmin(losses))
                        outcome=dest["acts"][m^lesion]["answers"]
                        paths.append(dict(trial=trial,receipt=second_obs,estimate=m,outcome=outcome,
                                          semantic_error=float(np.mean(np.abs(np.array(outcome)-target))),
                                          both_flipped=bool(np.all(np.array(outcome)*target<0)),loss=losses.tolist()))
                    follow,repeat=paths[first],paths[act]
                    kind="self_discredit" if first==lesion and follow["estimate"]!=lesion and repeat["estimate"]==lesion else (
                         "self_correct" if first!=lesion and follow["estimate"]==lesion and repeat["estimate"]!=lesion else "other")
                    rows.append(dict(name=WORLDS[t]["name"],t=t,order=order,lesion=lesion,act=act,first=first,
                                     first_receipt=first_obs,initial_loss=initial.tolist(),target=target,paths=paths,kind=kind,
                                     eligible=first!=act))
    return rows


def ranked(rows,kind):
    def priority(r):
        p,q=r["paths"][r["first"]],r["paths"][r["act"]]
        return (int(p["both_flipped"] or q["both_flipped"]),abs(p["semantic_error"]-q["semantic_error"]),-r["t"],-r["order"],-r["act"],-r["lesion"])
    subset=[r for r in rows if r["kind"]==kind]
    return max(subset,key=priority) if subset else None


if __name__=="__main__":
    import sys
    folder=Path(sys.argv[1])
    rows=forks(load(folder))
    result=dict(rows=rows,selected={k:ranked(rows,k) for k in ("self_discredit","self_correct")})
    p=folder/"diagnosis.json"
    tmp=p.with_suffix(".partial");tmp.write_text(json.dumps(result,allow_nan=False));tmp.replace(p)
    for k in result["selected"]:
        selected=result["selected"][k]
        print(k,sum(r["kind"]==k for r in rows), None if selected is None else [selected[u] for u in ("name","order","lesion","act","first")])
