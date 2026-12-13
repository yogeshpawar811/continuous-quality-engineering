import pytest
from quality.gates import evaluate, POLICY, flaky, impact, percentile95, junit
from fastapi.testclient import TestClient
from app.main import app

GOOD={"pass_rate":100,"coverage":90,"vulnerabilities":0,"p95_ms":200,"error_rate":0}
@pytest.mark.parametrize("key",list(POLICY))
@pytest.mark.parametrize("bad",[None,True,False,"0",float("nan"),float("inf"),-1,10001])
def test_invalid(key,bad):
    assert not evaluate(dict(GOOD,**{key:bad}))["approved"]
@pytest.mark.parametrize("key",list(POLICY))
def test_missing(key):
    assert not evaluate({k:v for k,v in GOOD.items() if k!=key})["approved"]
@pytest.mark.parametrize("key,value",[("pass_rate",99),("coverage",84.99),("vulnerabilities",1),("p95_ms",501),("error_rate",1.01)])
def test_threshold(key,value):
    assert not evaluate(dict(GOOD,**{key:value}))["approved"]
@pytest.mark.parametrize("coverage",range(85,101))
def test_valid_coverage(coverage):
    assert evaluate(dict(GOOD,coverage=coverage))["approved"]
@pytest.mark.parametrize("latency",[0,1,10,100,200,300,400,499,500])
def test_valid_latency(latency):
    assert evaluate(dict(GOOD,p95_ms=latency))["approved"]
@pytest.mark.parametrize("n",range(1,31))
def test_percentile(n):
    import math
    assert percentile95(list(range(n)))==math.ceil(n*.95)-1
@pytest.mark.parametrize("paths,expected",[([],["all"]),(["docs/a"],[]),(["quality/gates.py"],["unit"]),(["app/main.py"],["api","performance","ui"]),(["requirements.txt"],["all"]),(["app/a","quality/b"],["api","performance","ui","unit"])])
def test_impact(paths,expected):assert impact(paths)==expected
@pytest.mark.parametrize("first,second,expected",[("passed","failed",["a"]),("failed","passed",["a"]),("passed","passed",[]),("failed","failed",[]),("skipped","passed",[]),("failed","skipped",[])])
def test_flaky(first,second,expected):assert flaky([{"a":first},{"a":second}])==expected
@pytest.mark.parametrize("body,expected",[("<testcase/>",100),("<testcase><failure/></testcase>",0),("<testcase><error/></testcase>",0),("<testcase><skipped/></testcase>",None),("",None),("<testcase/><testcase><failure/></testcase>",50)])
def test_junit(tmp_path,body,expected):
    p=tmp_path/"j.xml";p.write_text("<testsuite>"+body+"</testsuite>");assert junit(p)==expected
def test_health():assert TestClient(app).get("/health").json()=={"status":"ok"}
def test_dashboard():assert "refresh" in TestClient(app).get("/").text
def test_metrics():assert "approved" in TestClient(app).get("/metrics").json()
