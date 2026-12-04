# Data notes

## `steam_games_sample.csv`

A working extract of the submitted copy of [Steam Games Dataset — Daily Updates](https://www.kaggle.com/datasets/hubertsidorowicz/steam-games-dataset-daily-updates).

- **Rows:** 50,000 sequential source rows (not a random sample).
- **Columns:** 12 fields used by the notebook: `app_id`, `name`, `release_date`, `price`, `price_status`, `estimated_owners`, `genres`, `positive`, `negative`, `recommendations`, `peak_ccu`, `average_playtime_forever`.
- **Why an extract:** the original CSV is approximately 901 MiB and exceeds GitHub's file-size limits. Long descriptions, support contacts and unrelated fields are excluded.
- **Source integrity:** `source_sha256.txt` records the SHA-256 of the full source CSV used to create the extract. The full source file itself is not committed.
- **Reproduce the submitted results:** run `python analysis.py` from the repository root; no download is needed.

## `steam_games_2026.csv`

The supplied copy of [Top 1000 Steam Games 2024–2026](https://www.kaggle.com/datasets/waddahali/top-1000-steam-games-20242026). It contains app identifiers, release dates, genres/tags, prices, review scores, review counts, ownership estimates and player counts. It is retained for the proposal's secondary-dataset comparison, but is not used in the three current primary-analysis figures.

Both datasets are third-party data. Their original Kaggle pages are authoritative for usage terms and attribution; this repository does not relicense them.
