import json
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
try:metrics.update(json.loads((p/"performance.json").read_text()))
except (OSError,ValueError):pass
decision=evaluate(metrics);decision["metrics"]=metrics
(p/"decision.json").write_text(json.dumps(decision,indent=2))
print(json.dumps(decision))
raise SystemExit(0 if decision["approved"] else 1)
