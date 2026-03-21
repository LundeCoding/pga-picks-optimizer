# Who Will Win the Next Major?

A data-driven dashboard that ranks PGA Tour players by how well their
skills match each of the four golf majors — built with Python and Streamlit.

![Dashboard Preview](docs/preview.png)

---

## What it does

Each major is played on a different course, and each course rewards
different skills. A player who dominates Augusta National might struggle
at Shinnecock Hills. This app scores every player in the field based on
how well their current stats match what each course historically rewards.

**The four majors covered:**
- The Masters — Augusta National GC
- PGA Championship — Aronimink GC
- US Open — Shinnecock Hills GC
- The Open Championship — Royal Birkdale GC

Each tournament has its own course profile, weighting system, and visual identity.

---

## How it works

1. **Player stats** are sourced manually from the PGA Tour website and
   merged into a single dataset covering strokes gained, driving distance,
   scrambling, and world ranking
2. **Course profiles** define what each major rewards — for example,
   The Open weights putting at 30% while the PGA Championship weights
   approach play at 25%
3. **Each stat is normalized** to a 0-1 scale so they're comparable
   across players
4. **A weighted score** is calculated per player per tournament and the
   field is ranked accordingly

---

## Tech stack

- Python
- pandas
- Streamlit
- Git / GitHub

---

## How to run it locally

**1. Clone the repository**
```bash
git clone https://github.com/LundeCoding/who-will-win-the-next-major.git
cd who-will-win-the-next-major
```

**2. Install dependencies**
```bash
pip3 install pandas streamlit
```

**3. Run the app**
```bash
streamlit run src/app.py
```

**4. Open your browser at** `http://localhost:8501`

---

## Project structure
```
who-will-win-the-next-major/
│
├── data/
│   ├── merged_stats.csv        # Combined player stats
│   └── course_profiles.json    # Tournament weights and styling
│
├── src/
│   ├── app.py                  # Main Streamlit dashboard
│   ├── merge_data.py           # Data merging script
│   └── score_players.py        # Scoring formula
│
└── docs/
    └── project_brief.html      # Original project plan
```

---

## Documentation

- [Project Brief](docs/project_brief.html) — original planning document

---

## About

Built as a first data science portfolio project by a first year data
science student with a passion for golf. Designed to demonstrate
data collection, feature engineering, weighted scoring models,
and data visualization using real PGA Tour data.

---

## Future improvements

- Automate weekly data updates
- Add multi-season historical data to reduce small sample size bias
- Add player course history as an additional scoring factor
- Deploy publicly so no local setup is required
