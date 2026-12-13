from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pathlib import Path
import json
app=FastAPI()
@app.get("/health")
def health():return {"status":"ok"}
@app.get("/metrics")
def metrics():
    path=Path("reports/decision.json")
    return json.loads(path.read_text()) if path.exists() else {"approved":False,"gates":{}}
@app.get("/",response_class=HTMLResponse)
def dashboard():
    return """<h1>Quality dashboard</h1><button id="refresh">Refresh</button><pre id="result"></pre><script>async function refresh(){document.getElementById('result').textContent=JSON.stringify(await (await fetch('/metrics')).json(),null,2)}document.getElementById('refresh').onclick=refresh;refresh()</script>"""
