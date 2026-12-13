import time,json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import httpx
from quality.gates import percentile95
client=httpx.Client(trust_env=False)
def request(_):
    start=time.perf_counter()
    try:
        response=client.get("http://127.0.0.1:8000/health",timeout=5)
        ok=response.status_code==200
    except httpx.HTTPError:ok=False
    return (time.perf_counter()-start)*1000,ok
with ThreadPoolExecutor(max_workers=4) as pool:results=list(pool.map(request,range(40)))
client.close()
Path("reports/performance.json").write_text(json.dumps({"p95_ms":percentile95([x[0] for x in results]),"error_rate":100*sum(not x[1] for x in results)/len(results)}))
