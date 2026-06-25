import pandas as pd

df = pd.read_csv(
    "data/raw/players_data-2024_2025.csv"
)

cols = [
    'Player',
    'Squad',
    'Comp',
    'Pos',
    'Age',
    '90s',
    'Gls',
    'Ast',
    'xG',
    'xA',
    'KP',
    'PrgP',
    'PrgC',
    'SCA',
    'GCA'
]

df = df[cols]

df.fillna(0, inplace=True)

df = df[df["90s"] > 5]

for col in [
    'Gls',
    'Ast',
    'xG',
    'xA',
    'KP',
    'PrgP',
    'PrgC',
    'SCA',
    'GCA'
]:
    df[f"{col}_Per90"] = (
        df[col] /
        df["90s"]
    )

df.to_csv(
    "data/processed/advanced_player_stats.csv",
    index=False
)