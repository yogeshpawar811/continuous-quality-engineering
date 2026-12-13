import math
from defusedxml import ElementTree as ET

POLICY={"pass_rate":(100,100),"coverage":(85,100),"vulnerabilities":(0,0),"p95_ms":(0,500),"error_rate":(0,1)}
def evaluate(metrics,policy=None):
    policy=POLICY if policy is None else policy
    results={}
    for key,(low,high) in policy.items():
        value=metrics.get(key)
        results[key]=type(value) in (int,float) and math.isfinite(value) and low<=value<=high
    return {"approved":bool(results) and all(results.values()),"gates":results}
def junit(path):
    cases=list(ET.parse(path).iter("testcase"))
    executed=[c for c in cases if c.find("skipped") is None]
    passed=sum(c.find("failure") is None and c.find("error") is None for c in executed)
    return 100*passed/len(executed) if executed else None
def flaky(history):
    states={}
    for run in history:
        for name,status in run.items():
            if status in ("passed","failed"):states.setdefault(name,set()).add(status)
    return sorted(name for name,s in states.items() if len(s)>1)
def impact(paths):
    if not paths:return ["all"]
    selected=set()
    for path in paths:
        if path.startswith("docs/"):continue
        if path.startswith("quality/"):selected.add("unit")
        elif path.startswith("app/"):selected.update(("api","ui","performance"))
        else:return ["all"]
    return sorted(selected)
def percentile95(values):
    if not values:return None
    if any(type(v) not in (int,float) or not math.isfinite(v) or v<0 for v in values):raise ValueError("invalid latency")
    return sorted(values)[math.ceil(len(values)*.95)-1]
