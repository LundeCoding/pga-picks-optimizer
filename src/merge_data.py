import pandas as pd

# Load all CSVs - update filenames to match yours
sg_total = pd.read_csv("data/sg_total.csv")
sg_putting = pd.read_csv("data/sg_putting.csv")
sg_approach = pd.read_csv("data/sg_approach.csv")
scrambling = pd.read_csv("data/scrambling.csv")
driving = pd.read_csv("data/driving_distance.csv")
owgr = pd.read_csv("data/owgr.csv")

# Keep only what we need and rename ambiguous columns
sg_total = sg_total[["PLAYER_ID", "PLAYER", "AVG"]].rename(columns={"AVG": "SG_TOTAL"})
sg_putting = sg_putting[["PLAYER_ID", "TOTAL SG:PUTTING"]].rename(columns={"TOTAL SG:PUTTING": "SG_PUTTING"})
sg_approach = sg_approach[["PLAYER_ID", "TOTAL SG:APP"]].rename(columns={"TOTAL SG:APP": "SG_APPROACH"})
scrambling = scrambling[["PLAYER_ID", "%"]].rename(columns={"%": "SCRAMBLING_PCT"})
driving = driving[["PLAYER_ID", "AVG"]].rename(columns={"AVG": "DRIVING_DISTANCE"})
owgr = owgr[["PLAYER_ID", "RANK"]].rename(columns={"RANK": "OWGR"})

# Merge everything on PLAYER_ID
df = sg_total \
    .merge(sg_putting, on="PLAYER_ID", how="inner") \
    .merge(sg_approach, on="PLAYER_ID", how="inner") \
    .merge(scrambling, on="PLAYER_ID", how="inner") \
    .merge(driving, on="PLAYER_ID", how="inner") \
    .merge(owgr, on="PLAYER_ID", how="inner")

# Clean up scrambling percentage
df["SCRAMBLING_PCT"] = df["SCRAMBLING_PCT"].str.replace("%", "").astype(float)

print(f"Players in merged dataset: {len(df)}")
print("\nFirst 5 rows:")
print(df.head())

df.to_csv("data/merged_stats.csv", index=False)
print("\nSaved to data/merged_stats.csv")