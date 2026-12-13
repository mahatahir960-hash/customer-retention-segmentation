"""Project-specific feature engineering over a pandas DataFrame."""
import numpy as np
import pandas as pd

def engineer_features(frame: pd.DataFrame) -> pd.DataFrame:
    d=frame.copy()
    if d.empty: return d
    health = .35*(d.logins_30d.clip(0,35)/35) + .25*(d.monthly_spend.clip(0,500)/500) + .20*(d.tenure_months/60) + .20*(1-d.churn_probability) - .05*(d.support_tickets/10)
    d["relationship_health"] = health.clip(0,1)
    d["segment"] = np.select([d.relationship_health>=.70,d.relationship_health>=.45],["loyal","growth"],default="at_risk")
    return d
