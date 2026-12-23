<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# 6. A short opening, a section for what happened later, and pictures that name the sample

- Status: accepted
- Date: 2026-12-23
- Updates: point 1 of ADR 0005 (where the two dated notes stand)

## Context

The opening of the READMEs carried some thirty numbers and two long notes before the cards with the findings. The banner said "the
same page for every query", which the README itself denies: six queries were made. The citation abstract still said that
the search does not query the registry's database and gave causes for two omissions, both withdrawn in ADR 0003. The
picture test searched for numbers in the SVG source, so a picture could change without failing it.

## Decision

1. The opening gives three results and says at once that the registry has changed since. The repair status and the two
   dated notes, unchanged in content, form the section "After the report".
2. The banner says six queries. The cards describe two dated captures, not a search that never filters.
3. A test redraws every picture from the sealed files and compares it byte by byte with the committed one.
4. The citation abstract says what was measured and that the cause of the omissions is not established.
5. The artifact root is no longer printed next to "Version 1.1.1" in the citation: the root of that deposit is `f8cfa7b1…`.

## Consequences

No sealed file changes, so the root stays `f15de0a4…`. The deposited manuscript is not edited.
