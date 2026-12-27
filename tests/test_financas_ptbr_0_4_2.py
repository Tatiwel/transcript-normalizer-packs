"""0.4.2: EBIT is its own indicator, and `web ebit` is still EBITDA."""

from pathlib import Path

import pytest

from transcript_normalizer import find_annotations, load_pack, parse_caption, resolve_overlaps
from transcript_normalizer.core.pack import Learned

PACK = load_pack(Path(__file__).resolve().parents[1] / "financas-ptbr" / "pack.yaml", learned=Learned())


def found(line):
    return [(a.original, a.replacement, a.term) for a in resolve_overlaps(find_annotations(parse_caption(f"0:01 {line}"), PACK))]


@pytest.mark.parametrize("form", ["EBIT", "Ebit", "eBit"])
def test_ebit_is_recognized_and_left_as_written(form):
    assert found(f"o {form} ajustado subiu") == [(form, form, "EBIT")]


@pytest.mark.parametrize("form", ["Ebítida", "web ebita", "web ebit", "web eit"])
def test_the_garbles_of_ebitda_still_are(form):
    assert found(f"olha pro {form} ajustado") == [(form, "EBITDA", "EBITDA")]
