<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-en-dark.svg">
  <img alt="rebec-search-fidelity: six different search terms returned one byte-identical page of 69,877 bytes; for dengue the registry database holds 17 trials and the public search surfaces 14." src="assets/brand/banner-en-light.svg" width="100%">
</picture>

**On 2026-08-25 the public search of ReBEC, a WHO ICTRP primary registry, answered six different queries with the same byte-identical page, and surfaced 14 of the 17 trials that the registry's own data endpoint returns for `dengue`. This repository holds the instruments, the frozen captures and the sealed numbers.**

**English** · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · [Italiano](README.it.md) · [עברית](README.he.md)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.22102596.svg)](https://doi.org/10.5281/zenodo.22102596)
[![License: Apache-2.0](https://img.shields.io/badge/code-Apache--2.0-blue)](LICENSES/Apache-2.0.txt)
[![License: CC BY 4.0](https://img.shields.io/badge/paper-CC--BY--4.0-blue)](LICENSES/CC-BY-4.0.txt)
[![Python](https://img.shields.io/badge/python-3.11%2B-blue)](pyproject.toml)
[![tests](https://img.shields.io/badge/tests-23_passing-brightgreen)](tests/)
[![reproducible](https://img.shields.io/badge/reproducible-SHA--256_chain-brightgreen)](PROVENANCE.json)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18544/badge)](https://www.bestpractices.dev/projects/18544)

</div>

> [!NOTE]
> **Errata, 2026-12-22.** Three of the measuring scripts could report a verdict they had not measured (a blocked search read as "repaired", any certificate failure read as "does not cover the host"). The published numbers do not change; the corrected scripts, the rebuilt seal and the open items are in [`ERRATA.md`](ERRATA.md).

> [!IMPORTANT]
> **Result, as dated observations.** On **2026-08-25** (UTC): **(1)** the search box on the registry's home page sent
> the visitor to a hostname that the TLS certificate then served did not cover, so current Chrome ended on a security
> interstitial; **(2)** six different terms returned HTTP 200 with a single byte-identical body of **69,877 bytes**, while
> the registry's data endpoint reported 17, 1,452, 1, 0, 0 and 0 records of 9,629 for them; **(3)** for
> `dengue` the data endpoint returned **17** trials (a September re-measurement recorded 18) and the public search surfaced **14** of them (recall 14/17, one
> term, relative to that endpoint). Internet Archive captures of three different queries on **2025-09-23** are also
> byte-identical, **336 days** before: two measured points, not a continuous series.
>
> **Status at the last measurement (2026-09-04).** Defect 1 had a known repair: hostname verification of the
> `www` host succeeded on 2026-09-04, and the certificate-transparency record lists a certificate valid from 2026-08-25
> (the two records do not carry a shared serial number). Defect 2 still held (six terms, one body of
> 71,162 bytes). Recall was not measured again. The state of the registry on 2026-12-22 is in the note below.

> [!NOTE]
> **The registry on 2026-12-22 (observed after this report; not part of it).** This report describes what was measured on 2026-08-25 (and the repair status of 2026-09-04); today the registry is in better shape than the report describes. Seen in a real browser on 2026-12-22, 18:06-18:07 (GMT-3): the address the report measured (`/search/query/simple`) answers "404 Page Not Found"; a new page, `/busca`, filters (`dengue` about 35-36 results, `diabetes` about 1,820, `Creutzfeldt` none). For `dengue` the data endpoint held **18** trials (the 17 of August plus RBR-10zsdjr9) and the new page found **17 of the 18**; of the 17 of this report it found 16 (the old page found 14). The one it missed, RBR-5vpyh4, is a Covid-19 trial whose page does not contain the word "dengue"; searching by its code finds it. One term, one day, counts approximate (Google's). Coverage over other terms was not measured; this note does not say what changed, why or when, and does not call defect 2 repaired.

> [!NOTE]
> **Order of events around the report (UTC; the author's record, not a measurement).** On 2026-08-25 at 20:05 the author notified the registry and the Fiocruz citizen information service (SIC) of the problems, before publishing. At 22:54:08 the new certificate that covers the `www` host became valid (already recorded in §5.1 of the report). At 23:29 the registry's coordination replied, thanking the author for the notice and saying that, as a precaution, it had taken the Google search off the page while its technical team investigated the reported problem. On 2026-09-04 the re-measurement found the certificate repaired and the old search address still answering; on 2026-12-22 the old address answers 404 and the new `/busca` page found 17 of the 18 `dengue` trials (note above). **What can be said:** by the registry's own statement, the precaution was taken because of the reported problem, and the registry answered in about three and a half hours, which deserves credit. **What cannot be said:** that the report caused the new certificate or today's `/busca` page; only the order of the dates is known. The message is held by the author and is not distributed in this package.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-en-dark.svg">
  <img alt="69,877 bytes, the same page for all six terms; 14/17 dengue trials found by the public search; 11 months between the two measured points; 1 of 3 defects with a known repair (as of 2026-09-04)." src="assets/brand/cards-en-light.svg" width="100%">
</picture>

## The report

- **[English](docs/paper/MANUSCRIPT-en.md)**: version of record.
- **[Português](docs/paper/MANUSCRITO-pt-BR.md)**: full translation, same deposit, same DOI.

Both are deposited together; where they diverge, the English governs. They are sealed, and in places they say more than
the preserved evidence shows: this page gives the narrower reading, and
[ADR 0003](docs/adr/0003-scope-of-the-claims-and-what-the-seal-covers.md) lists the differences.

![Terminal: the integrity check of the sealed chain, then the test suite](assets/demo/verify-light.gif#gh-light-mode-only)
![Terminal: the integrity check of the sealed chain, then the test suite](assets/demo/verify-dark.gif#gh-dark-mode-only)

## How to read these numbers

| Observation | What it is | What it is not |
|---|---|---|
| One body for six terms | Six requests, one date, one client configuration; the size, MD5 and SHA-256 of each body are recorded and equal | A statement about every client, every query or every day. The bodies themselves were not kept |
| The page is a Google Custom Search element | Read from archived HTML and the widget's script (`data/raw/cse.js`) | Evidence about everything the server does: no network trace is preserved, so where the displayed results come from is not established |
| Recall 14/17 | Intersection of two identifier sets for **one term**, relative to what the data endpoint returned | Relevance. Neither side is an adjudicated standard; two public-only results (16 public, 14 shared) are reported separately |
| Why 3 trials are missing | The manuscript attributes two to index failures and one to a field not shown | An established mechanism: no index diagnostics or result listings are preserved |
| 336 days between two captures | Two measured dates | Continuous duration: intermittent behaviour or separate incidents are not excluded |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-en-dark.svg">
  <img alt="Size of the public search page by term: 69,877 bytes for all six terms, while the registry database holds 17, 1,452, 1, 0, 0 and 0 records for them." src="assets/brand/chart-en-light.svg" width="100%">
</picture>

## What this contributes

1. **A question measured with numbers.** Registry practice has been studied for adherence and completeness. This asks a
   different one: does the registry's public search return what its data endpoint holds? It answers for one registry,
   two dates, and one term for recall.
2. **A protocol that transfers.** The measurements pair a term of interest with a **positive control** and test whether
   the response body is **identical across different queries**: two cheap checks that tell an empty answer from an
   answer that ignores the query. The approach applies to other registries; the released code targets ReBEC.
3. **A finding built to expire.** The instruments are written to exit non-zero when the responses stop being identical.
   If ReBEC repairs the search, the repair, not this report, becomes the outcome of record. Defect 1 already has a recorded repair.

## At a glance

| | |
|---|---|
| Object | `ensaiosclinicos.gov.br`: ReBEC, WHO ICTRP primary registry |
| Measured | 2026-08-25 (live), 2025-09-23 (Internet Archive), 2026-09-04 (repair status) |
| Routes | 5: served HTML, real browser, DNS/TLS, published widget configuration, third-party archive |
| Recall | 14/17 for `dengue`, by identifier set, never by the interface's own estimate |
| Not claimed | intent, negligence, fault, or any statement about the registry's records |

## Quick start

```bash
python -m pip install -r requirements.txt
python run_all.py
```

```text
=== code/make_figure.py --lang en
=== code/make_figure.py --lang pt
=== code/quality_checks.py --offline
-> veredicto: PASS (0 falhas)
=== -m pytest tests -q
17 passed, 1 deselected
=== scripts/verify_chain.py
[PASS] artifact_root matches (f15de0a41060e01b...)
CHAIN INTACT

Replication complete: figures regenerated byte-identically, every published number
tied to the frozen data, provenance verified.
```

No network, no plotting stack, under a minute. `run_all.py` runs the report's `tests/`; the picture tests run with
`python -m pytest assets/brand`.

## Results (2026-08-25)

| Term | Public search: HTTP | Body (bytes) | Body SHA-256 | Data endpoint records (of 9,629) |
|---|---|---|---|---|
| `dengue` | 200 | 69,877 | `bbf0281…f47946` | 17 |
| `diabetes` | 200 | 69,877 | `bbf0281…f47946` | 1,452 |
| `prion` | 200 | 69,877 | `bbf0281…f47946` | 1 |
| `Creutzfeldt` | 200 | 69,877 | `bbf0281…f47946` | 0 |
| `Jakob` | 200 | 69,877 | `bbf0281…f47946` | 0 |
| `priônica` | 200 | 69,877 | `bbf0281…f47946` | 0 |

The three body columns do not vary; the last column does. That contrast is defect 2. Defect 1 is the chain of five
measured links between the search box and the interstitial:

![The five measured links between the registry's search box and a browser security interstitial](output/figures/fig1-defect1-chain.svg)

## What is and isn't claimed

**Claimed.** Three observable properties of a public system on stated dates, each measured by a released instrument
(the browser enumeration behind the recall was done by hand), most by two routes, and subordinate to one observation: the public search page is a client-side search element that
returned the same page for different queries.

**Not claimed.** No intent, negligence or fault. Not that ReBEC's *records* are incomplete: the data endpoint answered
every query put to it. Not that the search is unusable: on the canonical host, in the measured browser session, it worked. Not that it
never worked: the start date was not established. Not how people reach ReBEC's records: the WHO ICTRP portal is said to
carry the same records, and that was not measured. Not where the displayed results come from, nor why three trials were missing. Defect
1 is not generalised beyond current Chrome, and which of two mechanisms performs the `http` to `https` upgrade is left
open.

**Not preserved.** The six August response bodies (sizes and digests only), the raw `dengue` API response and the
run-level browser exports (consolidated identifier sets only), and the original compressed payloads of the Wayback
captures. See [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md).

**Frozen.** The captures under `data/raw/` and the sealed JSONs under `output/` are evidence, not functions.

## Integrity

```bash
python scripts/verify_chain.py     # exit 0 = intact, exit 1 = a sealed byte changed
```

```text
artifact_root = f15de0a41060e01b9a90c6588c1dea36ad62fee9606b76535bfd9cb249f0bf2e
```

A SHA-256 Merkle-per-stage left-fold chain over code, captures, sealed results, figures and the manuscripts. The root is
environment-independent, so any reviewer recomputes the same value; the figures are folded into it and regenerate
byte-identically ([a test asserts it](tests/test_determinism.py)). The chain is public and can be rebuilt after a
change: it shows consistency with a published root, not absence of alteration since capture.

## Layout

```text
code/            the released instruments plus the quality gate
scripts/         provenance chain: build, verify, hash utilities
tests/           every published number as an assertion; figure determinism
assets/brand/    the pictures of this page, drawn from the sealed JSONs, and their 6 tests
assets/demo/     the terminal recordings (vhs tapes and GIFs)
data/raw/        frozen captures: cse.js, the API contract, one API hit, Wayback bodies
data/derived/    consolidated identifier sets: measurement records, not rebuilt from the captures
output/          sealed measurement JSONs and figures/
docs/paper/      both editions, the calibration frozen before scoring, the audit
docs/evidence/   the browser session, the archive timeline, the superseded first framing
docs/adr/        architecture decision records
PROVENANCE.json  the seal
```

## Author

**Carlos Ulisses Flores** — CTO and Chief Researcher, Codex Hash Research Laboratory;
MSc candidate in Artificial Intelligence, American Global Tech University.

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/web-ulissesflores.com-informational)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-informational)](http://lattes.cnpq.br/6905246706890561)

No funding. No competing interests. No relationship of any kind with ReBEC, Fiocruz or Google.

## Citation

Cite the **concept DOI** [`10.5281/zenodo.22102596`](https://doi.org/10.5281/zenodo.22102596) to mean the work as such,
and the **version DOI** of the release you actually read to mean the exact bytes; every version has its own, listed
under the concept record (1.0.0 is `10.5281/zenodo.22102597`). `artifact_root` above covers the sealed files of that release.

```bibtex
@misc{flores2026rebec,
  author = {Flores, Carlos Ulisses},
  title  = {When a trial registry outsources its own search: measured defects
            in the public search of {ReBEC}},
  year   = {2026},
  doi    = {10.5281/zenodo.22102596},
  note   = {Version 1.1.1. artifact\_root
            f15de0a41060e01b9a90c6588c1dea36ad62fee9606b76535bfd9cb249f0bf2e}
}
```

Machine-readable metadata: [`CITATION.cff`](CITATION.cff), [`codemeta.json`](codemeta.json). How to contribute:
[`CONTRIBUTING.md`](CONTRIBUTING.md); conduct: [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md); security:
[`SECURITY.md`](SECURITY.md).

## License

Code Apache-2.0 · paper, figures and documentation CC-BY-4.0 · see [`NOTICE`](NOTICE) for the split and for the status
of the third-party captures redistributed as evidence.
