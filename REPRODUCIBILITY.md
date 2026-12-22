# Reproducibility contract

## Two seals, deliberately different

This artifact separates what can be re-derived from what can only be preserved.

| Seal | What it covers | What the seal proves |
|---|---|---|
| **Frozen evidence** | `data/raw/`, `data/derived/`, the measurement JSONs in `output/` | The files still match the digests in the seal. The seal is public and can be rebuilt after a change, so it shows consistency with a published root, not that nothing changed since capture. It does **not** prove the measurements can be reproduced. |
| **Reproducible derivation** | `output/figures/`, every number in the report | Given the frozen captures and this code, the figures regenerate **byte-identically** and every published number recomputes. |

Both fold into one `artifact_root` (`PROVENANCE.json`), a SHA-256 Merkle-per-stage
left-fold chain. Any byte change in any sealed file changes the root.

## What cannot be re-run, and why that is the point

The live measurement of `ensaiosclinicos.gov.br` is **not** part of `run_all.py`. The
report describes a defect in a system somebody else operates, so the measurement is not
a function anyone can call twice and expect the same answer — and it should not be:

```bash
python code/measure_public_search.py     # exits non-zero once the search starts filtering
python code/measure_archive_timeline.py   # exits non-zero if the archived captures diverge
```

Those non-zero exits are the designed end of this finding. **If the registry repairs its
search, these instruments fail, and the repair — not this report — becomes the outcome of
record.** A replication harness that hid that behind a mock would be lying about what kind
of claim this is.

The Internet Archive arm has a second, permanent limit: the start date of defect 2 is
unknown and **unrecoverable**. A 2024 capture shows a client-side search widget, and a web
archive does not preserve what JavaScript rendered.

## Track 1 — light replication (default, no network)

Standard library plus pytest. Under a minute.

```bash
python -m pip install -r requirements.txt
python run_all.py
```

This regenerates both figures and checks them byte-for-byte, ties every published number
to the frozen JSONs in both languages, and verifies the provenance chain.

## Track 2 — full replication (network, non-deterministic by nature)

```bash
python code/measure_public_search.py      # live registry, both endpoints, six terms
python code/measure_archive_timeline.py    # Internet Archive, three 2025-09-23 captures
python code/measure_downstream_mentions.py      # the three co-occurrence counts of section 4.1
python -m pytest tests -m live           # cited URLs resolve; cited DOIs known to Crossref
```

Expect drift and read it correctly:

- **Response size varies between days.** An earlier run recorded 69.876 bytes; the reported
  run recorded 69.877. The page footer carries live counters. The identity that carries the
  finding is **between terms within one run**, never between days.
- **Europe PMC counts grow.** 2.798 / 1.234 / 494 on 2026-08-25. A later run returns more.
  The report states the date; `output/downstream-mentions.json` seals it.
- **The interface's own result estimate is unstable** ("approximately 38", then
  "approximately 20", same query). That is why recall is computed over identifier sets.

## What was not preserved

- The six August public-search response bodies: only their size, MD5 and SHA-256 are kept
  (`output/public-search-vs-database.json`), so the byte identity is a recorded result, not something a reader
  can recompute from the bodies.
- The raw API response for `dengue` and the run-level exports of the browser enumeration: the 17 database
  identifiers and the 16 public-search identifiers are kept as consolidated sets (`data/derived/`), an author
  record of two runs that agreed.
- The original compressed payloads and headers of the Wayback captures: the files in `data/raw/wayback/` are
  decoded bodies, and their SHA-1 does not match the CDX digest for the later captures.

The documents under `docs/paper/` are sealed and say more than these limits allow in places; the README states
the narrower reading ([ADR 0003](docs/adr/0003-scope-of-the-claims-and-what-the-seal-covers.md)).

## Environment

Python 3.11+. `requirements.txt` is the runtime floor; `requirements.lock` is the verbatim
freeze of the environment that signed the seal. `artifact_root` is environment-independent
by construction, so a different interpreter cannot invalidate it — `verify_chain.py` reports
an interpreter difference as INFO, never as failure.

## One measurement was made by a human, and is labelled as such

Defect 1 concerns what a person experiences, so it was measured in an ordinary desktop
Chrome, not by headless automation. Two quantities the report publishes come from that
session and are not recomputable: the unstable result estimate and the earlier body size.
They are traced to the documents that attest them in `docs/evidence/`, and the gate checks
that traceability rather than pretending to recompute them. A third — the number of result
URLs paged through for `dengue` — stays in the session record and is **not** published,
because it was never written to a sealed artefact and sealing it now would manufacture the
evidence after the fact.
