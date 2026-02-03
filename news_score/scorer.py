from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Tuple


@dataclass
class ScoreResult:
    score: int
    hits: List[Tuple[str, int]]


def score_text(text: str, weights: Dict[str, int]) -> ScoreResult:
    t = (text or "").lower()
    hits = []
    total = 0
    for k, w in weights.items():
        if k.lower() in t:
            hits.append((k, int(w)))
            total += int(w)
    # clamp to [-3, 3]
    total = max(-3, min(3, total))
    return ScoreResult(score=total, hits=hits)
