import pandas as pd

df = pd.read_csv("data/sg_total.csv")

# Sort by average strokes gained (best to worst)
df_sorted = df.sort_values("AVG", ascending=False).reset_index(drop=True)

# Show top 20
print("Top 20 Players - Strokes Gained Total")
print("=" * 45)
print(df_sorted[["RANK", "PLAYER", "AVG", "TOTAL SG:T2G", "TOTAL SG:P"]].head(20).to_string(index=False))