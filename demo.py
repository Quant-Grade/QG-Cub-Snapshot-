"""Quant-Grade / Cub Snapshot | Offline teaching edition, Python 3.11+."""
import argparse
import json
from pathlib import Path


def evaluate(budget, notes):
    if budget < 0:
        raise ValueError("negative budget")
    used, selected, rows = 0, [], []
    for title, text, status in notes:
        cost = len((text + "\n").encode("utf-8"))
        if status != "current":
            rows.append((title, status, False))
        elif used + cost > budget:
            rows.append((title, f"Needs {cost} bytes", False))
        else:
            used += cost
            selected.append(title)
            rows.append((title, f"Kept {cost} bytes", True))
    rows.append(("Used", f"{used} / {budget} bytes", used <= budget))
    return f"{len(selected)} of {len(notes)} included", rows


def cases():
    return json.loads(Path(__file__).with_name("cases.json").read_text(encoding="utf-8"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, help="a JSON object with the named inputs for one case")
    args = parser.parse_args()
    runs = cases() if not args.input else [
        {"title": "Custom", "input": json.loads(args.input.read_text(encoding="utf-8"))}
    ]
    for case in runs:
        answer, rows = evaluate(**case["input"])
        print(f"\n{case['title']} | {answer}")
        for key, value, ok in rows:
            print(f"  {key:24} {value}  [{'OK' if ok else 'CHECK'}]")


if __name__ == "__main__":
    main()
