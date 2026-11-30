#!/usr/bin/env python3
"""Generate publication-grade, dependency-free SVG scorecard charts for ironoak-sast-bench."""

import json
import math
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHARTS_DIR = ROOT / "charts"
CHARTS_DIR.mkdir(parents=True, exist_ok=True)

PALETTE = {
    "bg": "#ffffff",
    "panel": "#f8fafc",
    "border": "#e2e8f0",
    "grid": "#e2e8f0",
    "text": "#0f172a",
    "muted": "#475569",
    "subtle": "#64748b",
    "teal": "#0f766e",
    "sky": "#0284c7",
    "amber": "#d97706",
    "rose": "#e11d48",
    "slate": "#64748b",
    "emerald": "#059669",
    "violet": "#7c3aed",
    "indigo": "#4f46e5",
}

FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace"


def svg_header(w: int, h: int, title: str, subtitle: str) -> list[str]:
    return [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{escape(title)}">',
        f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="12" fill="{PALETTE["bg"]}" stroke="{PALETTE["border"]}"/>',
        f'<text x="28" y="34" font-family="{FONT}" font-size="17.5" font-weight="700" fill="{PALETTE["text"]}">{escape(title)}</text>',
        f'<text x="28" y="54" font-family="{FONT}" font-size="12" fill="{PALETTE["muted"]}">{escape(subtitle)}</text>',
    ]


def svg_footer(parts: list[str], w: int, h: int, footnote: str) -> str:
    parts.append(f'<line x1="28" y1="{h - 34}" x2="{w - 28}" y2="{h - 34}" stroke="{PALETTE["border"]}"/>')
    parts.append(f'<text x="28" y="{h - 15}" font-family="{FONT}" font-size="10.5" fill="{PALETTE["subtle"]}">{escape(footnote)}</text>')
    parts.append(f'<text x="{w - 28}" y="{h - 15}" text-anchor="end" font-family="{MONO}" font-size="10.5" fill="{PALETTE["subtle"]}">ironoak-sec/ironoak-sast-bench</text>')
    parts.append("</svg>\n")
    return "\n".join(parts)


def chart_owasp_roc_quadrant(tools: dict[str, dict]) -> None:
    """Multi-tool OWASP-style TPR vs FPR quadrant plot + live leaderboard card."""
    w, h = 1040, 560
    parts = svg_header(
        w,
        h,
        "Multi-Tool SAST Accuracy Quadrant (True Positive Rate vs. False Positive Rate)",
        "Upper-left corner (FPR 0%, TPR 100%) is ideal · Strict CWE-aware SARIF 2.1.0 scoring across each tool's supported scope",
    )

    # Legend row
    ly = 78
    legend_items = [
        ("Batou (default)", PALETTE["teal"], "circle"),
        ("Batou (--with-regex)", PALETTE["emerald"], "diamond"),
        ("Semgrep OSS", PALETTE["amber"], "circle"),
        ("CodeQL 2.27", PALETTE["violet"], "diamond"),
        ("Bandit (Py)", PALETTE["sky"], "square"),
        ("Gosec (Go)", PALETTE["rose"], "square"),
    ]
    lx = 28
    for lbl, col, shape in legend_items:
        if shape == "circle":
            parts.append(f'<circle cx="{lx + 6}" cy="{ly - 4}" r="5.5" fill="{col}"/>')
        elif shape == "diamond":
            parts.append(f'<polygon points="{lx + 6},{ly - 10} {lx + 12},{ly - 4} {lx + 6},{ly + 2} {lx},{ly - 4}" fill="{col}"/>')
        else:
            parts.append(f'<rect x="{lx + 1}" y="{ly - 9}" width="10" height="10" rx="2" fill="{col}"/>')
        parts.append(f'<text x="{lx + 17}" y="{ly}" font-family="{FONT}" font-size="11.5" font-weight="600" fill="{PALETTE["text"]}">{escape(lbl)}</text>')
        lx += 16 + len(lbl) * 6.8 + 18

    px, py, pw, ph = 82, 108, 430, 368
    parts.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="6" fill="{PALETTE["panel"]}"/>')

    # Target ideal zone in upper-left (FPR <= 15%, TPR >= 80%)
    parts.append(f'<rect x="{px}" y="{py}" width="{pw * 0.15:.1f}" height="{ph * 0.20:.1f}" rx="4" fill="#ccfbf1" opacity="0.55" stroke="#0f766e" stroke-dasharray="4 3" stroke-width="1.4"/>')
    parts.append(f'<text x="{px + pw * 0.075:.1f}" y="{py + ph * 0.20 - 8:.1f}" text-anchor="middle" font-family="{FONT}" font-size="9.5" font-weight="700" fill="#115e59">IDEAL</text>')

    for pct in range(0, 101, 20):
        gx = px + (pct / 100.0) * pw
        gy = py + ph - (pct / 100.0) * ph
        parts.append(f'<line x1="{gx:.1f}" y1="{py}" x2="{gx:.1f}" y2="{py + ph}" stroke="{PALETTE["grid"]}"/>')
        parts.append(f'<line x1="{px}" y1="{gy:.1f}" x2="{px + pw}" y2="{gy:.1f}" stroke="{PALETTE["grid"]}"/>')
        parts.append(f'<text x="{gx:.1f}" y="{py + ph + 18}" text-anchor="middle" font-family="{MONO}" font-size="10.5" fill="{PALETTE["subtle"]}">{pct}%</text>')
        parts.append(f'<text x="{px - 10}" y="{gy + 4:.1f}" text-anchor="end" font-family="{MONO}" font-size="10.5" fill="{PALETTE["subtle"]}">{pct}%</text>')

    parts.append(f'<text x="{px + pw / 2:.1f}" y="{py + ph + 38}" text-anchor="middle" font-family="{FONT}" font-size="11.5" font-weight="600" fill="{PALETTE["muted"]}">False Positive Rate (FPR — lower is better)</text>')
    parts.append(f'<text x="22" y="{py + ph / 2:.1f}" transform="rotate(-90 22 {py + ph / 2:.1f})" text-anchor="middle" font-family="{FONT}" font-size="11.5" font-weight="600" fill="{PALETTE["muted"]}">True Positive Rate (TPR / Recall)</text>')

    # Diagonal J = 0
    parts.append(f'<line x1="{px}" y1="{py + ph}" x2="{px + pw}" y2="{py}" stroke="#94a3b8" stroke-dasharray="6 4" stroke-width="1.5"/>')
    parts.append(f'<text x="{px + pw - 96}" y="{py + 104}" transform="rotate(-40 {px + pw - 96} {py + 104})" font-family="{MONO}" font-size="10" fill="{PALETTE["subtle"]}">Guessing (J = 0%)</text>')

    # Plot points (overall strict for each tool)
    plot_specs = [
        ("batou_with_regex", "Batou (--with-regex)*", PALETTE["emerald"], "diamond", 10, 4),
        ("batou_default", "Batou (default)*", PALETTE["teal"], "circle", 10, 4),
        ("gosec_go", "Gosec (Go)", PALETTE["rose"], "square", 10, 4),
        ("bandit_python", "Bandit (Py)", PALETTE["sky"], "square", 10, 4),
        ("semgrep_security_audit", "Semgrep (sec-audit)", PALETTE["amber"], "circle", 10, -8),
        ("codeql_js_ts", "CodeQL (JS/TS)", PALETTE["violet"], "diamond", 10, 12),
        ("codeql_python", "CodeQL (Py)", PALETTE["violet"], "diamond", 10, 14),
    ]
    for key, label, col, shape, dx, dy in plot_specs:
        m = tools[key]["overall"]["strict"]
        x = px + m["fpr"] * pw
        y = py + ph - m["tpr"] * ph
        if shape == "circle":
            parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="{col}" stroke="#ffffff" stroke-width="1.5"/>')
        elif shape == "diamond":
            parts.append(f'<polygon points="{x:.1f},{y - 6.5:.1f} {x + 6.5:.1f},{y:.1f} {x:.1f},{y + 6.5:.1f} {x - 6.5:.1f},{y:.1f}" fill="{col}" stroke="#ffffff" stroke-width="1.4"/>')
        else:
            parts.append(f'<rect x="{x - 5.5:.1f}" y="{y - 5.5:.1f}" width="11" height="11" rx="2" fill="{col}" stroke="#ffffff" stroke-width="1.4"/>')
        parts.append(f'<text x="{x + dx:.1f}" y="{y + dy:.1f}" font-family="{FONT}" font-size="10.2" font-weight="700" fill="{PALETTE["text"]}">{escape(label)}</text>')

    # Right-hand Multi-Tool Leaderboard Table Card
    cx, cy, cw, ch = 540, 108, 472, 368
    parts.append(f'<rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="8" fill="{PALETTE["panel"]}" stroke="{PALETTE["border"]}"/>')
    parts.append(f'<text x="{cx + 16}" y="{cy + 26}" font-family="{FONT}" font-size="13" font-weight="700" fill="{PALETTE["text"]}">Baseline Leaderboard (Strict CWE Scoring)</text>')
    parts.append(f'<line x1="{cx + 16}" y1="{cy + 36}" x2="{cx + cw - 16}" y2="{cy + 36}" stroke="{PALETTE["border"]}"/>')

    for htxt, hx, anc in [
        ("Tool (Scope)", cx + 16, "start"),
        ("Time", cx + 278, "end"),
        ("Overall J", cx + 366, "end"),
        ("Unseen J", cx + 456, "end"),
    ]:
        parts.append(f'<text x="{hx}" y="{cy + 54}" text-anchor="{anc}" font-family="{FONT}" font-size="10.2" font-weight="700" fill="{PALETTE["subtle"]}">{htxt}</text>')

    table_rows = [
        ("Batou (--with-regex)*", "2,362", "batou_with_regex", PALETTE["emerald"]),
        ("Batou (default)*", "2,362", "batou_default", PALETTE["teal"]),
        ("Semgrep (sec-audit)", "2,362", "semgrep_security_audit", PALETTE["amber"]),
        ("Semgrep (p/default)", "2,362", "semgrep_default", PALETTE["amber"]),
        ("Gosec 2.30 (Go)", "198", "gosec_go", PALETTE["rose"]),
        ("Bandit 1.9 (Python)", "1,268", "bandit_python", PALETTE["sky"]),
        ("CodeQL 2.27 (JS/TS)", "204", "codeql_js_ts", PALETTE["violet"]),
        ("CodeQL 2.27 (Python)", "1,268", "codeql_python", PALETTE["violet"]),
    ]
    for idx, (lbl, scope, key, col) in enumerate(table_rows):
        ry = cy + 78 + idx * 32
        if idx % 2 == 1:
            parts.append(f'<rect x="{cx + 8}" y="{ry - 14}" width="{cw - 16}" height="26" rx="4" fill="#f1f5f9" opacity="0.7"/>')
        rep = tools[key]
        ov_j = rep["overall"]["strict"]["youden"] * 100.0
        ch_j = rep["by_track"]["ironoak_challenge"]["strict"]["youden"] * 100.0
        secs = rep["performance"]["elapsed_sec"]
        parts.append(f'<circle cx="{cx + 22}" cy="{ry - 2}" r="4" fill="{col}"/>')
        parts.append(f'<text x="{cx + 32}" y="{ry + 2}" font-family="{FONT}" font-size="11" font-weight="600" fill="{PALETTE["text"]}">{escape(lbl)}</text>')
        parts.append(f'<text x="{cx + 278}" y="{ry + 2}" text-anchor="end" font-family="{MONO}" font-size="10.5" fill="{PALETTE["muted"]}">{secs:.2f}s</text>')
        parts.append(f'<text x="{cx + 366}" y="{ry + 2}" text-anchor="end" font-family="{MONO}" font-size="10.8" font-weight="700" fill="{col}">{ov_j:+5.1f}%</text>')
        parts.append(f'<text x="{cx + 456}" y="{ry + 2}" text-anchor="end" font-family="{MONO}" font-size="10.8" font-weight="700" fill="{PALETTE["text"]}">{ch_j:+5.1f}%</text>')

    parts.append(f'<line x1="{cx + 16}" y1="{cy + 332}" x2="{cx + cw - 16}" y2="{cy + 332}" stroke="{PALETTE["border"]}"/>')
    parts.append(f'<text x="{cx + 16}" y="{cy + 350}" font-family="{FONT}" font-size="10" fill="{PALETTE["subtle"]}">*Batou overall includes its own testdata; "Unseen J" is held-out ironoak_challenge (42 cases).</text>')

    footnote = "Youden J = TPR - FPR · No existing tool exceeds +50% Youden on the held-out ironoak_challenge suite · Evaluated via SARIF 2.1.0"
    (CHARTS_DIR / "owasp_roc_quadrant.svg").write_text(svg_footer(parts, w, h, footnote))


def chart_challenge_comparison(tools: dict[str, dict]) -> None:
    """Multi-tool comparison on the unseen ironoak_challenge tiers (Youden J %)."""
    tiers = [
        ("cross_file_wrapper", "3-File Cross-Module\nWrappers (12)"),
        ("secondary_parse_sink", "Secondary-Parse\nUnknown Wrappers (10)"),
        ("bitmask_sanitizer", "Bitmask Sanitizer\nTraps (8)"),
        ("cfg_allowlist_guard", "CFG Allowlist\nGuards (6)"),
        ("polyglot_infra_cli", "Polyglot CLI / HCL /\nC# (6)"),
    ]
    series = [
        ("Semgrep p/default (all)", "semgrep_default", PALETTE["amber"]),
        ("Batou default (all)", "batou_default", PALETTE["teal"]),
        ("Batou --with-regex (all)", "batou_with_regex", PALETTE["emerald"]),
        ("CodeQL 2.27 (Python)", "codeql_python", PALETTE["violet"]),
        ("Gosec 2.30 (Go)", "gosec_go", PALETTE["rose"]),
    ]

    w = 1040
    h = 470
    left = 68
    right = 32
    top = 116
    bottom = 96
    plot_w = w - left - right
    plot_h = h - top - bottom

    parts = svg_header(
        w,
        h,
        "Held-Out Challenge Suite Breakdown Across 5 SAST Tools (Youden's Index J)",
        "Strict CWE Youden J = TPR - FPR on unseen ironoak_challenge tiers · Exposes shared blind spots across all existing tools",
    )

    # Legend row
    ly = 78
    lx = 28
    for lbl, _, col in series:
        parts.append(f'<rect x="{lx}" y="{ly - 9}" width="11" height="11" rx="2" fill="{col}"/>')
        parts.append(f'<text x="{lx + 16}" y="{ly + 1}" font-family="{FONT}" font-size="11.3" font-weight="600" fill="{PALETTE["text"]}">{escape(lbl)}</text>')
        lx += 16 + len(lbl) * 6.5 + 18

    parts.append(f'<rect x="{left}" y="{top}" width="{plot_w}" height="{plot_h}" rx="6" fill="{PALETTE["panel"]}"/>')

    for pct in range(0, 101, 20):
        y = top + plot_h - (pct / 100.0) * plot_h
        parts.append(f'<line x1="{left}" y1="{y:.1f}" x2="{left + plot_w}" y2="{y:.1f}" stroke="{PALETTE["grid"]}"/>')
        parts.append(f'<text x="{left - 10}" y="{y + 4:.1f}" text-anchor="end" font-family="{MONO}" font-size="10.5" fill="{PALETTE["subtle"]}">{pct}%</text>')

    slot = plot_w / len(tiers)
    n_ser = len(series)
    bw = (slot * 0.72) / n_ser

    for t_idx, (tkey, tlabel) in enumerate(tiers):
        gx = left + t_idx * slot + slot * 0.14
        for s_idx, (_, skey, col) in enumerate(series):
            tmap = tools[skey]["by_tier"]
            bx = gx + s_idx * (bw + 2.5)
            if tkey not in tmap:
                # Not applicable to this single-language tool
                parts.append(f'<text x="{bx + bw / 2:.1f}" y="{top + plot_h - 6}" text-anchor="middle" font-family="{MONO}" font-size="8.5" fill="#94a3b8">n/a</text>')
                continue
            j_val = max(0.0, tmap[tkey]["strict"]["youden"] * 100.0)
            bh = (j_val / 100.0) * plot_h
            by = top + plot_h - bh
            parts.append(f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bw:.1f}" height="{max(bh, 2.0):.1f}" rx="2.5" fill="{col}"/>')
            parts.append(f'<text x="{bx + bw / 2:.1f}" y="{by - 5:.1f}" text-anchor="middle" font-family="{MONO}" font-size="9" font-weight="700" fill="{col}">{j_val:.0f}%</text>')

        cx = left + (t_idx + 0.5) * slot
        l1, l2 = tlabel.split("\n")
        parts.append(f'<text x="{cx:.1f}" y="{top + plot_h + 20}" text-anchor="middle" font-family="{FONT}" font-size="11.5" font-weight="700" fill="{PALETTE["text"]}">{escape(l1)}</text>')
        parts.append(f'<text x="{cx:.1f}" y="{top + plot_h + 35}" text-anchor="middle" font-family="{FONT}" font-size="10.2" fill="{PALETTE["subtle"]}">{escape(l2)}</text>')

    footnote = "CodeQL (Py) gets 100% on 3-file wrappers & sanitizers but 0% on unknown wrappers & CFG guards; all tools struggle on unseen tiers"
    (CHARTS_DIR / "semgrep_challenge_gaps.svg").write_text(svg_footer(parts, w, h, footnote))


def chart_corpus_overview(sg_def: dict) -> None:
    """Stacked bar overview of all 12 benchmark languages (Vulnerable vs Safe cases)."""
    langs = sorted(
        sg_def["by_language"].items(),
        key=lambda kv: kv[1]["strict"]["cases"],
        reverse=True,
    )
    w = 980
    top = 114
    row_h = 30
    bottom = 52
    h = top + len(langs) * row_h + bottom
    left = 124
    right = 150
    plot_w = w - left - right
    max_n = max(v["strict"]["cases"] for _, v in langs)
    axis_max = math.ceil((max_n + 100) / 200.0) * 200.0

    parts = svg_header(
        w,
        h,
        "ironoak-sast-bench Ground-Truth Corpus Coverage (2,362 Labeled Cases · 12 Languages)",
        "Balanced true-positive (vulnerable) and negative-control (safe) test cases across OWASP, Batou, and Ironoak Challenge tracks",
    )

    ly = 78
    parts.append(f'<rect x="28" y="{ly - 9}" width="14" height="10" rx="2.5" fill="{PALETTE["rose"]}" opacity="0.88"/>')
    parts.append(f'<text x="48" y="{ly}" font-family="{FONT}" font-size="12" font-weight="600" fill="{PALETTE["text"]}">Vulnerable (TP targets: 1,018)</text>')
    parts.append(f'<rect x="276" y="{ly - 9}" width="14" height="10" rx="2.5" fill="{PALETTE["teal"]}" opacity="0.85"/>')
    parts.append(f'<text x="296" y="{ly}" font-family="{FONT}" font-size="12" font-weight="600" fill="{PALETTE["text"]}">Safe / Patched Controls (TN targets: 1,344)</text>')

    parts.append(f'<rect x="{left}" y="{top - 6}" width="{plot_w}" height="{len(langs) * row_h + 6}" rx="6" fill="{PALETTE["panel"]}"/>')
    for tick in range(0, int(axis_max) + 1, 200):
        x = left + (tick / axis_max) * plot_w
        parts.append(f'<line x1="{x:.1f}" y1="{top - 6}" x2="{x:.1f}" y2="{top + len(langs) * row_h}" stroke="{PALETTE["grid"]}"/>')
        parts.append(f'<text x="{x:.1f}" y="{top - 12}" text-anchor="middle" font-family="{MONO}" font-size="10.5" fill="{PALETTE["subtle"]}">{tick}</text>')

    for idx, (lang, vals) in enumerate(langs):
        y = top + idx * row_h
        s = vals["strict"]
        vuln = s["tp"] + s["fn"]
        safe = s["tn"] + s["fp"]
        tot = vuln + safe
        vw = (vuln / axis_max) * plot_w
        sw = (safe / axis_max) * plot_w

        if idx % 2 == 1:
            parts.append(f'<rect x="{left}" y="{y}" width="{plot_w}" height="{row_h}" fill="#f1f5f9" opacity="0.55"/>')

        parts.append(f'<text x="{left - 12}" y="{y + 19}" text-anchor="end" font-family="{FONT}" font-size="12" font-weight="700" fill="{PALETTE["text"]}">{escape(lang)}</text>')
        parts.append(f'<rect x="{left}" y="{y + 7}" width="{max(vw, 2.0):.1f}" height="15" rx="2.5" fill="{PALETTE["rose"]}" opacity="0.88"/>')
        parts.append(f'<rect x="{left + max(vw, 2.0):.1f}" y="{y + 7}" width="{max(sw, 2.0):.1f}" height="15" rx="2.5" fill="{PALETTE["teal"]}" opacity="0.85"/>')
        parts.append(f'<text x="{left + max(vw, 2.0) + max(sw, 2.0) + 8:.1f}" y="{y + 19}" font-family="{MONO}" font-size="10.5" font-weight="600" fill="{PALETTE["muted"]}">{tot} ({vuln}V / {safe}S)</text>')

    footnote = "1,132 in-repo MIT cases (Ironoak Challenge + Batou) + 1,230 OWASP BenchmarkPython (+2,740 OWASP Java optional via --owasp-java)"
    (CHARTS_DIR / "corpus_overview.svg").write_text(svg_footer(parts, w, h, footnote))


def main() -> None:
    keys = [
        "semgrep_default",
        "semgrep_security_audit",
        "batou_default",
        "batou_with_regex",
        "codeql_python",
        "codeql_js_ts",
        "bandit_python",
        "gosec_go",
    ]
    tools = {k: json.loads((ROOT / "results" / f"{k}.json").read_text()) for k in keys}
    chart_owasp_roc_quadrant(tools)
    chart_challenge_comparison(tools)
    chart_corpus_overview(tools["semgrep_default"])
    print("Generated 3 multi-tool SAST leaderboard SVG charts in", CHARTS_DIR)


if __name__ == "__main__":
    main()
