from quality.history import record,history
from quality.gates import evaluate
import pytest
@pytest.mark.parametrize("first,second,expected",[("passed","failed",["case"]),("failed","passed",["case"]),("passed","passed",[]),("failed","failed",[]),("skipped","passed",[])])
def test_history(tmp_path,first,second,expected):
    p=tmp_path/"history.db"
    record(p,"1",{"approved":True},{"case":first})
    record(p,"2",{"approved":False},{"case":second})
    result=history(p)
    assert len(result["runs"])==2
    assert result["mixed_outcomes"]==expected
def test_upsert(tmp_path):
    p=tmp_path/"history.db"
    record(p,"1",{"approved":True},{})
    record(p,"1",{"approved":False},{})
    assert history(p)["runs"]==[{"id":"1","approved":False}]
def test_missing_history(tmp_path):assert history(tmp_path/"history.db")=={"runs":[],"mixed_outcomes":[]}
@pytest.mark.parametrize("metric",["pass_rate","coverage","vulnerabilities","p95_ms","error_rate"])
def test_missing_blocks(metric):
    data={"pass_rate":100,"coverage":90,"vulnerabilities":0,"p95_ms":1,"error_rate":0}
    del data[metric]
    assert not evaluate(data)["approved"]
