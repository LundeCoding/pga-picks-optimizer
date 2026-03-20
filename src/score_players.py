import pandas as pd

# Load merged data
df = pd.read_csv("data/merged_stats.csv")

# Updated Augusta weights including OWGR
weights = {
    "SG_TOTAL":           0.30,
    "SG_APPROACH":        0.15,
    "SCRAMBLING_PCT":     0.15,
    "SG_PUTTING":         0.10,
    "DRIVING_DISTANCE":   0.15,
    "OWGR":               0.15
}

# Normalize each stat to 0-1 scale
# OWGR is inverted since lower rank number = better player
for stat in weights:
    min_val = df[stat].min()
    max_val = df[stat].max()
    if stat == "OWGR":
        df[f"{stat}_NORM"] = (max_val - df[stat]) / (max_val - min_val)
    else:
        df[f"{stat}_NORM"] = (df[stat] - min_val) / (max_val - min_val)

# Calculate weighted Augusta fit score
df["AUGUSTA_SCORE"] = sum(
    df[f"{stat}_NORM"] * weight
    for stat, weight in weights.items()
)

# Sort and rank
df_ranked = df.sort_values("AUGUSTA_SCORE", ascending=False).reset_index(drop=True)
df_ranked.index += 1

# Print top 20
print("Augusta National - Course Fit Rankings (with OWGR)")
print("=" * 60)
print(df_ranked[["PLAYER", "AUGUSTA_SCORE", "OWGR", "SG_TOTAL", "SG_APPROACH", "DRIVING_DISTANCE"]].head(20).to_string())