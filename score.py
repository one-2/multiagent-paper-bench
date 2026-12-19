#!/usr/bin/env python3
"""Score predictions against a gold file. Prints totals only, never per-paper rows."""
import argparse
import json
import random
import sys
from collections import Counter

RESAMPLES = 2000
SEED = 213


class InputError(Exception):
    pass


def load(path, required):
    """Read JSONL keyed by arxiv_id. Errors name the line, never its content."""
    rows = {}
    try:
        with open(path, encoding="utf-8-sig") as f:
            # File iteration splits on newlines only, not on U+2028 in abstracts.
            for n, line in enumerate(f, 1):
                if not line.strip():
                    continue
                try:
                    row = json.loads(line)
                except ValueError:
                    raise InputError(f"{path}: line {n}: not valid JSON") from None
                if not isinstance(row, dict) or any(k not in row for k in required):
                    raise InputError(f"{path}: line {n}: need fields {', '.join(required)}")
                if not isinstance(row["arxiv_id"], str) or not isinstance(row["include"], bool):
                    raise InputError(f"{path}: line {n}: arxiv_id must be a string, include a boolean")
                if row["arxiv_id"] in rows:
                    raise InputError(f"{path}: line {n}: duplicate arxiv_id")
                rows[row["arxiv_id"]] = row
    except (OSError, UnicodeDecodeError) as e:
        raise InputError(f"{path}: cannot read ({type(e).__name__})") from None
    return rows


def prf(pairs):
    """pairs: (gold, predicted) booleans. None means undefined."""
    tp = sum(g and p for g, p in pairs)
    fp = sum(p and not g for g, p in pairs)
    fn = sum(g and not p for g, p in pairs)
    precision = tp / (tp + fp) if tp + fp else None
    recall = tp / (tp + fn) if tp + fn else None
    f1 = 2 * tp / (2 * tp + fp + fn) if tp + fp + fn else None
    return {"precision": precision, "recall": recall, "f1": f1}


def bootstrap(strata, resamples=RESAMPLES, seed=SEED):
    """95% percentile intervals. Resamples within each stratum."""
    rng = random.Random(seed)
    values = {"precision": [], "recall": [], "f1": []}
    for _ in range(resamples):
        pairs = []
        for key in sorted(strata):
            pairs += rng.choices(strata[key], k=len(strata[key]))
        for k, v in prf(pairs).items():
            if v is not None:
                values[k].append(v)
    out = {}
    for k, v in values.items():
        v.sort()
        out[k] = (v[int(0.025 * (len(v) - 1))], v[round(0.975 * (len(v) - 1))]) if v else None
    return out


def score(gold, pred, resamples=RESAMPLES):
    if not gold:
        raise InputError("gold file is empty")
    missing = sum(a not in pred for a in gold)
    if missing:
        raise InputError(f"missing predictions for {missing} of {len(gold)} gold papers")
    sizes = Counter(g["stratum"] for g in gold.values())
    strata, pairs = {}, []
    weighted_tp = weighted_predicted = 0.0
    catalogue_hits = []
    for a in sorted(gold):
        g, p = gold[a], pred[a]
        pair = (g["include"], p["include"])
        pairs.append(pair)
        strata.setdefault(g["stratum"], []).append(pair)
        if p["include"]:
            weight = g["stratum_population"] / sizes[g["stratum"]]
            weighted_predicted += weight
            if g["include"]:
                weighted_tp += weight
                catalogue_hits.append(p["catalogue"] == g["catalogue"])
    return {
        "n": len(pairs),
        "positives": sum(g for g, _ in pairs),
        "predicted_positives": sum(p for _, p in pairs),
        "extra_predictions": sum(a not in gold for a in pred),
        "metrics": prf(pairs),
        "intervals": bootstrap(strata, resamples),
        "weighted_precision": weighted_tp / weighted_predicted if weighted_predicted else None,
        "catalogue_accuracy": sum(catalogue_hits) / len(catalogue_hits) if catalogue_hits else None,
        "true_positives": len(catalogue_hits),
    }


def fmt(x):
    return "n/a" if x is None else f"{x:.3f}"


def report(r):
    lines = [f"n={r['n']} positives={r['positives']} "
             f"predicted_positives={r['predicted_positives']} "
             f"extra_predictions_ignored={r['extra_predictions']}"]
    for k in ("precision", "recall", "f1"):
        ci = r["intervals"][k]
        interval = "n/a" if ci is None else f"[{ci[0]:.3f}, {ci[1]:.3f}]"
        lines.append(f"{k}={fmt(r['metrics'][k])} 95% interval {interval}")
    lines.append(f"corpus_weighted_precision={fmt(r['weighted_precision'])}")
    lines.append(f"catalogue_accuracy={fmt(r['catalogue_accuracy'])} "
                 f"on true_positives={r['true_positives']}")
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("gold")
    ap.add_argument("predictions")
    ap.add_argument("--totals-only", action="store_true",
                    help="default and only mode: print totals, no per-paper rows")
    args = ap.parse_args(argv)
    try:
        gold = load(args.gold, ("arxiv_id", "include", "catalogue", "stratum",
                                "stratum_population"))
        pred = load(args.predictions, ("arxiv_id", "include", "catalogue"))
        result = score(gold, pred)
    except InputError as e:
        sys.exit(f"error: {e}")
    print(report(result))


if __name__ == "__main__":
    main()
