"""Project-level metrics and summary statistics."""
import pandas as pd

def build_metrics(df: pd.DataFrame) -> dict:
    numeric=df.select_dtypes(include="number")
    summary={col:{"mean":float(numeric[col].mean()),"min":float(numeric[col].min()),"max":float(numeric[col].max())} for col in numeric.columns}
    return {"row_count":int(len(df)),"numeric_summary":summary}
