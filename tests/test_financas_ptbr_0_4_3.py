"""0.4.3: EV/EBITDA is its own indicator, found only by equality; variants from
real reviews; five terms no longer guessed from ordinary words."""

from pathlib import Path

import pytest

from transcript_normalizer import find_annotations, load_pack, parse_caption, resolve_overlaps
from transcript_normalizer.core.pack import Learned

PACK = load_pack(Path(__file__).resolve().parents[1] / "financas-ptbr" / "pack.yaml", learned=Learned())
EBITDA = next(t for t in PACK.terms if t.term == "EBITDA")
#: Garbles seen that are not in the pack, and only guessed at.
GUESSED = ["ebígida", "web eit", "emitida", "ebitida", "Ebitada", "bitda", "ebitdas"]


def found(line):
    annotations = resolve_overlaps(find_annotations(parse_caption(f"0:01 {line}"), PACK))
    return [(a.original, a.replacement, a.term) for a in annotations if a.band != "low"]


@pytest.mark.parametrize("before", ["", "o ", "e ", "é ", "eu ", "ver ", "em ", "vez ", "leve ", "EVA ", "CV "])
@pytest.mark.parametrize("form", ["EBITDA", "ebitda", *EBITDA.variants, *GUESSED])
def test_ebitda_alone_or_garbled_is_never_ev_ebitda(before, form):
    assert not [f for f in found(f"olha {before}{form} da empresa") if "EV/EBITDA" in f]


@pytest.mark.parametrize("line, original, written", [
    ("comparando PL, EV Bitda e EVBIT", "EV Bitda", "EV/EBITDA"),
    ("o EV/EBITDA da empresa", "EV/EBITDA", "EV/EBITDA"),
    ("o EV EBITDA da empresa", "EV EBITDA", "EV EBITDA"),
])
def test_ev_ebitda_is_found_where_it_is_written(line, original, written):
    assert found(line) == [(original, written, "EV/EBITDA")]


def test_ev_ebitda_is_not_guessed_from_something_close():
    for form in ("EV Bitta", "EV Bidda", "EV Bit", "EVA Bitda", "IV Bitda"):
        assert not [f for f in found(f"o {form} da empresa") if "EV/EBITDA" in f], form


@pytest.mark.parametrize("form, term", [
    ("Warren Buffet", "Warren Buffett"), ("Warnbuft", "Warren Buffett"), ("Warn Buff", "Warren Buffett"),
    ("valoeixo", "valuation"), ("comodities", "commodities"), ("ebista", "EBITDA"), ("bitdida", "EBITDA"),
    ("Ebítla", "EBITDA"), ("ebídida", "EBITDA"), ("ebídita", "EBITDA"), ("debentores", "debêntures"),
    ("Gepard", "Guepardo"), ("calabin", "Klabin"), ("dividendas", "dividendo"),
])
def test_the_variants_added(form, term):
    (annotation,) = resolve_overlaps(find_annotations(parse_caption(f"0:01 olha {form} aqui"), PACK))
    assert (annotation.original, annotation.term, annotation.band) == (form, term, "high")


@pytest.mark.parametrize("line", [
    "a África, parte da Europa", "eu guardo no caixa", "aguardo o resultado", "tá longe de ser",
    "ficou no rank das maiores", "o market maker", "foi o prefeito", "os mentores", "a margem exigida",
])
def test_ordinary_words_are_left_alone(line):
    assert found(line) == []


@pytest.mark.parametrize("name", ["Ártica", "Guepardo", "Gepardo", "tag along", "tagona", "Nubank", "no bank", "market share", "marketha"])
def test_the_exact_terms_are_still_found_as_listed(name):
    assert len(found(f"olha {name} aqui")) == 1
