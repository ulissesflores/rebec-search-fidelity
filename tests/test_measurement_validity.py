"""A blocked or failing endpoint is a failed measurement, never a verdict about the finding."""

from __future__ import annotations

import json
import re
import ssl
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "code"))
import measure_archive_timeline as timeline  # noqa: E402
import measure_defect1_tls as tls  # noqa: E402
import measure_public_search as search  # noqa: E402
from measurement import EXIT_MEASUREMENT_FAILED  # noqa: E402


def _run_search(
    monkeypatch, tmp_path, public_status: int, body: bytes = b"same body", trap_status: int = 200
) -> int:
    """Run the public-search measurement with a fake network; return its exit code."""

    def fake(url, params, attempts=3):
        """Fake network: the public search answers ``public_status``, the data endpoint works."""
        if url == search.PUBLIC_SEARCH:
            return public_status, body
        term = params.get("search[value]")
        if term is None:
            return trap_status, json.dumps({"recordsFiltered": 9629, "recordsTotal": 9629}).encode()
        count = {"dengue": 120, "diabetes": 900}.get(term, 3)
        return 200, json.dumps({"recordsFiltered": count, "recordsTotal": 9629}).encode()

    monkeypatch.setattr(search, "fetch", fake)
    monkeypatch.setattr(sys, "argv", ["x", "--out", str(tmp_path / "out.json"), "--force"])
    return search.main()


REGISTRY_PAGE = b"<html><title>REBEC</title> the same page for every term</html>"


def test_healthy_run_still_confirms_the_finding(monkeypatch, tmp_path):
    """A 200 registry page, identical for every term, with a discriminating data endpoint."""
    assert _run_search(monkeypatch, tmp_path, 200, REGISTRY_PAGE) == 0


@pytest.mark.parametrize(
    "kwargs",
    [
        {"public_status": 204, "body": REGISTRY_PAGE},
        {"public_status": 200, "body": b"<html>Access denied, solve the captcha</html>"},
        {"public_status": 200, "body": REGISTRY_PAGE, "trap_status": 403},
    ],
)
def test_other_ways_of_not_running_the_search_are_failed_measurements(
    monkeypatch, tmp_path, kwargs
):
    """204, a block page served as 200 and a blocked trap query never read as a verdict."""
    assert _run_search(monkeypatch, tmp_path, **kwargs) == EXIT_MEASUREMENT_FAILED


@pytest.mark.parametrize("status", [403, 429, 500, 503])
def test_blocked_public_search_is_a_failed_measurement(monkeypatch, tmp_path, status):
    """The public search answering 403/429/5xx must not read as 'the registry repaired it'."""
    assert _run_search(monkeypatch, tmp_path, status) == EXIT_MEASUREMENT_FAILED
    report = json.loads((tmp_path / "out.json").read_text())
    assert report["measurement"]["valid"] is False
    assert report["verdict"]["finding_confirmed"] is None


def test_unrecognised_parameter_trap_needs_real_counts(monkeypatch, tmp_path):
    """``None == None`` must not count as 'returns the whole database'."""
    monkeypatch.setattr(search, "fetch", lambda url, params, attempts=3: (200, b'{"x": 1}'))
    monkeypatch.setattr(sys, "argv", ["x", "--out", str(tmp_path / "o.json"), "--force"])
    search.main()
    report = json.loads((tmp_path / "o.json").read_text())
    assert report["unrecognised_parameter"]["returns_whole_database"] is False


@pytest.mark.parametrize(
    "code, mismatch", [(62, True), (64, True), (10, False), (18, False), (20, False)]
)
def test_only_a_name_mismatch_counts_as_not_covering_the_host(monkeypatch, code, mismatch):
    """An expired or untrusted certificate does not prove the certificate misses the host name."""
    error = ssl.SSLCertVerificationError(code, "failure")
    error.verify_code = code
    error.verify_message = "failure"

    def refuse(*args, **kwargs):
        """Refuse the connection as a failed certificate verification."""
        raise error

    monkeypatch.setattr(tls.socket, "create_connection", refuse)
    if mismatch:
        assert tls.verified_handshake("example.test")[0] is False
    else:
        with pytest.raises(ssl.SSLCertVerificationError):
            tls.verified_handshake("example.test")


def test_every_word_of_a_compound_query_is_looked_for():
    """'artrite psoriática' counts as present when the second word appears alone."""
    assert timeline.term_present("artrite psoriática", "só psoriática aqui")
    assert not timeline.term_present("artrite psoriática", "nada disso")


def test_superseded_scripts_keep_their_published_hashes_in_both_editions():
    """Both editions print the published bytes of the three corrected scripts."""
    root = Path(__file__).resolve().parent.parent
    listed = json.loads((root / "docs" / "paper" / "superseded-files.json").read_text())
    assert sorted(listed["superseded"]) == [
        "code/measure_archive_timeline.py",
        "code/measure_defect1_tls.py",
        "code/measure_public_search.py",
    ]
    for name in ("MANUSCRIPT-en.md", "MANUSCRITO-pt-BR.md"):
        text = (root / "docs" / "paper" / name).read_text(encoding="utf-8")
        for label, entry in listed["superseded"].items():
            printed = re.search(rf"`{re.escape(label)}`\s*\|\s*`([0-9a-f]{{64}})`", text)
            assert printed and printed.group(1) == entry["published_sha256"], (name, label)
