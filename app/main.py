from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pathlib import Path
import json
from quality.history import history
app=FastAPI()
@app.get("/health")
def health():return {"status":"ok"}
@app.get("/metrics")
def metrics():
    path=Path("reports/decision.json")
    return json.loads(path.read_text()) if path.exists() else {"approved":False,"gates":{}}
@app.get("/history")
def historical():
    path=Path("reports/history.db")
    return history(path) if path.exists() else {"runs":[],"mixed_outcomes":[]}
@app.get("/",response_class=HTMLResponse)
def dashboard():
    return """<h1>Quality dashboard</h1><button id="refresh">Refresh</button><pre id="result"></pre><h2>Run history</h2><ol id="runs"></ol><h2>Mixed outcomes</h2><pre id="mixed"></pre><script>async function refresh(){document.getElementById('result').textContent=JSON.stringify(await (await fetch('/metrics')).json(),null,2);const h=await (await fetch('/history')).json();const list=document.getElementById('runs');list.replaceChildren();for(const r of h.runs){const li=document.createElement('li');li.textContent=r.id+' — '+(r.approved?'Approved':'Blocked');list.append(li)}document.getElementById('mixed').textContent=h.mixed_outcomes.join('\u002c ')}document.getElementById('refresh').onclick=refresh;refresh()</script>"""
