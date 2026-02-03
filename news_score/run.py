import argparse
from pathlib import Path

import yaml

from news_score.scorer import score_text


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--demo", action="store_true")
    p.add_argument("--text", default="")
    p.add_argument("--topic", choices=["gold", "ev"], default="gold")
    args = p.parse_args()

    cfg = yaml.safe_load(Path("config.yaml").read_text(encoding="utf-8"))
    weights = cfg.get("weights", {}).get(args.topic, {})
    zh_weights = cfg.get("zh_weights", {}).get(args.topic, {})

    if args.demo:
        text = "Fed turns hawkish; strong dollar; conflict rises"
    else:
        text = args.text

    r1 = score_text(text, weights)
    r2 = score_text(text, zh_weights)
    score = max(-3, min(3, r1.score + r2.score))
    hits = r1.hits + r2.hits

    print(f"topic={args.topic} score={score}")
    if hits:
        print("hits:", ", ".join([f"{k}({w})" for k, w in hits]))


if __name__ == "__main__":
    main()
