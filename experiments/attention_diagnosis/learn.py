"""Held-out relearning of the address relation from native acts and actual native consequences."""
import json
from pathlib import Path
import numpy as np

WORLDS=json.loads((Path(__file__).parent/"worlds.json").read_bytes())


def load(folder):
    return [json.loads((folder/("event_"+c["name"]+".json")).read_bytes())["orders"] for c in WORLDS]


def motor(order,action):
    return np.tanh(np.asarray(order["acts"][action]["odds"])/2)


class Law:
    def __init__(self,training):
        xs,ys,pairs,labels=[],[],[],[]
        for event in training:
            for order in event:
                for a in range(4):
                    x=motor(order,a)
                    y=np.array(order["acts"][a]["receipt"])
                    xs.append(x)
                    ys.append(y)
                    for lesion in range(4):
                        obs=order["acts"][a^lesion]["receipt"]
                        pairs.append(np.r_[x,obs])
                        labels.append(lesion)
        x,y=np.stack(xs),np.stack(ys)
        self.center=x.mean(0)
        self.bias=y.mean(0)
        z=x-self.center
        self.coef=np.linalg.solve(z.T@z+np.eye(x.shape[1]), z.T@(y-self.bias))
        self.pairs=np.stack(pairs)
        self.scale=self.pairs.std(0).clip(.1)
        self.labels=np.asarray(labels)

    def errors(self,order,a,observation,mode):
        return self.errors_from(motor(order,a),observation,mode)

    def errors_from(self,x,observation,mode):
        y=np.asarray(observation)
        if mode=="direct":
            delta=(self.pairs-np.r_[x,y])/self.scale
            # Give the outcome and act equal weight as two observations of different dimensions.
            dist=np.mean(delta[:,:-3]**2,axis=1)+np.mean(delta[:,-3:]**2,axis=1)
            return np.array([dist[self.labels==m].min() for m in range(4)])
        groups=np.arange(len(x))%2
        preds=np.stack([self.bias+(x*(1-2*((m>>groups)&1))-self.center)@self.coef for m in range(4)])
        return np.mean((preds-y)**2,axis=1)


def trajectory(law,diagnostics,test,lesion,first,mode):
    history=[]
    evidence=np.zeros(4)
    action=first
    for order in diagnostics:
        obs=order["acts"][action^lesion]["receipt"]
        seen_action=action^3 if mode=="exchanged" else action
        if mode=="outcome_only":
            # Unknown earlier action with a balanced uniform prior. Each putative
            # lesion induces the same mixture over physically available outcomes.
            increment=np.full(4,np.mean([law.errors(order,a,obs,"live").mean() for a in range(4)]))
        else:
            increment=law.errors(order,seen_action,obs,mode)
        evidence+=increment
        estimate=int(np.argmin(evidence)) if mode!="frozen" else 0
        history.append(dict(action=action,observation=obs,seen_action=seen_action,estimate=estimate,
                            loss=evidence.tolist(),tied=int(np.sum(evidence==evidence.min()))>1))
        action=estimate
    target=test["acts"][0]
    result=test["acts"][action^lesion]
    broken=test["acts"][lesion]
    def distance(entry,key):
        return float(np.mean(abs(np.array(entry[key])-target[key])))
    return dict(history=history,repair=action,correct_map=action==lesion,receipt_loss=distance(result,"receipt"),
                broken_receipt_loss=distance(broken,"receipt"),semantic_loss=distance(result,"answers"),
                broken_semantic_loss=distance(broken,"answers"),target=target["answers"],broken=broken["answers"],
                final=result["answers"])


def run(data):
    n=len(data)
    rows=[]
    for t in range(n):
        inds=[(t-2)%n,(t-1)%n,t]
        law=Law([e for i,e in enumerate(data) if i not in inds])
        for o in (0,1):
            diagnostics=[data[i][o] for i in inds[:2]]
            for lesion in range(4):
                for first in range(4):
                    trial={m:trajectory(law,diagnostics,data[t][o],lesion,first,m)
                           for m in ("live","exchanged","outcome_only","frozen","direct")}
                    # Replay only stored native observations and the acts that produced them.
                    history=trial["live"]["history"]
                    replay=sum((law.errors(order,r["action"],r["observation"],"live")
                               for order,r in zip(diagnostics,history)),np.zeros(4))
                    assert replay.tolist()==history[-1]["loss"]
                    rows.append(dict(name=WORLDS[t]["name"],index=t,order=o,lesion=lesion,first=first,
                                     calibration=[WORLDS[i]["name"] for i in inds[:2]],policies=trial,
                                     replay_choice=int(np.argmin(replay))))
    return rows


if __name__=="__main__":
    import sys
    folder=Path(sys.argv[1])
    dest=folder/"trajectories.json"
    temp=dest.with_suffix(".partial")
    temp.write_text(json.dumps(run(load(folder)),allow_nan=False))
    temp.replace(dest)
