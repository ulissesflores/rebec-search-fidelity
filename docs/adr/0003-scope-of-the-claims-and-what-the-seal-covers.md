<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# 3. Scope of the claims, and what the seal covers

- Status: accepted
- Date: 2026-12-22

## Context

The report (version 1.1.1) is cited by DOI and its provenance chain seals the code, the frozen captures, the measurement
results, the figures and the two manuscripts. An independent review that recomputed what it could offline (identifier
sets, archived body digests, dates, the chain) and compared the recorded digests of the August bodies confirmed the
arithmetic: six identical recorded digests, recall of 14 of 17, 336 days between the two measured points, a chain that
verifies. It also found places where the landing page
and the manuscripts say more than the preserved evidence shows:

1. The architecture is inferred from archived HTML and the widget's script; no network trace or server-side evidence is
   kept, so "never queries its own database" is an inference, not an observation.
2. Two of the three omissions in the `dengue` recall are attributed to index failures and one to a field that is not
   displayed; no index diagnostics or listings are kept, so the mechanism is not established.
3. The six August response bodies, the raw `dengue` API response, the run-level browser exports and the original
   compressed Wayback payloads were not kept; their sizes, digests or consolidated sets were.
4. A certificate that became valid on 2026-08-25 and a hostname verification on 2026-09-04 do not establish when it was
   deployed or that a browser recovered.
5. The seal is public and can be rebuilt; it shows consistency with a published root, not absence of alteration since
   capture.
6. The landing page described defect 1 as current although the repository records its repair.

## Decision

1. **Sealed files are not changed.** The manuscripts, the instruments, the captures and the results stay byte for byte as
   in 1.1.1, so the root `f8cfa7b1…` still describes the same sealed files and the DOI the same release. Defects in the sealed instruments and in
   the manuscripts (a malformed reproduction table, the measurement-failure rule that can read an HTTP error as a
   repair, hostname mismatch equated with any verification failure) need a new version.
2. **The README states the narrower reading**: dated observations, repair status first, the architecture as an
   observed Google Custom Search element with no evidence of where its results come from, recall as relative to the
   registry's data endpoint for one term, mechanisms unresolved, and a list of what was not preserved.
3. **The pictures are drawn from the sealed results** by `assets/brand/make_brand.py`; `assets/brand/test_brand_numbers.py`
   recomputes the drawn numbers (set intersection, date arithmetic, digest comparison).
4. **The next version** corrects the manuscripts and instruments listed in decision 1 and preserves run-level evidence
   in future measurements.

## Alternatives considered

- **Edit the manuscripts now and re-seal.** Rejected: the DOI and the chain point at the sealed bytes.
- **Keep the README as the manuscript's abstract.** Rejected: a landing page that presents a repaired defect as current
  misleads about a named institution.
- **Title and headline with "never queries its own database".** Rejected: the evidence supports "returned the same page
  for six queries", not a statement about everything the server does.

## Consequences

- Readers of the README get the narrow, dated reading; readers of the manuscripts get the sealed text, with the
  differences listed here.
- The current state of the search was last measured on 2026-09-04 (defect 2 still held; recall not re-measured) and is
  not asserted today.

## Update 2026-12-22

The root `f8cfa7b1…` describes the 1.1.1 deposit. The corrections listed in `ERRATA.md` change three sealed scripts and rebuild the seal (see `PROVENANCE.json`); the published bytes of those scripts are kept in `docs/paper/superseded-files.json`.
