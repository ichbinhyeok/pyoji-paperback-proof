"""Review requested versus observed PDF positions offline. Python 3.10+."""
import argparse
import json
from pathlib import Path


def positions(text, limit):
    if text == "none":
        return set()
    pages = {int(v) for v in text.split(",")}
    if min(pages) < 1 or max(pages) > limit:
        raise ValueError("Page outside the physical PDF range")
    return pages


def review(before, after, requested, observed):
    if min(before, after) < 1:
        raise ValueError("Both page counts must be positive")
    if before != after:
        return {"hold": True, "counts": [before, after], "reason": "Check page alignment first"}
    expected = positions(requested, before)
    actual = positions(observed, after)
    return {"hold": expected != actual, "changed": sorted(actual),
            "unexpected": sorted(actual - expected), "missing": sorted(expected - actual)}


def compare(first, second, expected):
    import pymupdf
    with pymupdf.open(first) as a, pymupdf.open(second) as b:
        if any(not doc.is_pdf or doc.needs_pass for doc in (a, b)):
            raise ValueError("Use trusted, unlocked PDF files")
        if len(a) != len(b):
            return review(len(a), len(b), expected, "none")
        changed = []
        for n, (x, y) in enumerate(zip(a, b), start=1):
            if any(max(page.rect.width, page.rect.height) > 2000 for page in (x, y)):
                raise ValueError("Use ordinary paperback page sizes")
            if (x.rect != y.rect or x.rotation != y.rotation or
                    x.get_pixmap().samples != y.get_pixmap().samples):
                changed.append(str(n))
        return review(len(a), len(b), expected, ",".join(changed) or "none")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("expected", help="One-based page numbers, comma separated, or none")
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--pdf", type=Path, nargs=2, metavar=("ORIGINAL", "RETURNED"))
    source.add_argument("--counts", nargs=3, metavar=("BEFORE", "AFTER", "OBSERVED"))
    args = parser.parse_args()
    try:
        if args.pdf:
            result = compare(*args.pdf, args.expected)
        else:
            a, b, observed = args.counts
            result = review(int(a), int(b), args.expected, observed)
    except Exception as exc:
        parser.error(str(exc))
    print(json.dumps(result))
    raise SystemExit(int(result["hold"]))
