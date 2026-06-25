import pandas as pd

df = pd.read_csv(
    "data/raw/results.csv"
)

df["total_goals"] = (
    df["home_score"] +
    df["away_score"]
)

df["result"] = df.apply(
    lambda row:
    "Home Win"
    if row["home_score"] >
       row["away_score"]
    else
    "Away Win"
    if row["away_score"] >
       row["home_score"]
    else
    "Draw",
    axis=1
)

df.to_csv(
    "data/processed/matches_dashboard.csv",
    index=False
)

print("Match data processed.")