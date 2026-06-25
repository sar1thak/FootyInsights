import pandas as pd
from sklearn.preprocessing import MinMaxScaler

df = pd.read_csv(
    "data/processed/advanced_player_stats.csv"
)

features = [
    'xG_Per90',
    'xA_Per90',
    'KP_Per90',
    'PrgP_Per90',
    'PrgC_Per90',
    'SCA_Per90',
    'GCA_Per90'
]

scaler = MinMaxScaler()

df[features] = scaler.fit_transform(
    df[features]
)

df["ScoutIQ_Score"] = (
    0.15*df["xG_Per90"] +
    0.15*df["xA_Per90"] +
    0.15*df["KP_Per90"] +
    0.15*df["PrgP_Per90"] +
    0.10*df["PrgC_Per90"] +
    0.15*df["SCA_Per90"] +
    0.15*df["GCA_Per90"]
) * 100

df.sort_values(
    "ScoutIQ_Score",
    ascending=False,
    inplace=True
)

df.to_csv(
    "data/processed/scouting_dashboard.csv",
    index=False
)