"""Basic schema and null validation for the bundled CSV."""
from pathlib import Path
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
df=pd.read_csv(ROOT/"data"/"sample.csv")
assert len(df)>0, "sample data is empty"
assert df.columns.is_unique, "duplicate column names"
print({"rows":len(df),"columns":list(df.columns),"null_counts":df.isna().sum().to_dict()})
