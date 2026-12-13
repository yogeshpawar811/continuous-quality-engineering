import pytest
from quality.gates import evaluate,percentile95,impact,flaky
@pytest.mark.parametrize("value",[-1,True,None,"1",float("inf"),float("nan")])
def test_bad_latency(value):
    with pytest.raises(ValueError):percentile95([value])
@pytest.mark.parametrize("value",[0,1,2,3,4,5,6,7,8,9])
def test_custom_policy(value):
    assert evaluate({"x":value},{"x":(0,9)})["approved"]
@pytest.mark.parametrize("path",["Dockerfile","compose.yaml",".github/workflows/quality.yml","tests/test_quality.py","unknown"])
def test_unknown_impact(path):assert impact([path])==["all"]
def test_empty_latency():assert percentile95([]) is None
def test_empty_policy():assert not evaluate({}, {})["approved"]
def test_empty_history():assert flaky([])==[]
