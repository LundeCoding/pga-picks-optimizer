import pandas as pd
import streamlit as st
import json
from pathlib import Path

# Load course profiles
with open("data/course_profiles.json", "r") as f:
    course_profiles = json.load(f)

# Load player data
df_base = pd.read_csv("data/merged_stats.csv")

# Page config
st.set_page_config(
    page_title="Who Will Win the Next Major?",
    page_icon="🏆",
    layout="wide"
)

# Tournament selector in sidebar
st.sidebar.title("🏆 Major Selector")
selected_tournament = st.sidebar.radio(
    "Choose a tournament:",
    list(course_profiles.keys())
)

profile = course_profiles[selected_tournament]
weights = profile["weights"]
colors = profile["colors"]

# Score players for selected tournament
df = df_base.copy()

for stat in weights:
    min_val = df[stat].min()
    max_val = df[stat].max()
    if stat == "OWGR":
        df[f"{stat}_NORM"] = (max_val - df[stat]) / (max_val - min_val)
    else:
        df[f"{stat}_NORM"] = (df[stat] - min_val) / (max_val - min_val)

df["SCORE"] = sum(
    df[f"{stat}_NORM"] * weight
    for stat, weight in weights.items()
)

df_ranked = df.sort_values("SCORE", ascending=False).reset_index(drop=True)
df_ranked.index += 1

# Dynamic styling
st.markdown(f"""
    <style>
        .main {{ background-color: {colors['background']}; }}
        .tournament-header {{
            background-color: {colors['primary']};
            color: white;
            padding: 32px 40px;
            border-radius: 12px;
            margin-bottom: 24px;
        }}
        .tournament-header h1 {{
            font-size: 2.4rem;
            font-weight: 800;
            margin: 0;
            color: {colors['secondary']};
        }}
        .tournament-header p {{
            font-size: 1rem;
            margin: 6px 0 0 0;
            opacity: 0.85;
        }}
        .pick-card {{
            background-color: {colors['primary']};
            color: white;
            padding: 20px 24px;
            border-radius: 10px;
            margin-bottom: 12px;
            border-left: 5px solid {colors['secondary']};
        }}
        .pick-card h3 {{
            margin: 0 0 4px 0;
            color: {colors['secondary']};
            font-size: 1.1rem;
        }}
        .pick-card p {{
            margin: 2px 0;
            font-size: 0.85rem;
            opacity: 0.85;
        }}
    </style>
""", unsafe_allow_html=True)

# Header
st.markdown(f"""
    <div class="tournament-header">
        <h1>🏆 {selected_tournament}</h1>
        <p>{profile['course']} · {profile['location']}</p>
        <p>{profile['date']}</p>
    </div>
""", unsafe_allow_html=True)

# Course profile weights
st.subheader("📋 Course Profile")
cols = st.columns(6)
stat_labels = {
    "SG_TOTAL": "SG: Total",
    "SG_APPROACH": "SG: Approach",
    "SCRAMBLING_PCT": "Scrambling",
    "DRIVING_DISTANCE": "Driving Dist.",
    "SG_PUTTING": "SG: Putting",
    "OWGR": "OWGR"
}
for col, (stat, weight) in zip(cols, weights.items()):
    col.metric(stat_labels[stat], f"{int(weight * 100)}%")

st.divider()

# Top 5 pick cards
st.subheader("🎯 Top 5 Picks")
top5 = df_ranked.head(5)
for i, (_, player) in enumerate(top5.iterrows(), 1):
    st.markdown(f"""
        <div class="pick-card">
            <h3>#{i} {player['PLAYER']}</h3>
            <p>Course Fit Score: {player['SCORE']:.3f} · World Ranking: #{int(player['OWGR'])}</p>
            <p>SG Total: {player['SG_TOTAL']} · SG Approach: {player['SG_APPROACH']} · Driving: {player['DRIVING_DISTANCE']} yds · Scrambling: {player['SCRAMBLING_PCT']}%</p>
        </div>
    """, unsafe_allow_html=True)

st.divider()

# Full rankings table
st.subheader("📊 Full Field Rankings")
full = df_ranked[["PLAYER", "SCORE", "OWGR", "SG_TOTAL", "SG_APPROACH", "DRIVING_DISTANCE", "SCRAMBLING_PCT", "SG_PUTTING"]].copy()
full.index = range(1, len(full) + 1)
full.columns = ["Player", "Course Fit Score", "OWGR", "SG: Total", "SG: Approach", "Driving Dist.", "Scrambling %", "SG: Putting"]
st.dataframe(full, use_container_width=True)