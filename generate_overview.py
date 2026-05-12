#!/usr/bin/env python3
"""Generate a plain-text overview of the BSLVC SQLite database.

Usage:
    python generate_overview.py [DB_PATH] [--output OUTPUT_PATH]

Defaults:
    DB_PATH     – BSLVC_sqlite.db (in the current working directory)
    OUTPUT_PATH – BSLVC_overview.txt (placed next to the database file)
"""

import argparse
import sqlite3
import sys
from collections import defaultdict
from datetime import datetime
from pathlib import Path

# Maps Variety_Type codes to human-readable labels, in display order.
VARIETY_TYPE_LABELS: dict[str, str] = {
    "ENL": "ENL – English as Native Language",
    "ESL": "ESL – English as Second Language",
    "EFL": "EFL – English as Foreign Language",
    "AI-ENL": "AI-ENL – AI-generated responses (ENL context)",
    "AI-ESL": "AI-ESL – AI-generated responses (ESL context)",
    "AI-EFL": "AI-EFL – AI-generated responses (EFL context)",
    "UNCLEAR": "UNCLEAR – variety not determinable",
    "": "Unclassified",
}

VARIETY_TYPE_ORDER = list(VARIETY_TYPE_LABELS.keys())


def _order_key(vtype: str) -> int:
    try:
        return VARIETY_TYPE_ORDER.index(vtype)
    except ValueError:
        return len(VARIETY_TYPE_ORDER)


def generate_overview(db_path: str, output_path: str | None = None) -> None:
    """Read the SQLite database and write a formatted plain-text overview."""
    db_path = Path(db_path)
    if not db_path.exists():
        print(f"Error: database file not found: {db_path}", file=sys.stderr)
        sys.exit(1)

    if output_path is None:
        out = db_path.parent / "BSLVC_overview.txt"
    else:
        out = Path(output_path)

    con = sqlite3.connect(db_path)
    cur = con.cursor()

    # ── Metadata ─────────────────────────────────────────────────────────────
    meta = cur.execute(
        "SELECT Version, CreatedTimestamp, TotalInformants, Notes "
        "FROM DatabaseMetadata ORDER BY ID DESC LIMIT 1"
    ).fetchone()
    version, created_ts, total_informants, notes = meta

    # ── Item counts ───────────────────────────────────────────────────────────
    n_lexical_items = cur.execute("SELECT COUNT(*) FROM LexicalColumns").fetchone()[0]
    n_grammar_spoken = cur.execute(
        "SELECT COUNT(*) FROM bslvc_meta WHERE section = 'Spoken'"
    ).fetchone()[0]
    n_grammar_written = cur.execute(
        "SELECT COUNT(*) FROM bslvc_meta WHERE section = 'Written'"
    ).fetchone()[0]
    n_grammar_total = n_grammar_spoken + n_grammar_written

    # ── Data collection timespan ─────────────────────────────────────────────
    year_min, year_max = cur.execute(
        "SELECT MIN(CAST(Year AS INTEGER)), MAX(CAST(Year AS INTEGER)) "
        "FROM Informants WHERE Year IS NOT NULL AND Year != ''"
    ).fetchone()

    # ── Variety counts ────────────────────────────────────────────────────────
    n_varieties = cur.execute(
        "SELECT COUNT(DISTINCT MainVariety) FROM Informants "
        "WHERE MainVariety IS NOT NULL AND MainVariety != ''"
    ).fetchone()[0]

    # ── Global lexical / grammar participant counts ───────────────────────────
    # Lexical: first lexical item (aDropInTheOcean) is not 'ND'
    # Grammar: spoken A1 or written G1 is not 'ND'
    n_with_lexical, n_with_grammar = cur.execute(
        """
        SELECT
            SUM(CASE WHEN li.aDropInTheOcean IS NOT NULL
                          AND li.aDropInTheOcean != 'ND' THEN 1 ELSE 0 END),
            SUM(CASE WHEN (sp.A1 IS NOT NULL AND sp.A1 != 'ND')
                         OR  (wr.G1 IS NOT NULL AND wr.G1 != 'ND') THEN 1 ELSE 0 END)
        FROM Informants i
        LEFT JOIN LexicalItems li ON i.InformantID = li.InformantID
        LEFT JOIN SpokenItems  sp ON i.InformantID = sp.InformantID
        LEFT JOIN WrittenItems wr ON i.InformantID = wr.InformantID
        """
    ).fetchone()

    # ── Per-variety breakdown with lexical / grammar sub-counts ───────────────
    variety_rows = cur.execute(
        """
        SELECT
            i.Variety_Type,
            i.MainVariety,
            COUNT(*) AS total,
            SUM(CASE WHEN li.aDropInTheOcean IS NOT NULL
                          AND li.aDropInTheOcean != 'ND' THEN 1 ELSE 0 END) AS has_lexical,
            SUM(CASE WHEN (sp.A1 IS NOT NULL AND sp.A1 != 'ND')
                         OR  (wr.G1 IS NOT NULL AND wr.G1 != 'ND') THEN 1 ELSE 0 END) AS has_grammar
        FROM Informants i
        LEFT JOIN LexicalItems li ON i.InformantID = li.InformantID
        LEFT JOIN SpokenItems  sp ON i.InformantID = sp.InformantID
        LEFT JOIN WrittenItems wr ON i.InformantID = wr.InformantID
        GROUP BY i.Variety_Type, i.MainVariety
        """
    ).fetchall()

    con.close()

    # Group rows by Variety_Type and sort within each type by total desc
    _type_data: dict[str, list] = defaultdict(list)
    for vtype, variety, total, has_lex, has_gram in variety_rows:
        _type_data[vtype].append((variety, total, has_lex, has_gram))

    varieties_by_type: dict[str, tuple] = {}
    for vtype in sorted(_type_data.keys(), key=_order_key):
        rows = sorted(_type_data[vtype], key=lambda r: r[1], reverse=True)
        n_tot  = sum(r[1] for r in rows)
        n_lex  = sum(r[2] for r in rows)
        n_gram = sum(r[3] for r in rows)
        nv     = sum(1 for r in rows if r[0])  # non-empty variety names
        varieties_by_type[vtype] = (n_tot, n_lex, n_gram, nv, rows)

    # ── Build output ──────────────────────────────────────────────────────────
    W = 70  # line width
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def sep(char: str = "─") -> str:
        return char * W

    lines: list[str] = []
    lines += [
        sep("═"),
        "BSLVC  –  DATABASE OVERVIEW",
        sep("═"),
        f"Generated  : {now}",
        f"Database   : {db_path.name}",
        "",
    ]

    # Database version
    lines += [
        "DATABASE VERSION",
        sep(),
        f"  Version            : {version}",
        f"  Created            : {created_ts}",
    ]
    if notes:
        lines.append(f"  Notes              : {notes}")
    lines.append("")

    # Participant summary
    lines += [
        "PARTICIPANTS",
        sep(),
        f"  Total participants : {total_informants:,}",
        f"  With lexical data  : {n_with_lexical:,}",
        f"  With grammar data  : {n_with_grammar:,}",
        f"  Main varieties     : {n_varieties}",
        f"  Data timespan      : {year_min}–{year_max}",
        "",
    ]

    # Survey items
    lines += [
        "SURVEY ITEMS",
        sep(),
        f"  Lexical items      : {n_lexical_items}",
        f"  Grammar items      : {n_grammar_total}"
        f"  (spoken: {n_grammar_spoken}, written: {n_grammar_written})",
        "",
    ]

    # Variety breakdown
    lines += [
        "VARIETY BREAKDOWN",
        sep(),
    ]

    col_w = 34  # width of the variety name column
    c_tot, c_lex, c_grm = 7, 8, 8  # right-align widths for numeric columns
    hdr = f"  {'Variety':<{col_w}} {'Total':>{c_tot}} {'Lexical':>{c_lex}} {'Grammar':>{c_grm}}"
    for vtype, (n_tot, n_lex, n_grm, nv, rows) in varieties_by_type.items():
        label = VARIETY_TYPE_LABELS.get(vtype, vtype if vtype else "Unclassified")
        lines += [
            "",
            f"  {label}",
            f"  Total: {n_tot:,}   |   Lexical: {n_lex:,}   |   Grammar: {n_grm:,}   |   Varieties: {nv}",
            "  " + "·" * (W - 2),
            hdr,
            "  " + "·" * (W - 2),
        ]
        for variety, total, has_lex, has_gram in rows:
            variety_str = variety if variety else "(unknown)"
            lines.append(
                f"  {variety_str:<{col_w}} {total:>{c_tot},} {has_lex:>{c_lex},} {has_gram:>{c_grm},}"
            )

    lines += ["", sep("═"), ""]

    out.write_text("\n".join(lines), encoding="utf-8")
    print(f"Overview written to: {out}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate a plain-text overview of the BSLVC SQLite database."
    )
    parser.add_argument(
        "db_path",
        nargs="?",
        default="BSLVC_sqlite.db",
        help="Path to the SQLite database file (default: BSLVC_sqlite.db)",
    )
    parser.add_argument(
        "--output",
        "-o",
        default=None,
        metavar="FILE",
        help=(
            "Output file path "
            "(default: BSLVC_overview.txt placed next to the database file)"
        ),
    )
    args = parser.parse_args()
    generate_overview(args.db_path, args.output)


if __name__ == "__main__":
    main()
