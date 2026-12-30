"""Validate the structural portion of the portable handoff vectors offline."""
import json
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[2] / "contracts" / "openwallet-passkey-handoff"


def test_reference_and_outcome_vectors():
    schema = json.loads((ROOT / "reference-preview-v1.schema.json").read_text(encoding="utf-8"))
    vectors = json.loads((ROOT / "handoff-preview-v1.fixtures.json").read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    assert vectors["fixtureVersion"] == 1
    assert vectors["referenceVersion"] == schema["properties"]["version"]["const"]
    assert len({case["id"] for case in vectors["referenceVectors"]}) == len(vectors["referenceVectors"])
    reference = Draft202012Validator(schema)
    for case in vectors["referenceVectors"]:
        assert reference.is_valid(case["reference"]) == case["schemaAccepts"], case["id"]
    for case in vectors["outcomeVectors"]:
        operation = case["operation"]
        outcome = Draft202012Validator(schema["$defs"][operation + "Outcome"])
        if outcome.is_valid(case["providerResult"]):
            assert case["expected"] == case["providerResult"], case["id"]
        else:
            assert case["expected"] == "unavailable", case["id"]
