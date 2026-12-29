"""Structural checks for the draft copy key authorization. Signatures are verified in the code leg."""
import json
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[2]
EXAMPLES = ["copy-key-authorization", "copy-key-authorization-replacement"]


def validator():
    schema = json.loads((ROOT / "contracts" / "copy-key-authorization-v0.schema.json").read_text())
    Draft202012Validator.check_schema(schema)
    return Draft202012Validator(schema)


def example(name="copy-key-authorization"):
    return json.loads((Path(__file__).parent / "examples" / f"{name}.json").read_text())


def rejects(value):
    assert list(validator().iter_errors(value)), "unexpectedly accepted"


@pytest.mark.parametrize("name", EXAMPLES)
def test_exact_fields(name):
    value = example(name)
    validator().validate(value)
    for field in value:
        rejects({k: v for k, v in value.items() if k != field})
    for extra in ("grant", "agent_number", "private_key"):
        rejects({**value, extra: "x"})
    rejects({**value, "profile": "openwallet.challenge-proof.v0"})
    rejects({**value, "alg": "none"})


@pytest.mark.parametrize("field", ["key_ref", "copy_key", "signature"])
def test_no_trailing_newline(field):
    rejects({**example(), field: example()[field] + "\n"})


@pytest.mark.parametrize("change", [
    {"sign_out_number": 0}, {"sign_out_number": "1"}, {"custody_model": "shared_credential"},
    {"replaces_main_key": ""}, {"copy_key": "A" * 42 + "B"},
])
def test_refused_values(change):
    rejects({**example(), **change})


def test_only_a_replacement_names_an_earlier_main_key():
    assert example()["replaces_main_key"] is None
    replacement = example("copy-key-authorization-replacement")
    assert replacement["replaces_main_key"] == example()["key_ref"] != replacement["key_ref"]
