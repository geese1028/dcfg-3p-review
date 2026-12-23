"""Join locked engineering ranks to independent semantic judgments. Python 3.9+."""

import argparse
import json
from pathlib import Path


def unique_keys(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("duplicate JSON key")
    return obj


def read(path):
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_keys)


def check_ids(values, name):
    if (not isinstance(values, list)
            or any(not isinstance(v, str) or not v.strip() for v in values)
            or len(set(values)) != len(values)):
        raise ValueError(f"{name} must be an array of distinct nonblank IDs")


def check_keys(obj, expected, name):
    if not isinstance(obj, dict) or set(obj) != set(expected):
        raise ValueError(f"{name} must contain exactly {sorted(expected)}")


def score(targets, order, judgments):
    """Return the shortest sufficient prefix per case and target, or None for a miss."""
    if not isinstance(targets, dict) or not targets:
        raise ValueError("at least one case is required")
    check_ids(list(targets), "cases")
    check_keys(order, targets, "order")
    check_keys(judgments, targets, "judgments")
    results = {}
    for case, questions in targets.items():
        check_ids(questions, f"{case} targets")
        if not questions:
            raise ValueError(f"{case} requires at least one target")
        check_keys(judgments[case], questions, f"{case} judgments")
        check_ids(order[case], f"{case} order")
        rank = {item: i for i, item in enumerate(order[case], 1)}
        results[case] = {}
        for question in questions:
            groups = judgments[case][question]
            label = f"{case}/{question}"
            if not isinstance(groups, list):
                raise ValueError(f"{label} must contain an array of evidence groups")
            ends = []
            for group in groups:
                check_ids(group, label)
                if not group or not set(group).issubset(rank):
                    raise ValueError(f"{label} has empty or unknown evidence")
                ends.append(max(rank[item] for item in group))
            results[case][question] = min(ends, default=None)
    return results


def coverage(positions):
    hits = [rank for rank in positions if rank is not None]
    return sum(r <= 3 for r in hits), sum(r <= 5 for r in hits), len(hits)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("order", type=Path)
    parser.add_argument("judgments", type=Path)
    parser.add_argument("--targets", type=Path, default=Path(__file__).with_name("targets.json"))
    args = parser.parse_args()
    try:
        results = score(read(args.targets), read(args.order), read(args.judgments))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))

    print("Case\tTop 3\tTop 5\tFull\tFirst sufficient rank")
    all_ranks = []
    for case, answers in results.items():
        ranks = list(answers.values())
        all_ranks.extend(ranks)
        counts = [f"{n}/{len(ranks)}" for n in coverage(ranks)]
        detail = ", ".join(f"{q}={r or 'miss'}" for q, r in answers.items())
        print(case, *counts, detail, sep="\t")
    print("Total", *(f"{n}/{len(all_ranks)}" for n in coverage(all_ranks)), sep="\t")


if __name__ == "__main__":
    main()
