# (c) 2026 Vlad-Andrei Pomirleanu
import requests, json
from pathlib import Path

out = Path(".cache/pool")
out.mkdir(exist_ok=True)


def term(k, v, o="equals"):
    return dict(type="terminal", service="text", parameters=dict(attribute=k, operator=o, value=v))


q = dict(
    query=dict(
        type="group",
        logical_operator="and",
        nodes=[
            term("rcsb_entry_info.deposited_polymer_entity_instance_count", 1),
            term("entity_poly.rcsb_entity_polymer_type", "RNA", "exact_match"),
            term("rcsb_entry_info.resolution_combined", 3.5, "less_or_equal"),
            term("entity_poly.rcsb_sample_sequence_length", 40, "greater_or_equal"),
            term("entity_poly.rcsb_sample_sequence_length", 300, "less_or_equal"),
        ],
    ),
    return_type="entry",
    request_options=dict(return_all_hits=True, results_content_type=["experimental"]),
)


def query():
    endpoint = "https://search.rcsb.org/rcsbsearch/v2/query"
    r = requests.get(endpoint, params={"json": json.dumps(q)}, timeout=60)
    r.raise_for_status()
    data = r.json()
    assert data["total_count"] == len(data["result_set"])
    Path("results/archive_query.json").write_text(
        json.dumps(dict(endpoint=endpoint, query=q, result=data), indent=2)
    )
    print("entries", data["total_count"])


if __name__ == "__main__":
    query()
