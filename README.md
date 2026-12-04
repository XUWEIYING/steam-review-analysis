# Steam Positive Review Analysis

Which game characteristics are most strongly associated with positive user reviews on Steam? This coursework project uses Python to clean game metadata, derive positive-review percentage, explore distributions and visualise monotonic associations.

**CISC7204 Assignment 01 · Xu Weiying (MC644091) and Liu Jiayi (MC643984)**

![Spearman correlation heatmap](figures/spearman_correlation_heatmap.png)

## Research question

On the global Steam platform, how are price, genre, estimated owners, total reviews and average playtime associated with the percentage of positive user reviews?

## What the analysis shows

The submitted 50,000-row working extract contains 42,446 games with at least one review and **13,219** games with at least 50 reviews. Spearman correlations with positive-review percentage are all close to zero:

| Factor | Spearman ρ |
|---|---:|
| Total reviews | −0.030 |
| Average playtime | 0.018 |
| Estimated owners | −0.002 |
| Price | 0.001 |

The defensible conclusion is therefore **not** that a dominant factor was found. In this working extract, none of the four numeric variables has a strong monotonic association with positive-review percentage. The genre boxplot supports descriptive comparison across categories, but does not control for confounding or establish causation.

## Data

- **Primary analysis:** [Steam Games Dataset — Daily Updates](https://www.kaggle.com/datasets/hubertsidorowicz/steam-games-dataset-daily-updates). A 50,000-row, 12-column working extract is included at `data/steam_games_sample.csv` so the analysis runs without Kaggle authentication.
- **Secondary dataset:** [Top 1000 Steam Games 2024–2026](https://www.kaggle.com/datasets/waddahali/top-1000-steam-games-20242026), included as `data/steam_games_2026.csv`. It supported dataset exploration and future comparison; the three current figures use the primary extract.
- See `data/README.md` for scope, fields and source-version verification.

## Methods and tools

- Python, pandas and NumPy for numeric conversion, owner-range midpoints, review totals and positive-review percentage.
- Matplotlib and Seaborn for log/symlog scatter plots, genre distributions and a Spearman heatmap.
- A fixed random display sample of up to 5,000 points improves legibility; correlation uses the 42,270 complete-case rows.
- `analysis.py` exports machine-readable correlation and genre summaries and checks that outputs are non-empty.

## Run

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
python analysis.py
```

To inspect the original notebook workflow:

```bash
jupyter notebook notebooks/steam_review_analysis.ipynb
```

Run the notebook from the repository root so its relative data and figure paths resolve correctly.

## Repository structure

```text
├── analysis.py                    # Reproducible analysis and verification
├── data/                          # Working extract, secondary CSV and source notes
├── figures/                       # Three regenerated figures
├── notebooks/                     # Original coursework notebook, tidied paths
├── reports/                       # Submitted preliminary proposal
├── results/                       # Correlations, genre summary and run metadata
├── requirements.txt
└── README.md
```

## Limitations and next steps

- The working extract is the first 50,000 rows of a dynamically updated source, not a random or representative sample of all Steam games.
- Owner ranges are replaced by midpoints, which is an approximation.
- Low-review games are noisy; the scatter plots use a ≥50-review threshold, while the correlation table uses available complete cases.
- The analysis is associative and does not control for release year, developer reputation, marketing or game quality.
- Next steps include a reproducible random sample, sensitivity checks by review threshold, release-year stratification and multivariable modelling with uncertainty estimates.

Third-party data remain subject to the original Kaggle dataset terms. The repository documentation does not grant a new licence to the underlying data.
