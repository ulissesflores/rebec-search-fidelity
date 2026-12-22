#!/usr/bin/env python3
"""Corroborate the finding independently, through the Internet Archive.

``measure_public_search.py`` measures the public search of ReBEC today. This asks
a different question: for how long has it behaved this way, and is there a record
of it made by a third party who was not looking for the finding?

The Internet Archive captured three distinct queries against the same endpoint on
2025-09-23, within two minutes of one another. If the search worked, the three
captures would differ. That is the whole test.

Exit codes (see ``code/measurement.py``): 0 the corroboration held, 1 the captures
ceased to be identical -- if the premise of the test falls, the date claim must not
quietly survive it -- and 2 the archive could not be reached, which is not evidence
of anything. Before this file had a third code, an unreachable archive exited 1 and
read as "the finding no longer holds".

The default ``--out`` deliberately does NOT point at the JSON whose hash the report
publishes: following these instructions must not break the seal.

Usage
-----
``python3 code/measure_archive_timeline.py [--out output/reruns/archive-timeline.json]``
"""

from __future__ import annotations

import argparse
import datetime as dt
import gzip
import hashlib
import json
import sys
import urllib.parse
import urllib.request
from email.utils import parsedate_to_datetime

from measurement import add_out_argument, report_outcome, write_report

# The registry's server and archive.org itself answer differently to clients with
# no browser User-Agent; it is declared here so the test does not measure a third
# cause instead of the one it is about.
USER_AGENT = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/140.0 Safari/537.36"
)
CDX = "http://web.archive.org/cdx/search/cdx"
BASE = "https://ensaiosclinicos.gov.br/search/query/simple"

# The three captures of 2025-09-23, with the terms the archiver used.
CAPTURES = [
    ("20250923170818", "crohn"),
    ("20250923170946", "artrite psoriática"),
    ("20250923170959", "psoriatic arthritis"),
]


def get(url: str, timeout: int = 60) -> bytes:
    """Fetch a URL and return the raw body."""
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=timeout) as r:
        return r.read()


def term_present(term: str, text: str) -> bool:
    """Whether any word of the query appears in the (lower-cased) page.

    A compound query such as "artrite psoriática" counts as present when either word
    appears, so a capture cannot pass as "does not contain its term" because only the
    first word was looked for.
    """
    return any(word in text for word in term.lower().split())


def snapshot(timestamp: str, term: str) -> dict:
    """Download one capture verbatim and describe it.

    The ``id_`` suffix asks the Wayback Machine for the body as it was stored,
    without the archive's own banner, so the digest is of the registry's bytes.

    Parameters
    ----------
    timestamp : str
        Wayback timestamp, ``YYYYMMDDhhmmss``.
    term : str
        The query the archiver used, which the response should reflect and does not.

    Returns
    -------
    dict
        Timestamp, term, size, SHA-256, and whether the searched term appears at
        all in the returned HTML.
    """
    target = f"{BASE}?q={urllib.parse.quote_plus(term)}"
    expected_url = f"https://web.archive.org/web/{timestamp}id_/{target}"
    request = urllib.request.Request(expected_url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=60) as r:
        final_url = r.geturl()
        memento = r.headers.get("Memento-Datetime", "")
        body = r.read()
    if final_url != expected_url:
        raise ValueError(f"the archive redirected {timestamp} to {final_url}, not the capture")
    if not memento:
        raise ValueError(f"capture {timestamp} carries no Memento-Datetime header")
    real = parsedate_to_datetime(memento).astimezone(dt.UTC).strftime("%Y%m%d%H%M%S")
    if real != timestamp:
        raise ValueError(f"capture {timestamp} carries Memento-Datetime {memento}")
    if body[:2] == b"\x1f\x8b":  # the archive returns the body as it stored it
        body = gzip.decompress(body)
    text = body.decode("utf-8", "replace").lower()
    return {
        "timestamp": timestamp,
        "term": term,
        "bytes": len(body),
        "sha256": hashlib.sha256(body).hexdigest(),
        "term_present_in_html": term_present(term, text),
    }


def cdx_inventory() -> list[dict]:
    """List the archive's own index entries for this endpoint.

    The CDX index records one digest per capture, computed by the archive rather
    than by us -- so the identity of the three captures can be checked without
    trusting our download.
    """
    query = urllib.parse.urlencode(
        {
            "url": "ensaiosclinicos.gov.br/search/query/simple*",
            "output": "json",
            "fl": "timestamp,statuscode,digest,original",
            "limit": 200,
        }
    )
    rows = json.loads(get(f"{CDX}?{query}").decode())
    return [dict(zip(rows[0], row, strict=False)) for row in rows[1:]]


def main() -> int:
    """Fetch the three captures, compare them, write the report, return an exit code."""
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    add_out_argument(ap, "output/reruns/archive-timeline.json")
    args = ap.parse_args()

    # Every network call of this instrument is inside one boundary, and a failure
    # to reach the archive exits 2. It must never look like "the captures diverged".
    error: str | None = None
    captures: list[dict] = []
    inventory: list[dict] = []
    try:
        captures = [snapshot(ts, term) for ts, term in CAPTURES]
        inventory = cdx_inventory()
    except Exception as exc:  # network, archive outage, malformed CDX response
        error = f"{type(exc).__name__}: {exc}"

    valid = error is None and len(captures) == len(CAPTURES)
    digests = {c["sha256"] for c in captures}
    identical = valid and len(digests) == 1
    no_term_present = valid and not any(c["term_present_in_html"] for c in captures)

    report = {
        "generated_utc": dt.datetime.now(dt.UTC).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "source": "Internet Archive Wayback Machine (independent third party)",
        "captures_2025_09_23": captures,
        "cdx_inventory": inventory,
        "measurement": {
            "valid": valid,
            "captures_retrieved": len(captures),
            "captures_expected": len(CAPTURES),
            "error": error,
        },
        "verdict": {
            "three_distinct_terms_same_response": identical if valid else None,
            "single_sha256": next(iter(digests)) if identical else None,
            "no_capture_contains_its_own_term": no_term_present if valid else None,
            # null, never false, when the archive could not be read
            "corroboration_confirmed": (identical and no_term_present) if valid else None,
        },
    }
    write_report(args.out, json.dumps(report, ensure_ascii=False, indent=2), args.force)
    print(json.dumps(report["verdict"], ensure_ascii=False, indent=2))

    return report_outcome(
        valid,
        bool(report["verdict"]["corroboration_confirmed"]),
        held="the three archived captures of 2025-09-23 remain byte-identical.",
        refuted=(
            "the archive was read and the captures are no longer identical -- "
            "the premise of the duration claim has fallen."
        ),
        failed=f"the Internet Archive could not be read ({error}).",
    )


if __name__ == "__main__":
    sys.exit(main())
