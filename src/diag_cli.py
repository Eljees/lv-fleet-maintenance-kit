import json
from pathlib import Path

DATA_PATH = Path(__file__).parent.parent / "checklists" / "toyota_lv_fault_tree.json"

def load_fault_tree(path: Path = DATA_PATH) -> dict:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def search_symptoms(data: dict, keyword: str) -> list[dict]:
    kw = keyword.lower().strip()
    return [
        item for item in data.get("categories", [])
        if kw in item["system"].lower() or kw in item["symptom"].lower()
    ]

def main() -> None:
    data = load_fault_tree()
    print("=== LV Fleet Diagnostics Toolkit ===")
    print("Supported:", ", ".join(data["fleet_scope"]))
    query = input("\nEnter system or symptom keyword (e.g., transmission, battery): ")
    matches = search_symptoms(data, query)

    if not matches:
        print("No matching fault entries found.")
        return

    for match in matches:
        print(f"\n[{match['system']}] {match['symptom']}")
        for idx, step in enumerate(match["checks"], start=1):
            print(f"  {idx}. {step}")

if __name__ == "__main__":
    main()
