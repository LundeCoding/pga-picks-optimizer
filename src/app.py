import pandas as pd
import streamlit as st

# Page config
st.set_page_config(
    page_title="PGA Picks Optimizer",
    page_icon="🏌️",
    layout="wide"
)

# Load data
df = pd.read_csv("data/merged_stats.csv")

# Augusta weights
weights = {
    "SG_TOTAL":           0.30,
    "SG_APPROACH":        0.15,
    "SCRAMBLING_PCT":     0.15,
    "SG_PUTTING":         0.10,
    "DRIVING_DISTANCE":   0.15,
    "OWGR":               0.15
}

# Normalize and score
for stat in weights:
    min_val = df[stat].min()
    max_val = df[stat].max()
    if stat == "OWGR":
        df[f"{stat}_NORM"] = (max_val - df[stat]) / (max_val - min_val)
    else:
        df[f"{stat}_NORM"] = (df[stat] - min_val) / (max_val - min_val)

df["AUGUSTA_SCORE"] = sum(
    df[f"{stat}_NORM"] * weight
    for stat, weight in weights.items()
)

df_ranked = df.sort_values("AUGUSTA_SCORE", ascending=False).reset_index(drop=True)
df_ranked.index += 1

# Header
st.title("🏌️ PGA Tour Picks Optimizer")
st.subheader("Augusta National — The Masters 2026")
st.divider()

# Course profile
st.header("📋 Course Profile")
col1, col2, col3, col4, col5, col6 = st.columns(6)
col1.metric("SG: Total", "30%")
col2.metric("SG: Approach", "15%")
col3.metric("Scrambling", "15%")
col4.metric("Driving Distance", "15%")
col5.metric("SG: Putting", "10%")
col6.metric("OWGR", "15%")

st.divider()

# Top 10 picks
st.header("🏆 Top 10 Course Fit Rankings")
top10 = df_ranked[["PLAYER", "AUGUSTA_SCORE", "OWGR", "SG_TOTAL", "SG_APPROACH", "DRIVING_DISTANCE", "SCRAMBLING_PCT", "SG_PUTTING"]].head(10).copy()
top10.index = range(1, 11)
top10.columns = ["Player", "Augusta Score", "OWGR", "SG: Total", "SG: Approach", "Driving Dist.", "Scrambling %", "SG: Putting"]
st.dataframe(top10, use_container_width=True)

st.divider()

# Full rankings
st.header("📊 Full Field Rankings")
full = df_ranked[["PLAYER", "AUGUSTA_SCORE", "OWGR", "SG_TOTAL", "SG_APPROACH", "DRIVING_DISTANCE"]].copy()
full.index = range(1, len(full) + 1)
full.columns = ["Player", "Augusta Score", "OWGR", "SG: Total", "SG: Approach", "Driving Dist."]
st.dataframe(full, use_container_width=True)