import pandas as pd
from src.features import engineer_features

def test_feature_engineering_preserves_rows_and_adds_columns():
    frame=pd.read_csv("data/sample.csv")
    result=engineer_features(frame)
    assert len(result)==len(frame)
    assert len(result.columns)>len(frame.columns)
