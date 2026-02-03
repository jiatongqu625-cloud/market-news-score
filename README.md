# market_news_score

A tiny “news scoring” utility (keyword-based) to support market risk monitoring.

- Input: RSS/HTML snippets you choose
- Output: a simple score (-3..+3) + matched keywords

Designed to be lightweight and transparent (no hidden magic).

## Quickstart

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m news_score.run --demo
```

## Customize
Edit `config.yaml` to change keyword dictionaries for:
- precious metals (gold/silver)
- manufacturing/growth
-新能源/政策
