import pandas as pd

def test_sample_dataset_is_nonempty_and_has_unique_columns():
    frame=pd.read_csv("data/sample.csv")
    assert len(frame)>=50
    assert frame.columns.is_unique
