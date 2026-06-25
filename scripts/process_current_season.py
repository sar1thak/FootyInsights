import pandas as pd

df = pd.read_csv(
    "data/raw/players_data-2025_2026.csv"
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
    'Sh',
    'SoT',
    'Int',
    'TklW',
    'CrdY',
    'CrdR'
]

df = df[cols]

df.fillna(0, inplace=True)

df = df[df["90s"] > 3]

df["GoalsPer90"] = (
    df["Gls"] / df["90s"]
)

df["AssistsPer90"] = (
    df["Ast"] / df["90s"]
)

df["ShotsPer90"] = (
    df["Sh"] / df["90s"]
)

df["SoTPer90"] = (
    df["SoT"] / df["90s"]
)

df["TacklesPer90"] = (
    df["TklW"] / df["90s"]
)

df["InterceptionsPer90"] = (
    df["Int"] / df["90s"]
)

df.replace(
    [float("inf"), -float("inf")],
    0,
    inplace=True
)

df.to_csv(
    "data/processed/current_season.csv",
    index=False
)