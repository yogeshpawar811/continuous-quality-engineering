import json
import os
from quality.history import record
from pathlib import Path
from defusedxml import ElementTree as ET
from defusedxml.common import DefusedXmlException
from quality.gates import evaluate,junit
p=Path("reports")
metrics={}
try:metrics["pass_rate"]=junit(p/"junit.xml")
except (OSError,ValueError,ET.ParseError,DefusedXmlException):pass
try:metrics["coverage"]=float(ET.parse(p/"coverage.xml").getroot().attrib["line-rate"])*100
except (OSError,ValueError,KeyError,ET.ParseError,DefusedXmlException):pass
try:
    audit=json.loads((p/"audit.json").read_text())
    metrics["vulnerabilities"]=sum(len(d["vulns"]) for d in audit["dependencies"])
except (OSError,ValueError,KeyError,TypeError):pass
try:
    perf=json.loads((p/"performance.json").read_text())
    metrics.update({k:perf[k] for k in ("p95_ms","error_rate") if k in perf})
except (OSError,ValueError):pass
decision=evaluate(metrics);decision["metrics"]=metrics
if os.getenv("PRIOR_STEPS_OK","true")!="true":
    decision["gates"]["pipeline"]=False
    decision["approved"]=False
(p/"decision.json").write_text(json.dumps(decision,indent=2))
tests={}
try:
    for c in ET.parse(p/"junit.xml").iter("testcase"):
        tests[c.get("classname","")+"::"+c.get("name","")]="skipped" if c.find("skipped") is not None else "failed" if c.find("failure") is not None or c.find("error") is not None else "passed"
except (OSError,ET.ParseError,DefusedXmlException):pass
record(p/"history.db",os.getenv("GITHUB_RUN_ID","local")+"-"+os.getenv("GITHUB_RUN_ATTEMPT","1"),decision,tests)
print(json.dumps(decision))
raise SystemExit(0 if decision["approved"] else 1)
