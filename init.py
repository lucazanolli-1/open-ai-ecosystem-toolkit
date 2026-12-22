
import json
from pathlib import Path


def evaluate_dataset(path: str) -> dict:
    records = [
        json.loads(line)
        for line in Path(path).read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]

    if not records:
        raise ValueError("Dataset is empty")

    exact_matches = sum(
        item["reference"].strip().lower()
        == item["response"].strip().lower()
        for item in records
    )

    return {
        "total": len(records),
        "exact_matches": exact_matches,
        "accuracy": round(exact_matches / len(records), 4),
    }


if __name__ == "__main__":
    print(json.dumps(
        evaluate_dataset("examples/dataset.jsonl"),
        indent=2
    ))
