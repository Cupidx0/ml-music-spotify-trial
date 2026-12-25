import pandas as pd
import json
from pathlib import Path
import os

file_path = os.path.join(os.path.dirname(__file__), "..", "Spotify Extended Streaming History")
row = []
for file in sorted(Path(file_path).glob('*Audio_2026*.json')):
    with open(file, 'r', encoding='utf-8') as f:
        data = json.load(f)
        for item in data:
            row.append(item)
df = pd.DataFrame(row)
df = df[df["spotify_track_uri"].notnull()]

df = df.rename(columns={
    "master_metadata_track_name": "track",
    "master_metadata_album_artist_name": "artist",
    "master_metadata_album_album_name": "album",
})

df["ts"] = pd.to_datetime(df["ts"], utc=True)
df["hour"] = df["ts"].dt.hour
df["weekday"] = df["ts"].dt.dayofweek
df["seconds"] = df["ms_played"] / 1000

df = df[["ts", "hour", "weekday", "track", "artist", "album",
         "spotify_track_uri", "seconds", "conn_country", "platform",
         "reason_start", "reason_end", "shuffle", "skipped", "offline"]]

df = df.drop_duplicates().sort_values("ts")
df.to_csv("spotify_clean_2026.csv", index=False)
print(df.shape)
