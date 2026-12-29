from src.diag_cli import load_fault_tree, search_symptoms

def test_load_fault_tree_contains_categories():
    data = load_fault_tree()
    assert "fleet_scope" in data
    assert len(data["categories"]) >= 2

def test_search_symptoms_matches_transmission():
    data = load_fault_tree()
    results = search_symptoms(data, "reverse")
    assert len(results) == 1
    assert results[0]["system"] == "Manual Transmission"

def test_search_symptoms_returns_empty_on_no_match():
    data = load_fault_tree()
    assert search_symptoms(data, "nonexistent_fault_xyz") == []
