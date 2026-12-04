"""Reproduce the Steam coursework tables and figures from the included extract."""
from pathlib import Path
import json
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "steam_games_sample.csv"
FIGURES = ROOT / "figures"
RESULTS = ROOT / "results"
FIGURES.mkdir(exist_ok=True)
RESULTS.mkdir(exist_ok=True)


def parse_price(value):
    if pd.isna(value):
        return np.nan
    if isinstance(value, (int, float)):
        return float(value)
    text = str(value).strip().lower()
    if text in {"free", "free to play"}:
        return 0.0
    try:
        return float(text.replace("$", "").replace(",", "").strip())
    except ValueError:
        return np.nan


def parse_owners(value):
    if pd.isna(value):
        return np.nan
    if isinstance(value, (int, float)):
        return float(value)
    text = str(value).replace(",", "").strip()
    if "-" in text:
        try:
            low, high = text.split("-", 1)
            return (float(low.strip()) + float(high.strip())) / 2
        except ValueError:
            return np.nan
    try:
        return float(text)
    except ValueError:
        return np.nan


def main():
    df = pd.read_csv(DATA)
    source_rows = len(df)
    assert source_rows == 50000, "Expected the documented 50,000-row working extract"

    for col in ["positive", "negative"]:
        df[col] = pd.to_numeric(df[col].astype(str).str.replace(",", ""), errors="coerce")
    df["total_reviews"] = df["positive"] + df["negative"]
    df = df[df["total_reviews"] > 0].copy()
    df["positive_review_pct"] = df["positive"] / df["total_reviews"] * 100
    df["price_num"] = df["price"].apply(parse_price)
    df["owners_mid"] = df["estimated_owners"].apply(parse_owners)
    df["avg_playtime"] = pd.to_numeric(df["average_playtime_forever"], errors="coerce")
    df["primary_genre"] = df["genres"].astype(str).apply(lambda x: x.split(",")[0].strip().strip('[]\"'))

    plot_df = df[(df["total_reviews"] >= 50) & df["positive_review_pct"].notna()].copy()
    plot_sample = plot_df.sample(min(5000, len(plot_df)), random_state=42)
    num_cols = ["price_num", "owners_mid", "total_reviews", "avg_playtime", "positive_review_pct"]
    corr = df[num_cols].dropna().corr(method="spearman")
    corr.to_csv(RESULTS / "spearman_correlations.csv")

    top_genres = df["primary_genre"].value_counts().head(10).index
    genre_df = df[df["primary_genre"].isin(top_genres) & (df["total_reviews"] >= 50)].copy()
    genre_summary = (genre_df.groupby("primary_genre")
        .agg(game_count=("app_id", "count"), median_positive_review_pct=("positive_review_pct", "median"))
        .sort_values("game_count", ascending=False))
    genre_summary.to_csv(RESULTS / "genre_summary.csv")

    sns.set_theme(style="whitegrid")
    fig, axes = plt.subplots(2, 2, figsize=(12, 10))
    panels = [
        ("price_num", "Price vs Positive Review %", "Price (symlog scale)", "symlog"),
        ("total_reviews", "Total Reviews vs Positive Review %", "Total Reviews (log scale)", "log"),
        ("owners_mid", "Estimated Owners vs Positive Review %", "Estimated Owners (symlog scale)", "symlog"),
        ("avg_playtime", "Average Playtime vs Positive Review %", "Average Playtime (symlog scale)", "symlog"),
    ]
    for ax, (column, title, xlabel, scale) in zip(axes.ravel(), panels):
        sns.scatterplot(data=plot_sample, x=column, y="positive_review_pct", alpha=0.3, ax=ax)
        ax.set_xscale(scale, linthresh=1) if scale == "symlog" else ax.set_xscale(scale)
        ax.set(title=title, xlabel=xlabel, ylabel="Positive Review %")
    fig.suptitle("Preliminary Associations with Positive Steam Reviews", fontsize=14)
    fig.tight_layout()
    fig.savefig(FIGURES / "steam_factors_vs_positive_reviews.png", dpi=300, bbox_inches="tight")
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(10, 6))
    sns.boxplot(data=genre_df, x="primary_genre", y="positive_review_pct", color="#4c78a8", ax=ax)
    ax.tick_params(axis="x", rotation=45)
    ax.set(title="Positive Review Percentage by Top 10 Genres", xlabel="Primary genre", ylabel="Positive Review %")
    fig.tight_layout()
    fig.savefig(FIGURES / "genre_vs_positive_reviews.png", dpi=300, bbox_inches="tight")
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(8, 6))
    sns.heatmap(corr, annot=True, cmap="coolwarm", fmt=".2f", ax=ax)
    ax.set_title("Spearman Correlation Heatmap")
    fig.tight_layout()
    fig.savefig(FIGURES / "spearman_correlation_heatmap.png", dpi=300, bbox_inches="tight")
    plt.close(fig)

    target_corr = corr["positive_review_pct"].drop("positive_review_pct").sort_values(key=np.abs, ascending=False)
    summary = {
        "source_working_rows": source_rows,
        "rows_with_at_least_one_review": len(df),
        "rows_with_at_least_50_reviews": len(plot_df),
        "display_sample_rows": len(plot_sample),
        "spearman_complete_case_rows": len(df[num_cols].dropna()),
        "target_correlations": {k: round(float(v), 6) for k, v in target_corr.items()},
        "scope_note": "Sequential 50,000-row working extract, not a representative sample of all Steam games. Associations are not causal.",
    }
    (RESULTS / "analysis_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    for path in [*FIGURES.glob("*.png"), *RESULTS.glob("*")]:
        assert path.stat().st_size > 0, f"Empty output: {path}"
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
