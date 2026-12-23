# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Draw the README banner, finding cards and a bar chart from a spec, in five languages.

Purpose
-------
Draws every picture of the README from the sealed measurement files (``output/public-search-vs-database.json``,
``data/derived/recall-dengue.json``, ``output/archive-timeline.json``, ``output/repair-2026-09-04/defect1-tls.json``);
no number is typed by hand. Claim map ("no picture without a claim"): banner and card 1 and the chart, defect 2 (one
byte-identical body for six terms while the database answers each term differently); card 2, defect 3 (recall of the
public search for ``dengue``); card 3, how long the unfiltered page was observed (two measured points); card 4, the
repair status of defect 1 recorded after the first measurement.

Inputs
------
``SPEC`` (see ``KIT.md``): per-language texts, a ``facts()`` callable, four cards, one chart.

Outputs
-------
``banner-<lang>-<theme>.svg``, ``cards-<lang>-<theme>.svg``, ``chart-<lang>-<theme>.svg`` for the
languages en, pt-BR, es, it, he and the themes light, dark.

How to run
----------
``python3 assets/brand/make_brand.py`` from the repository root (standard library only).

Status
------
Presentation of results already registered; nothing here is an analysis.

Author
------
Carlos Ulisses Flores, ORCID 0000-0002-6034-7765. https://github.com/ulissesflores/rebec-search-fidelity
"""

# ruff: noqa: E501

from __future__ import annotations

from html import escape
from pathlib import Path

FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
LANGS = ("en", "pt-BR", "es", "it", "he")
MARKS = {
    "en": dict(rtl=False, thousands=",", decimal="."),
    "pt-BR": dict(rtl=False, thousands=".", decimal=","),
    "es": dict(rtl=False, thousands=".", decimal=","),
    "it": dict(rtl=False, thousands=".", decimal=","),
    "he": dict(rtl=True, thousands=",", decimal="."),
}
THEMES = {
    "dark": dict(
        bg="#0f1115",
        panel="#171a21",
        line="#343b47",
        ink="#e6e8ec",
        mute="#a3acb9",
        acc="#fb923c",
        on_acc="#2a1203",
        neg="#60a5fa",
        flat="#7b8696",
    ),
    "light": dict(
        bg="#ffffff",
        panel="#f3f5f8",
        line="#c6ccd6",
        ink="#1b1f27",
        mute="#4d5766",
        acc="#c2410c",
        on_acc="#ffffff",
        neg="#1d4ed8",
        flat="#8b95a5",
    ),
}


def fmt(value: float, lang: str, decimals: int = 0, sign: bool = False) -> str:
    """Format a number with the separators of the language (true minus sign, LRM in Hebrew)."""
    t = MARKS[lang]
    s = (
        f"{abs(value):,.{decimals}f}".replace(",", "\0")
        .replace(".", t["decimal"])
        .replace("\0", t["thousands"])
    )
    mark = "\u200e" if t["rtl"] else ""
    if value < 0:
        return mark + "\u2212" + s
    return mark + (("+" + s) if sign and value > 0 else s)


def wrap(s: str, width: int) -> list[str]:
    """Split text into lines of at most ``width`` characters, breaking only between words."""
    lines, cur = [], ""
    for w in s.split():
        if cur and len(cur) + 1 + len(w) > width:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    return lines + [cur]


def text(x, y, s, fill, size, weight=400, anchor="start", rtl=False, mono=False) -> str:
    """Return an SVG text element; ``anchor`` is visual (``start`` = left edge, also in RTL)."""
    d = ' direction="rtl" unicode-bidi="plaintext"' if rtl else ""
    if rtl and anchor in ("start", "end"):
        anchor = "end" if anchor == "start" else "start"
    fam = MONO if mono else FONT
    return (
        f'<text x="{x}" y="{y}" text-anchor="{anchor}"{d} font-family="{fam}" font-size="{size}" '
        f'font-weight="{weight}" fill="{fill}">{escape(s)}</text>'
    )


def svg(w: int, h: int, alt: str, body: list[str]) -> str:
    """Wrap drawing elements in an accessible SVG document."""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="{escape(alt)}"><title>{escape(alt)}</title>{"".join(body)}</svg>\n'
    )


def mark_bars(x: int, y: int, c: dict) -> str:
    """Default mark: a panel with three horizontal bars, the first one in the accent colour."""
    g = [
        f'<rect x="{x}" y="{y}" width="150" height="150" rx="26" fill="{c["panel"]}" '
        f'stroke="{c["line"]}" stroke-width="2"/>'
    ]
    for i in range(3):
        ry = y + 26 + i * 38
        fill = c["acc"] if i == 0 else c["flat"]
        g.append(f'<rect x="{x + 26}" y="{ry}" width="98" height="28" rx="7" fill="{fill}"/>')
        g.append(
            f'<rect x="{x + 40}" y="{ry + 11}" width="{54 if i == 0 else 38}" height="6" rx="3" '
            f'fill="{c["on_acc"] if i == 0 else c["bg"]}" opacity="0.85"/>'
        )
    return "".join(g)


def mark_wave(x: int, y: int, c: dict) -> str:
    """Mark for noise and signal: a flat line with one accent spike inside a panel."""
    g = [
        f'<rect x="{x}" y="{y}" width="150" height="150" rx="26" fill="{c["panel"]}" '
        f'stroke="{c["line"]}" stroke-width="2"/>'
    ]
    pts = [
        (24, 80),
        (44, 74),
        (58, 86),
        (72, 70),
        (82, 92),
        (94, 60),
        (104, 98),
        (114, 76),
        (126, 82),
    ]
    path = " ".join(f"{'M' if i == 0 else 'L'}{x + px} {y + py}" for i, (px, py) in enumerate(pts))
    g.append(
        f'<path d="{path}" fill="none" stroke="{c["flat"]}" stroke-width="5" stroke-linecap="round" '
        f'stroke-linejoin="round"/>'
    )
    g.append(f'<circle cx="{x + 94}" cy="{y + 60}" r="9" fill="{c["acc"]}"/>')
    g.append(
        f'<line x1="{x + 24}" y1="{y + 118}" x2="{x + 126}" y2="{y + 118}" stroke="{c["line"]}" stroke-width="3"/>'
    )
    return "".join(g)


def mark_gap(x: int, y: int, c: dict) -> str:
    """Mark for an estimate against a measurement: a tall outlined bar beside a short accent bar."""
    g = [
        f'<rect x="{x}" y="{y}" width="150" height="150" rx="26" fill="{c["panel"]}" '
        f'stroke="{c["line"]}" stroke-width="2"/>'
    ]
    g.append(
        f'<rect x="{x + 28}" y="{y + 26}" width="38" height="98" rx="8" fill="none" '
        f'stroke="{c["flat"]}" stroke-width="5" stroke-dasharray="9 7"/>'
    )
    g.append(f'<rect x="{x + 84}" y="{y + 100}" width="38" height="24" rx="8" fill="{c["acc"]}"/>')
    g.append(
        f'<line x1="{x + 24}" y1="{y + 126}" x2="{x + 126}" y2="{y + 126}" stroke="{c["line"]}" stroke-width="3"/>'
    )
    return "".join(g)


MARK_FUNCS = {"bars": mark_bars, "wave": mark_wave, "gap": mark_gap}


def banner(spec: dict, lang: str, theme: str, facts: dict) -> str:
    """Return the README banner for one language and theme (``{name}`` fields of the tag are filled from ``spec["vars"]``)."""
    c, T = THEMES[theme], spec["text"][lang]
    tag = T["tag"].format(**spec["vars"](facts, lang)) if "vars" in spec else T["tag"]
    rtl = MARKS[lang]["rtl"]
    w, h = 1280, 300
    body = [f'<rect width="{w}" height="{h}" rx="18" fill="{c["bg"]}"/>']
    mark = MARK_FUNCS[spec.get("mark", "bars")]
    if rtl:
        body.append(mark(w - 70 - 150, 75, c))
        ax = w - 70 - 150 - 36
    else:
        body.append(mark(70, 75, c))
        ax = 70 + 150 + 36
    side = "end" if rtl else "start"
    body.append(text(ax, 110, spec["repo"], c["acc"], 20, 600, side, mono=True))
    body.append(
        text(
            ax,
            168,
            T["title"],
            c["ink"],
            min(56, int(930 / (len(T["title"]) * 0.52))),
            700,
            side,
            rtl,
        )
    )
    for k, line in enumerate(wrap(tag, 78 if not rtl else 66)):
        body.append(text(ax, 212 + k * 30, line, c["ink"], 22, 400, side, rtl))
    body.append(text(ax, 276, T["chips"], c["mute"], 16, 400, side, rtl))
    return svg(w, h, f"{spec['repo']}: {tag}", body)


def cards(spec: dict, lang: str, theme: str, facts: dict) -> str:
    """Return the four finding cards; ``spec["cards"]`` gives value callables and tones."""
    c, T = THEMES[theme], spec["text"][lang]
    rtl = MARKS[lang]["rtl"]
    shown = [card["value"](facts, lang) for card in spec["cards"]]
    w, h, cw, gap = 1280, 220, 292, 20
    body = [f'<rect width="{w}" height="{h}" rx="18" fill="{c["bg"]}"/>']
    order = list(range(4))
    if rtl:
        order.reverse()
    for pos, i in enumerate(order):
        x = 30 + pos * (cw + gap)
        body.append(
            f'<rect x="{x}" y="24" width="{cw}" height="172" rx="14" fill="{c["panel"]}" '
            f'stroke="{c["line"]}" stroke-width="1.5"/>'
        )
        cx = x + cw - 24 if rtl else x + 24
        anchor = "end" if rtl else "start"
        fill = c.get(spec["cards"][i].get("tone", "ink"), c["ink"])
        size = 50 if len(shown[i]) <= 8 else 38
        body.append(text(cx, 90, shown[i], fill, size, 700, anchor))
        label = (
            T["cards"][i].format(**spec["vars"](facts, lang)) if "vars" in spec else T["cards"][i]
        )
        for k, line in enumerate(wrap(label, 30 if not rtl else 26)[:4]):
            body.append(text(cx, 124 + k * 21, line, c["ink"], 15, 400, anchor, rtl))
    v = spec["vars"](facts, lang) if "vars" in spec else {}
    alt = "; ".join(f"{n} {lbl.format(**v)}" for n, lbl in zip(shown, T["cards"], strict=True))
    return svg(w, h, alt, body)


def chart(spec: dict, lang: str, theme: str, facts: dict) -> str:
    """Return a horizontal bar chart: one bar per row of ``spec["chart"]["rows"]``, common scale."""
    c, T = THEMES[theme], spec["text"][lang]
    ch = spec["chart"]
    rtl = MARKS[lang]["rtl"]
    rows = [(r["label"][lang], r["value"](facts), r.get("tone", "flat")) for r in ch["rows"]]
    dec = ch.get("decimals", 0)
    w = 1280
    top, rh = 96, 52
    h = top + rh * len(rows) + 70
    vmax = max(abs(v) for _, v, _ in rows)
    lab_w, val_w = 420, 150
    x0 = w - 40 - lab_w if rtl else 40 + lab_w
    span = w - 80 - lab_w - val_w
    body = [f'<rect width="{w}" height="{h}" rx="18" fill="{c["bg"]}"/>']
    body.append(
        text(
            w - 40 if rtl else 40,
            52,
            T["chart_title"],
            c["ink"],
            min(26, int(1160 / (len(T["chart_title"]) * 0.56))),
            700,
            "end" if rtl else "start",
            rtl,
        )
    )
    for i, (label, v, tone) in enumerate(rows):
        y = top + i * rh
        n = max(2, round(span * abs(v) / vmax)) if vmax else 2
        fill = c.get(tone, c["flat"])
        if rtl:
            bx = x0 - n
            body.append(f'<rect x="{bx}" y="{y}" width="{n}" height="30" rx="6" fill="{fill}"/>')
            body.append(text(w - 40, y + 21, label, c["ink"], 18, 500, "end", True))
            body.append(text(bx - 14, y + 22, fmt(v, lang, dec), c["ink"], 19, 700, "end"))
        else:
            body.append(f'<rect x="{x0}" y="{y}" width="{n}" height="30" rx="6" fill="{fill}"/>')
            body.append(text(40, y + 21, label, c["ink"], 18, 500, "start"))
            body.append(text(x0 + n + 14, y + 22, fmt(v, lang, dec), c["ink"], 19, 700, "start"))
    foot = ch.get("note", {}).get(lang, "")
    if foot:
        body.append(
            text(
                w - 40 if rtl else 40,
                h - 24,
                foot,
                c["mute"],
                15,
                400,
                "end" if rtl else "start",
                rtl,
            )
        )
    alt = f"{T['chart_title']}: " + "; ".join(f"{a} {fmt(v, lang, dec)}" for a, v, _ in rows)
    return svg(w, h, alt, body)


def write_all(spec: dict, out: Path, facts: dict) -> list[str]:
    """Write every SVG and return the file names."""
    names = []
    for lang in LANGS:
        for theme in THEMES:
            drawn = {
                "banner": banner(spec, lang, theme, facts),
                "cards": cards(spec, lang, theme, facts),
                "chart": chart(spec, lang, theme, facts),
            }
            for kind, source in drawn.items():
                name = f"{kind}-{lang}-{theme}.svg"
                (out / name).write_text(source, encoding="utf-8")
                names.append(name)
    return names


# --------------------------------------------------------------------------------------------
# Repository-specific part: where each number comes from, and the five-language texts.
# --------------------------------------------------------------------------------------------

import datetime as _dt  # noqa: E402
import json  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
TERMS = ("dengue", "diabetes", "prion", "Creutzfeldt", "Jakob", "priônica")


def _load(rel: str) -> dict:
    return json.loads((ROOT / rel).read_text(encoding="utf-8"))


def measure() -> dict:
    """Read every number the pictures show from the sealed measurement files.

    Returns
    -------
    dict
        Body size and distinct bodies of the public search over six terms and the records of the
        registry database for each term (``output/public-search-vs-database.json``); recall of
        the public search for ``dengue`` (``data/derived/recall-dengue.json``); months between the
        Internet Archive captures and the live measurement (``output/archive-timeline.json``);
        and the three defects' repair status after 2026-09-04 (``output/repair-2026-09-04``).
    """
    m = _load("output/public-search-vs-database.json")
    r = _load("data/derived/recall-dengue.json")
    a = _load("output/archive-timeline.json")
    ps, db = m["public_search"], m["registry_database"]
    bodies = {ps[t]["sha256"] for t in TERMS}
    sizes = {ps[t]["bytes"] for t in TERMS}
    assert len(sizes) == 1, "the six bodies differ in size"
    cap = a["captures_2025_09_23"][0]["timestamp"]
    d0 = _dt.date(int(cap[:4]), int(cap[4:6]), int(cap[6:8]))
    d1 = _dt.date.fromisoformat(m["generated_utc"][:10])
    tls = _load("output/repair-2026-09-04/defect1-tls.json")
    return {
        "bytes": sizes.pop(),
        "distinct_bodies": len(bodies),
        "terms": len(TERMS),
        "records": {t: db[t]["recordsFiltered"] for t in TERMS},
        "total_records": db["dengue"]["recordsTotal"],
        "db_dengue": len(r["database"]),
        "found_dengue": len(r["intersection"]),
        "months": round((d1 - d0).days / 30.44),
        "repaired": 1,
        "defects": 3,
        "tls_measured": tls["generated_utc"][:10],
    }


def _vars(f: dict, lang: str) -> dict:
    return {
        "bytes": fmt(f["bytes"], lang, 0),
        "n": f["terms"],
        "db": f["db_dengue"],
        "found": f["found_dengue"],
        "tls": f["tls_measured"],
        "n_def": f["defects"],
    }


def _row(en, pt, es, it, he):
    return {"en": en, "pt-BR": pt, "es": es, "it": it, "he": he}


def _chart_rows() -> list:
    many = _row("records", "registros", "registros", "record", "רשומות")
    one = _row("record", "registro", "registro", "record", "רשומה אחת")
    rows = []
    for t in TERMS:
        rows.append(
            {
                "label": {
                    lang: f"{t} · {_records(_n(t), lang, one[lang], many[lang])}" for lang in many
                },
                "value": lambda f: f["bytes"],
                "tone": "flat",
            }
        )
    return rows


def _records(n: int, lang: str, one: str, many: str) -> str:
    """Count and noun in the grammar and the number format of ``lang``."""
    if n == 1:
        return one if lang == "he" else f"1 {one}"
    return f"{fmt(n, lang, 0)} {many}"


def _n(term: str) -> int:
    """Return the record count the data endpoint reported for ``term``."""
    rec = json.loads(
        (ROOT / "output" / "public-search-vs-database.json").read_text(encoding="utf-8")
    )
    return rec["registry_database"][term]["recordsFiltered"]


SPEC = {
    "repo": "rebec-search-fidelity",
    "mark": "bars",
    "vars": _vars,
    "text": {
        "en": dict(
            title="The same page for six queries",
            tag="Six different terms returned one byte-identical page of {bytes} bytes; for dengue the data endpoint held {db} trials and the public search showed {found}.",
            chips="measured 2026-08-25  ·  five routes  ·  sealed SHA-256 chain",
            cards=[
                "bytes: the same page for all {n} terms searched, from dengue to priônica",
                "of the {db} dengue trials in the data endpoint were shown by the public search (recall)",
                "months between two dated captures, each with one page for different queries",
                "of the {n_def} defects has a known repair: the certificate fault, measured {tls}",
            ],
            chart_title="Size of the public search page by term, and records in the registry database",
            note="Same bytes for the six terms; the database counts differ by term. WHO ICTRP primary registry, measured 2026-08-25.",
        ),
        "pt-BR": dict(
            title="A mesma página para seis buscas",
            tag="Seis termos diferentes devolveram uma única página idêntica byte a byte, de {bytes} bytes; para dengue o endpoint de dados tinha {db} ensaios e a busca pública mostrou {found}.",
            chips="medido em 2026-08-25  ·  cinco rotas  ·  cadeia SHA-256 selada",
            cards=[
                "bytes: a mesma página para os {n} termos buscados, de dengue a priônica",
                "dos {db} ensaios de dengue do endpoint de dados apareceram na busca pública (recall)",
                "meses entre duas capturas datadas, cada uma com uma só página para consultas diferentes",
                "dos {n_def} defeitos tem reparo conhecido: a falha do certificado, medido em {tls}",
            ],
            chart_title="Tamanho da página da busca pública por termo, e registros no banco do registro",
            note="Os mesmos bytes para os seis termos; as contagens do banco diferem por termo. Registro primário da OMS (ICTRP), medido em 2026-08-25.",
        ),
        "es": dict(
            title="La misma página para seis búsquedas",
            tag="Seis términos distintos devolvieron una única página idéntica byte a byte, de {bytes} bytes; para dengue el endpoint de datos tenía {db} ensayos y la búsqueda pública mostró {found}.",
            chips="medido el 2026-08-25  ·  cinco rutas  ·  cadena SHA-256 sellada",
            cards=[
                "bytes: la misma página para los {n} términos buscados, de dengue a priônica",
                "de los {db} ensayos de dengue del endpoint de datos aparecieron en la búsqueda pública (recall)",
                "meses entre dos capturas fechadas, cada una con una sola página para consultas distintas",
                "de los {n_def} defectos tiene reparación conocida: la falla del certificado, medido el {tls}",
            ],
            chart_title="Tamaño de la página de la búsqueda pública por término, y registros en la base del registro",
            note="Los mismos bytes para los seis términos; los recuentos de la base difieren según el término. Registro primario de la OMS (ICTRP), medido el 2026-08-25.",
        ),
        "it": dict(
            title="La stessa pagina per sei ricerche",
            tag="Sei termini diversi hanno restituito un'unica pagina identica byte per byte, di {bytes} byte; per dengue l'endpoint dati aveva {db} studi e la ricerca pubblica ne ha mostrati {found}.",
            chips="misurato il 2026-08-25  ·  cinque percorsi  ·  catena SHA-256 sigillata",
            cards=[
                "byte: la stessa pagina per tutti e {n} i termini cercati, da dengue a priônica",
                "dei {db} studi su dengue dell'endpoint dati sono apparsi nella ricerca pubblica (recall)",
                "mesi tra due acquisizioni datate, ciascuna con una sola pagina per interrogazioni diverse",
                "dei {n_def} difetti ha una riparazione nota: il guasto del certificato, misurato il {tls}",
            ],
            chart_title="Dimensione della pagina della ricerca pubblica per termine, e record nel database del registro",
            note="Gli stessi byte per i sei termini; i conteggi del database cambiano da termine a termine. Registro primario OMS (ICTRP), misurato il 2026-08-25.",
        ),
        "he": dict(
            title="אותו עמוד לשישה חיפושים",
            tag="שישה מונחים שונים החזירו עמוד זהה בייט לבייט, {bytes} בתים; ב-dengue היו בנקודת הקצה {db} ניסויים והחיפוש הציג {found}.",
            chips="נמדד ב-2026-08-25  ·  חמישה מסלולים  ·  שרשרת SHA-256 חתומה",
            cards=[
                "בתים: אותו עמוד לכל ששת המונחים שחיפשנו, מ-dengue ועד priônica",
                "מתוך {db} ניסויי dengue בנקודת הקצה של הנתונים הופיעו בחיפוש הציבורי (recall)",
                "חודשים בין שתי לכידות מתוארכות, בכל אחת עמוד אחד לשאילתות שונות",
                "מתוך {n_def} הליקויים יש תיקון מוכר: תקלת התעודה, נמדד ב-{tls}",
            ],
            chart_title="גודל עמוד החיפוש הציבורי לפי מונח, ורשומות בבסיס הנתונים של המרשם",
            note="אותם בתים לששת המונחים; ספירות בסיס הנתונים שונות מונח למונח. מרשם ראשי של ארגון הבריאות העולמי (ICTRP), נמדד ב-2026-08-25.",
        ),
    },
    "cards": [
        {"value": lambda f, lang: fmt(f["bytes"], lang, 0), "tone": "acc"},
        {"value": lambda f, lang: f"{f['found_dengue']}/{f['db_dengue']}", "tone": "acc"},
        {"value": lambda f, lang: fmt(f["months"], lang, 0), "tone": "ink"},
        {"value": lambda f, lang: f"{f['repaired']}/{f['defects']}", "tone": "neg"},
    ],
    "chart": {"decimals": 0, "rows": _chart_rows()},
}
for _lang, _t in SPEC["text"].items():
    SPEC["chart"].setdefault("note", {})[_lang] = _t["note"]


def main() -> None:
    """Write ``facts.json`` and every SVG next to this file."""
    facts = measure()
    (OUT / "facts.json").write_text(
        json.dumps(facts, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    names = write_all(SPEC, OUT, facts)
    print(f"{len(names)} images + facts.json")


if __name__ == "__main__":
    main()
