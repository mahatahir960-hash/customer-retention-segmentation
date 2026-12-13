"""Run the synthetic portfolio analysis and export scored records and metrics."""
from pathlib import Path
import json, sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
import pandas as pd
from src.features import engineer_features
from src.metrics import build_metrics

def main():
    data=pd.read_csv(ROOT/"data"/"sample.csv")
    enriched=engineer_features(data)
    enriched.to_csv(ROOT/"data"/"processed.csv",index=False)
    report=build_metrics(enriched)
    (ROOT/"reports").mkdir(exist_ok=True)
    (ROOT/"reports"/"summary.json").write_text(json.dumps(report,indent=2,default=str))
    print(f"Processed {len(enriched)} rows; outputs written to data/processed.csv and reports/summary.json")
if __name__=="__main__": main()
