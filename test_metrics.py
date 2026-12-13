import pandas as pd
from src.features import engineer_features
from src.metrics import build_metrics

def test_metrics_returns_dictionary():
    frame=engineer_features(pd.read_csv("data/sample.csv"))
    result=build_metrics(frame)
    assert isinstance(result,dict)
    assert result
