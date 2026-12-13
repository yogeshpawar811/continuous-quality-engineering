import json
from pathlib import Path
from xml.etree import ElementTree as ET
from quality.gates import evaluate,junit
p=Path("reports")
metrics={}
try:metrics["pass_rate"]=junit(p/"junit.xml")
except (OSError,ValueError,ET.ParseError):pass
try:metrics["coverage"]=float(ET.parse(p/"coverage.xml").getroot().attrib["line-rate"])*100
except (OSError,ValueError,KeyError,ET.ParseError):pass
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
