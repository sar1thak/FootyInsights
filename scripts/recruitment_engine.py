import pandas as pd

df = pd.read_csv(
    "data/processed/scouting_dashboard.csv"
)

df["TransferValueIndex"] = (
    df["ScoutIQ_Score"] /
    (df["Age"] + 1)
)

df.sort_values(
    "TransferValueIndex",
    ascending=False,
    inplace=True
)

df.to_csv(
    "data/processed/recruitment_dashboard.csv",
    index=False
)