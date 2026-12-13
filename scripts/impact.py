import os
import json
from pathlib import Path
from quality.gates import impact
# Git diff is collected by the workflow, not executed from report data.
p=Path("reports/changed.txt")
paths=p.read_text().splitlines() if p.exists() else []
Path("reports/impact.json").write_text(json.dumps({"paths":paths,"recommended":impact(paths),"base":os.getenv("BASE_SHA","")}))
