from pathlib import Path
import pandas as pd
import os
folder = Path(os.path.join(os.path.dirname(__file__), "..", "trial_cleaning"))
print("Looking in:", folder.resolve())
print("Exists:", folder.exists())
print("Files:", list(folder.glob("*")))

files = sorted(folder.glob("*spotify_clean_*.csv"))
if not files:
    raise SystemExit("No matching CSVs found, check the folder and file names")

df = pd.concat((pd.read_csv(f) for f in files), ignore_index=True)

df = df.rename(columns={"conn_country": "country"})
df = df[df["country"].notna()]
df = df[df["artist"].notna()]
print(df["country"].value_counts())   # plays per country
#most played artists per country
print(df.groupby("country")["artist"].value_counts())
ng = df[df["country"] == "NG"]
gb = df[df["country"] == "GB"]
print("NG", ng.shape, "GB", gb.shape)