"""
FitAnalytics — analysis.py
Standalone Python script for analysing exported CSV files.

Run:
    python analysis.py

Expected files in ./data/:
    weight.csv, workouts.csv, nutrition.csv
"""
import sys
from pathlib import Path

try:
    import pandas as pd
except ImportError:
    print("ERROR: pandas required. Install with: pip install pandas")
    sys.exit(1)

DATA_DIR = Path(__file__).parent / "data"


def load_csv(name):
    path = DATA_DIR / name
    if not path.exists():
        print(f"  {name} not found - skipping.")
        return None
    try:
        df = pd.read_csv(path)
        print(f"  Loaded {name} ({len(df)} rows)")
        return df
    except Exception as e:
        print(f"  Could not read {name}: {e}")
        return None


def clean(df):
    before = len(df)
    df = df.drop_duplicates().dropna()
    removed = before - len(df)
    if removed:
        print(f"  Removed {removed} duplicate/empty row(s)")
    return df


def analyse_weight(df):
    print("\n=== WEIGHT ANALYSIS ===")
    if "weight" not in df.columns:
        print("  'weight' column missing.")
        return
    w = df["weight"].astype(float)
    print(f"  Records       : {len(w)}")
    print(f"  Mean          : {w.mean():.2f} kg")
    print(f"  Median        : {w.median():.2f} kg")
    print(f"  Mode          : {w.mode().iloc[0]:.2f} kg")
    print(f"  Min / Max     : {w.min():.2f} / {w.max():.2f} kg")
    print(f"  Range         : {w.max() - w.min():.2f} kg")
    print(f"  Std deviation : {w.std(ddof=1):.2f} kg")
    print(f"  Variance      : {w.var(ddof=1):.2f}")
    if len(w) >= 2:
        pct = ((w.iloc[-1] - w.iloc[0]) / w.iloc[0]) * 100
        print(f"  Change        : {w.iloc[-1] - w.iloc[0]:+.2f} kg ({pct:+.2f}%)")


def analyse_workouts(df):
    print("\n=== WORKOUT ANALYSIS ===")
    print(f"  Sessions: {len(df)}")
    needed = {"sets", "reps", "weight"}
    if needed.issubset(df.columns):
        vol = (df["sets"].astype(float) *
               df["reps"].astype(float) *
               df["weight"].astype(float))
        print(f"  Total volume   : {vol.sum():,.0f} kg")
        print(f"  Mean volume    : {vol.mean():,.1f} kg")
    if "duration" in df.columns:
        d = df["duration"].astype(float)
        print(f"  Mean duration  : {d.mean():.1f} min")


def analyse_nutrition(df):
    print("\n=== NUTRITION ANALYSIS ===")
    print(f"  Entries: {len(df)}")
    for col, unit in [("calories", "kcal"), ("protein", "g"),
                      ("carbs", "g"), ("fats", "g")]:
        if col in df.columns:
            v = df[col].astype(float)
            print(f"  {col:<10}: mean {v.mean():.1f} {unit}, max {v.max():.1f} {unit}")


def main():
    print("\nFitAnalytics - Data Analysis Report")
    print(f"Reading CSVs from: {DATA_DIR}")

    if not DATA_DIR.exists():
        print(f"\nERROR: '{DATA_DIR}' not found. Create the data/ folder.")
        return

    for name, fn in [
        ("weight.csv", analyse_weight),
        ("workouts.csv", analyse_workouts),
        ("nutrition.csv", analyse_nutrition),
    ]:
        df = load_csv(name)
        if df is not None:
            fn(clean(df))

    print("\nAnalysis complete.\n")


if __name__ == "__main__":
    main()