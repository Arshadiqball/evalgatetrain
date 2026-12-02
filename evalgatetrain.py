"""evalgatetrain — drop a checkpoint that loses your canaries."""
from __future__ import annotations


def consider(previous_score: float, new_score: float, checkpoint_name: str) -> dict:
    if not checkpoint_name.strip():
        raise ValueError("checkpoint_name required")
    if not 0 <= previous_score <= 1 or not 0 <= new_score <= 1:
        raise ValueError("scores must be between 0 and 1")
    keep = new_score >= previous_score
    return {"keep": keep, "name": checkpoint_name.strip(), "previous": previous_score, "new": new_score}
