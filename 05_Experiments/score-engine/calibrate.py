"""
RUDRA — the upgrade path from declared priors to fitted weights.

This is the file that makes "we will calibrate later" a concrete claim
rather than a promise. The scorecard in config.W is a logistic
regression whose coefficients were set by hand. Fitting it is therefore
not a rewrite, it is replacing a dict.

    python3 calibrate.py labelled_events.csv

The CSV needs one row per event: every ScoreRequest field, plus a
`label` column (1 = confirmed scam, 0 = confirmed legitimate).

IMPORTANT, and say this out loud when a judge asks:
  - Fitting on synthetic data you generated yourself learns your own
    generator, not the world. Numbers from that are not evidence.
  - Only confirmed outcomes count as labels. An unreviewed user report
    is a signal, not ground truth.
  - Split by TIME, not at random, or near-duplicate events from one
    fraud episode leak across the split and every metric flatters you.
"""

from __future__ import annotations

import sys

import config as cfg
from scorecard import derive

FEATURE_ORDER = list(cfg.W.keys())


def to_vector(req: dict) -> list[float]:
    """Same derivation the live scorer uses. One code path, no skew."""
    signals, _ = derive(req)
    return [1.0 if signals.get(k) else 0.0 for k in FEATURE_ORDER]


def fit(rows: list[dict], labels: list[int]) -> dict:
    """Fit log-odds weights over the existing feature set."""
    try:
        import numpy as np
        from sklearn.linear_model import LogisticRegression
    except ImportError:
        print("needs scikit-learn:  pip install scikit-learn")
        raise

    X = np.array([to_vector(r) for r in rows])
    y = np.array(labels)

    # L2 keeps a rarely-seen signal from acquiring an enormous weight
    # off three examples. class_weight handles the real imbalance.
    model = LogisticRegression(
        penalty="l2", C=1.0, class_weight="balanced",
        max_iter=2000, solver="lbfgs",
    )
    model.fit(X, y)

    fitted = {k: round(float(c), 3) for k, c in zip(FEATURE_ORDER, model.coef_[0])}
    intercept = round(float(model.intercept_[0]), 3)

    print(f"INTERCEPT = {intercept}      # was {cfg.INTERCEPT}")
    print("W = {")
    for k, v in fitted.items():
        delta = v - cfg.W[k]
        flag = "  # <-- sign flipped" if v * cfg.W[k] < 0 else ""
        print(f'    "{k}": {v},'.ljust(42) + f"# prior {cfg.W[k]:+.2f}, delta {delta:+.2f}{flag}")
    print("}")

    flipped = [k for k in FEATURE_ORDER if fitted[k] * cfg.W[k] < 0]
    if flipped:
        print(f"\nWARNING: {len(flipped)} weights flipped sign against the prior:")
        for k in flipped:
            print(f"  {k}: prior {cfg.W[k]:+.2f} -> fitted {fitted[k]:+.2f}")
        print("Investigate before shipping. A flipped sign usually means")
        print("leakage, a labelling error, or too few positive examples -")
        print("not a surprising discovery about fraud.")

    return {"intercept": intercept, "weights": fitted}


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        print("\nNo data supplied. Current weights are DECLARED PRIORS.")
        print(f"Feature count: {len(FEATURE_ORDER)}")
        sys.exit(0)

    import csv

    rows, labels = [], []
    with open(sys.argv[1]) as fh:
        for row in csv.DictReader(fh):
            labels.append(int(row.pop("label")))
            rows.append({k: (None if v == "" else v) for k, v in row.items()})

    print(f"loaded {len(rows)} rows, {sum(labels)} positive "
          f"({100 * sum(labels) / len(labels):.2f}%)\n")
    fit(rows, labels)
