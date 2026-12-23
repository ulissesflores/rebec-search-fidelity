# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Lock the numbers drawn in the README pictures to the sealed measurement files.

Purpose
-------
``make_brand.py`` reads the pictures' numbers from the sealed JSON files. This test recomputes
each of them independently (set intersection for the recall, date arithmetic for the months,
hash comparison for the identical body) and compares them with ``facts.json`` and with the text
of the generated images.

How to run
----------
``python -m pytest assets/brand`` from the repository root.

Status
------
Presentation checks; the published numbers are locked by ``tests/test_paper_numbers.py``.

Author
------
Carlos Ulisses Flores, ORCID 0000-0002-6034-7765.
https://github.com/ulissesflores/rebec-search-fidelity
"""

import datetime
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))

import make_brand  # noqa: E402


def _load(rel: str) -> dict:
    return json.loads((ROOT / rel).read_text(encoding="utf-8"))


def test_one_body_for_six_terms() -> None:
    """The six public-search bodies share one SHA-256, one size and one MD5."""
    ps = _load("output/public-search-vs-database.json")["public_search"]
    assert len(ps) == 6
    assert len({v["sha256"] for v in ps.values()}) == 1
    assert len({v["md5"] for v in ps.values()}) == 1
    assert {v["bytes"] for v in ps.values()} == {make_brand.measure()["bytes"]} == {69877}


def test_recall_from_the_identifier_sets() -> None:
    """Recall is the intersection of the two identifier sets, never an interface estimate."""
    r = _load("data/derived/recall-dengue.json")
    f = make_brand.measure()
    assert f["found_dengue"] == len(set(r["database"]) & set(r["public_search"])) == 14
    assert f["db_dengue"] == len(set(r["database"])) == 17
    db = _load("output/public-search-vs-database.json")["registry_database"]
    assert db["dengue"]["recordsFiltered"] == f["db_dengue"]


def test_records_per_term() -> None:
    """The record counts printed in the chart are the database's own counts."""
    db = _load("output/public-search-vs-database.json")["registry_database"]
    assert make_brand.measure()["records"] == {
        t: db[t]["recordsFiltered"] for t in make_brand.TERMS
    }


def test_months_between_the_two_points() -> None:
    """Eleven months separate the archive capture and the live measurement."""
    cap = _load("output/archive-timeline.json")["captures_2025_09_23"][0]["timestamp"]
    d0 = datetime.date(int(cap[:4]), int(cap[4:6]), int(cap[6:8]))
    d1 = datetime.date.fromisoformat(
        _load("output/public-search-vs-database.json")["generated_utc"][:10]
    )
    assert round((d1 - d0).days / 30.44) == make_brand.measure()["months"] == 11


def test_committed_facts_are_current() -> None:
    """``facts.json`` was regenerated after the last change of the sealed files."""
    assert json.loads((HERE / "facts.json").read_text(encoding="utf-8")) == make_brand.measure()


def test_committed_images_match_the_generator(tmp_path: Path) -> None:
    """Every committed SVG is byte-identical to what ``make_brand.py`` draws from the data."""
    names = make_brand.write_all(make_brand.SPEC, tmp_path, make_brand.measure())
    assert sorted(names) == sorted(p.name for p in HERE.glob("*.svg"))
    for name in names:
        assert (HERE / name).read_bytes() == (tmp_path / name).read_bytes(), name


def test_images_show_the_numbers() -> None:
    """Each language version prints the headline numbers in its own number format."""
    f = make_brand.measure()
    for lang in make_brand.LANGS:
        for theme in make_brand.THEMES:
            cards = (HERE / f"cards-{lang}-{theme}.svg").read_text(encoding="utf-8")
            for shown in (
                make_brand.fmt(f["bytes"], lang, 0),
                f"{f['found_dengue']}/{f['db_dengue']}",
                make_brand.fmt(f["months"], lang, 0),
                f"{f['repaired']}/{f['defects']}",
            ):
                assert shown in cards
            chart = (HERE / f"chart-{lang}-{theme}.svg").read_text(encoding="utf-8")
            assert chart.count(make_brand.fmt(f["bytes"], lang, 0)) >= 6
