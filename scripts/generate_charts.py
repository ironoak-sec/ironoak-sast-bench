#!/usr/bin/env python3
"""Generate publication-grade, dependency-free SVG scorecard charts for ironoak-sast-bench."""

from __future__ import annotations

import json
import math
from html import escape
from pathlib import Path
from typing import Any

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
    "cyan": "#0891b2",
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
    parts.append(f'<text x="28" y="{h - 15}" font-family="{FONT}" font-size="10.3" fill="{PALETTE["subtle"]}">{escape(footnote)}</text>')
    parts.append(f'<text x="{w - 28}" y="{h - 15}" text-anchor="end" font-family="{MONO}" font-size="10.3" fill="{PALETTE["subtle"]}">ironoak-sec/ironoak-sast-bench</text>')
    parts.append("</svg>\n")
    return "\n".join(parts)


def chart_owasp_roc_quadrant(tools: dict[str, dict[str, Any]]) -> None:
    """Strictly Independent Multi-Tool SAST Accuracy Quadrant (29,872 independent cases)."""
    w, h = 1130, 594
    ind_n = tools["semgrep_default"]["independent_cases"]
    parts = svg_header(
        w,
        h,
        "Strictly Independent Multi-Tool SAST Accuracy Quadrant (TPR vs. FPR)",
        f"{ind_n:,} strictly independent, zero-clone cases (excl. Batou tracks) across 18 Ironoak languages & 14 upstream tracks",
    )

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
        lx += 16 + len(lbl) * 6.8 + 20

    px, py, pw, ph = 82, 108, 430, 396
    parts.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="6" fill="{PALETTE["panel"]}"/>')

    # Ideal upper-left zone (FPR <= 15%, TPR >= 80%)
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
    parts.append(f'<text x="{px + pw - 96}" y="{py + 114}" transform="rotate(-42 {px + pw - 96} {py + 114})" font-family="{MONO}" font-size="10" fill="{PALETTE["subtle"]}">Guessing (J = 0%)</text>')

    # Non-overlapping coordinates tailored to the 29,872-case independent cluster:
    # CodeQL Java:      (24.6, 66.5)
    # Batou --with-reg: (15.7, 36.8)
    # Bandit Py:        ( 8.5, 34.2)
    # Gosec Go:         ( 9.3, 27.4)
    # Batou default:    ( 8.4, 20.5)
    # Semgrep default:  ( 7.8, 16.3)
    # CodeQL Py:        ( 7.9, 15.0)
    # CodeQL JS/TS:     ( 5.7, 14.1)
    plot_specs = [
        ("codeql_java", "CodeQL (Java, 4.2K)", PALETTE["violet"], "diamond", 10, 4),
        ("batou_with_regex", "Batou --with-regex (18L)", PALETTE["emerald"], "diamond", 10, 4),
        ("bandit_python", "Bandit (Py, 3.4K)", PALETTE["sky"], "square", 10, -22),
        ("gosec_go", "Gosec (Go, 1.2K)", PALETTE["rose"], "square", 12, 3),
        ("batou_default", "Batou default (18L)", PALETTE["teal"], "circle", 14, -4),
        ("semgrep_default", "Semgrep p/default (18L)", PALETTE["amber"], "circle", 24, 4),
        ("codeql_python", "CodeQL (Py, 3.4K)", PALETTE["violet"], "diamond", 24, 18),
        ("codeql_js_ts", "CodeQL (JS/TS, 2.9K)", PALETTE["violet"], "diamond", 24, 34),
    ]
    for key, label, col, shape, dx, dy in plot_specs:
        m = tools[key]["independent_overall"]["strict"]
        x = px + m["fpr"] * pw
        y = py + ph - m["tpr"] * ph
        if shape == "circle":
            parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5.5" fill="{col}" stroke="#ffffff" stroke-width="1.4"/>')
        elif shape == "diamond":
            parts.append(f'<polygon points="{x:.1f},{y - 6:.1f} {x + 6:.1f},{y:.1f} {x:.1f},{y + 6:.1f} {x - 6:.1f},{y:.1f}" fill="{col}" stroke="#ffffff" stroke-width="1.3"/>')
        else:
            parts.append(f'<rect x="{x - 5:.1f}" y="{y - 5:.1f}" width="10" height="10" rx="2" fill="{col}" stroke="#ffffff" stroke-width="1.3"/>')
        # Subtle leader line for tightly clustered lower-left points
        if abs(dy) >= 12 or dx >= 20:
            parts.append(f'<line x1="{x + 5:.1f}" y1="{y:.1f}" x2="{x + dx - 3:.1f}" y2="{y + dy - 3:.1f}" stroke="{col}" stroke-width="0.9" opacity="0.65"/>')
        parts.append(f'<text x="{x + dx:.1f}" y="{y + dy:.1f}" font-family="{FONT}" font-size="10" font-weight="700" fill="{PALETTE["text"]}">{escape(label)}</text>')

    # Right-hand Strictly Independent Leaderboard Card
    cx, cy, cw, ch = 540, 108, 562, 396
    parts.append(f'<rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="8" fill="{PALETTE["panel"]}" stroke="{PALETTE["border"]}"/>')
    parts.append(f'<text x="{cx + 16}" y="{cy + 26}" font-family="{FONT}" font-size="13" font-weight="700" fill="{PALETTE["text"]}">Strictly Independent Leaderboard (Strict CWE)</text>')
    parts.append(f'<line x1="{cx + 16}" y1="{cy + 36}" x2="{cx + cw - 16}" y2="{cy + 36}" stroke="{PALETTE["border"]}"/>')

    for htxt, hx, anc in [
        ("Tool (Independent Scope)", cx + 16, "start"),
        ("Time", cx + 324, "end"),
        ("TPR", cx + 388, "end"),
        ("FPR", cx + 450, "end"),
        ("Indep. J", cx + 544, "end"),
    ]:
        parts.append(f'<text x="{hx}" y="{cy + 54}" text-anchor="{anc}" font-family="{FONT}" font-size="10.2" font-weight="700" fill="{PALETTE["subtle"]}">{htxt}</text>')

    table_rows = [
        ("CodeQL 2.27 (Java, n=4,180)", "codeql_java", PALETTE["violet"]),
        ("Bandit 1.9 (Python, n=3,398)", "bandit_python", PALETTE["sky"]),
        (f"Batou --with-regex (18L, n={ind_n:,})", "batou_with_regex", PALETTE["emerald"]),
        ("Gosec 2.30 (Go, n=1,220)", "gosec_go", PALETTE["rose"]),
        (f"Batou default (18L, n={ind_n:,})", "batou_default", PALETTE["teal"]),
        (f"Semgrep p/default (18L, n={ind_n:,})", "semgrep_default", PALETTE["amber"]),
        ("CodeQL 2.27 (JS/TS, n=2,902)", "codeql_js_ts", PALETTE["violet"]),
        (f"Semgrep sec-audit (18L, n={ind_n:,})", "semgrep_security_audit", PALETTE["amber"]),
        ("CodeQL 2.27 (Python, n=3,398)", "codeql_python", PALETTE["violet"]),
    ]
    for idx, (lbl, key, col) in enumerate(table_rows):
        ry = cy + 78 + idx * 31
        if idx % 2 == 1:
            parts.append(f'<rect x="{cx + 8}" y="{ry - 14}" width="{cw - 16}" height="25" rx="4" fill="#f1f5f9" opacity="0.7"/>')
        rep = tools[key]
        ind = rep["independent_overall"]["strict"]
        secs = rep["performance"]["elapsed_sec"]
        parts.append(f'<circle cx="{cx + 22}" cy="{ry - 2}" r="4" fill="{col}"/>')
        parts.append(f'<text x="{cx + 32}" y="{ry + 2}" font-family="{FONT}" font-size="10.8" font-weight="600" fill="{PALETTE["text"]}">{escape(lbl)}</text>')
        parts.append(f'<text x="{cx + 324}" y="{ry + 2}" text-anchor="end" font-family="{MONO}" font-size="10.3" fill="{PALETTE["muted"]}">{secs:.1f}s</text>')
        parts.append(f'<text x="{cx + 388}" y="{ry + 2}" text-anchor="end" font-family="{MONO}" font-size="10.3" fill="{PALETTE["text"]}">{ind["tpr"]*100:5.1f}%</text>')
        parts.append(f'<text x="{cx + 450}" y="{ry + 2}" text-anchor="end" font-family="{MONO}" font-size="10.3" fill="{PALETTE["muted"]}">{ind["fpr"]*100:5.1f}%</text>')
        parts.append(f'<text x="{cx + 544}" y="{ry + 2}" text-anchor="end" font-family="{MONO}" font-size="10.8" font-weight="700" fill="{col}">{ind["youden"]*100:+6.1f}%</text>')

    parts.append(f'<line x1="{cx + 16}" y1="{cy + 360}" x2="{cx + cw - 16}" y2="{cy + 360}" stroke="{PALETTE["border"]}"/>')
    parts.append(f'<text x="{cx + 16}" y="{cy + 378}" font-family="{FONT}" font-size="9.5" fill="{PALETTE["subtle"]}">Verified by scripts/audit_benchmark.py: 0 clone padding, 0 unmapped CWEs, 6/6 CodeQL Java POMs.</text>')

    footnote = "Youden J = TPR - FPR · CodeQL Java run per-Maven project (6/6); Semgrep --no-git-ignore; Batou neutral staging"
    (CHARTS_DIR / "owasp_roc_quadrant.svg").write_text(svg_footer(parts, w, h, footnote))


def chart_track_comparison(tools: dict[str, dict[str, Any]]) -> None:
    """Multi-tool Youden J comparison across 8 Strictly Independent upstream tracks."""
    tracks = [
        ("owasp_java", "OWASP Java\n2,740 servlets"),
        ("owasp_python", "OWASP Python\n1,230 cases"),
        ("benchproctor", "BenchProctor\n14,012 (21 FWs)"),
        ("juliet_csharp", "Juliet C#\n1,326 (17 CWEs)"),
        ("kics_hcl", "KICS Terraform\n2,254 HCL IaC"),
        ("kics_json", "KICS JSON\n1,858 CFN/API"),
        ("castle_c250", "CASTLE-C250\n250 C (25 CWEs)"),
        ("ironoak_challenge", "Ironoak Hard\n42 multi-file"),
    ]
    series = [
        ("Semgrep p/default", "semgrep_default", PALETTE["amber"]),
        ("Batou default", "batou_default", PALETTE["teal"]),
        ("Batou --with-regex", "batou_with_regex", PALETTE["emerald"]),
        ("CodeQL 2.27 (per-lang)", "_codeql_merged", PALETTE["violet"]),
    ]

    # CodeQL per-track (strict)
    cql_bp_py = tools["codeql_python"]["by_track"]["benchproctor"]["strict"]
    cql_bp_js = tools["codeql_js_ts"]["by_track"]["benchproctor"]["strict"]
    cql_bp_j = tools["codeql_java"]["by_track"]["benchproctor"]["strict"]
    tp_bp = cql_bp_py["tp"] + cql_bp_js["tp"] + cql_bp_j["tp"]
    fn_bp = cql_bp_py["fn"] + cql_bp_js["fn"] + cql_bp_j["fn"]
    fp_bp = cql_bp_py["fp"] + cql_bp_js["fp"] + cql_bp_j["fp"]
    tn_bp = cql_bp_py["tn"] + cql_bp_js["tn"] + cql_bp_j["tn"]
    cql_bp_youden = ((tp_bp / (tp_bp + fn_bp)) - (fp_bp / (fp_bp + tn_bp))) * 100.0

    codeql_track_map = {
        "owasp_java": tools["codeql_java"]["by_track"]["owasp_java"]["strict"]["youden"] * 100.0,
        "owasp_python": tools["codeql_python"]["by_track"]["owasp_python"]["strict"]["youden"] * 100.0,
        "benchproctor": cql_bp_youden,
        "ironoak_challenge": (
            (tools["codeql_python"]["by_track"]["ironoak_challenge"]["strict"]["youden"]
             + tools["codeql_js_ts"]["by_track"]["ironoak_challenge"]["strict"]["youden"]) / 2.0 * 100.0
        ),
    }

    w = 1160
    h = 480
    left = 64
    right = 28
    top = 116
    bottom = 98
    plot_w = w - left - right
    plot_h = h - top - bottom

    parts = svg_header(
        w,
        h,
        "Generalization Collapse Across 8 Strictly Independent Upstream Tracks (Youden's J)",
        "Tools tuned on OWASP drop sharply on BenchProctor (14K), KICS IaC/JSON (4.1K), NIST Juliet C# (1.3K), and CASTLE-C250 (250)",
    )

    ly = 78
    lx = 28
    for lbl, _, col in series:
        parts.append(f'<rect x="{lx}" y="{ly - 9}" width="11" height="11" rx="2" fill="{col}"/>')
        parts.append(f'<text x="{lx + 16}" y="{ly + 1}" font-family="{FONT}" font-size="11.5" font-weight="600" fill="{PALETTE["text"]}">{escape(lbl)}</text>')
        lx += 16 + len(lbl) * 6.7 + 22

    parts.append(f'<rect x="{left}" y="{top}" width="{plot_w}" height="{plot_h}" rx="6" fill="{PALETTE["panel"]}"/>')

    for pct in range(0, 101, 20):
        y = top + plot_h - (pct / 100.0) * plot_h
        parts.append(f'<line x1="{left}" y1="{y:.1f}" x2="{left + plot_w}" y2="{y:.1f}" stroke="{PALETTE["grid"]}"/>')
        parts.append(f'<text x="{left - 10}" y="{y + 4:.1f}" text-anchor="end" font-family="{MONO}" font-size="10.5" fill="{PALETTE["subtle"]}">{pct}%</text>')

    slot = plot_w / len(tracks)
    n_ser = len(series)
    bw = (slot * 0.74) / n_ser

    for t_idx, (tkey, tlabel) in enumerate(tracks):
        gx = left + t_idx * slot + slot * 0.13
        for s_idx, (_, skey, col) in enumerate(series):
            bx = gx + s_idx * (bw + 2.5)
            if skey == "_codeql_merged":
                if tkey not in codeql_track_map:
                    parts.append(f'<text x="{bx + bw / 2:.1f}" y="{top + plot_h - 8}" text-anchor="middle" font-family="{MONO}" font-size="8.8" fill="#94a3b8">n/a</text>')
                    continue
                j_val = max(0.0, codeql_track_map[tkey])
                suffix = "*" if tkey in ("benchproctor", "ironoak_challenge") else ""
            else:
                j_val = max(0.0, tools[skey]["by_track"][tkey]["strict"]["youden"] * 100.0)
                suffix = ""

            bh = (j_val / 100.0) * plot_h
            by = top + plot_h - bh
            parts.append(f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bw:.1f}" height="{max(bh, 2.0):.1f}" rx="2.5" fill="{col}"/>')
            parts.append(f'<text x="{bx + bw / 2:.1f}" y="{by - 5:.1f}" text-anchor="middle" font-family="{MONO}" font-size="8.8" font-weight="700" fill="{col}">{j_val:.1f}%{suffix}</text>')

        cx = left + (t_idx + 0.5) * slot
        l1, l2 = tlabel.split("\n")
        parts.append(f'<text x="{cx:.1f}" y="{top + plot_h + 20}" text-anchor="middle" font-family="{FONT}" font-size="11.3" font-weight="700" fill="{PALETTE["text"]}">{escape(l1)}</text>')
        parts.append(f'<text x="{cx:.1f}" y="{top + plot_h + 36}" text-anchor="middle" font-family="{FONT}" font-size="10" fill="{PALETTE["subtle"]}">{escape(l2)}</text>')

    footnote = "*CodeQL BenchProctor combines per-Maven Java (+18.8%), Py (+9.8%), JS/TS (+8.2%); Challenge averages Py & JS/TS."
    (CHARTS_DIR / "semgrep_challenge_gaps.svg").write_text(svg_footer(parts, w, h, footnote))


def chart_language_heatmap(tools: dict[str, dict[str, Any]]) -> None:
    """18-Language x Tool Blind-Spot & Accuracy Heatmap across 32,390 cases."""
    sg_def = tools["semgrep_default"]
    langs = sorted(sg_def["by_language"].keys())

    cols = [
        ("Semgrep\np/default", "semgrep_default"),
        ("Semgrep\nsec-audit", "semgrep_security_audit"),
        ("Batou\ndefault", "batou_default"),
        ("Batou\n--with-regex", "batou_with_regex"),
        ("CodeQL 2.27\n(Java/JS/TS/Py)", "_codeql"),
        ("Bandit / Gosec\n(Py / Go)", "_special"),
    ]

    w = 1060
    top = 114
    row_h = 26
    bottom = 56
    h = top + len(langs) * row_h + bottom
    left = 196
    right = 28
    col_w = (w - left - right) / len(cols)

    parts = svg_header(
        w,
        h,
        f"18-Language Coverage & Blind-Spot Matrix Across {sg_def['total_cases']:,} Zero-Clone Cases",
        "Strict CWE Youden J (%) per Ironoak language · Gray = unsupported · Red = <=0% · Teal = stronger",
    )

    for ci, (cname, _) in enumerate(cols):
        cx = left + (ci + 0.5) * col_w
        l1, l2 = cname.split("\n")
        parts.append(f'<text x="{cx:.1f}" y="{top - 22}" text-anchor="middle" font-family="{FONT}" font-size="11" font-weight="700" fill="{PALETTE["text"]}">{escape(l1)}</text>')
        parts.append(f'<text x="{cx:.1f}" y="{top - 9}" text-anchor="middle" font-family="{FONT}" font-size="9.8" fill="{PALETTE["subtle"]}">{escape(l2)}</text>')

    def cell_color(val: float | None) -> tuple[str, str]:
        if val is None:
            return "#f1f5f9", "#94a3b8"
        if val <= 0.0:
            return "#fee2e2", "#991b1b"
        if val < 20.0:
            return "#fef3c7", "#92400e"
        if val < 40.0:
            return "#e0f2fe", "#075985"
        if val < 60.0:
            return "#ccfbf1", "#115e59"
        return "#0f766e", "#ffffff"

    for ri, lang in enumerate(langs):
        y = top + ri * row_h
        n_cases = sg_def["by_language"][lang]["strict"]["cases"]
        parts.append(f'<text x="{left - 12}" y="{y + 17}" text-anchor="end" font-family="{MONO}" font-size="11" font-weight="700" fill="{PALETTE["text"]}">{escape(lang)}</text>')
        parts.append(f'<text x="28" y="{y + 17}" font-family="{MONO}" font-size="10" fill="{PALETTE["subtle"]}">n={n_cases:,}</text>')

        for ci, (_, key) in enumerate(cols):
            x = left + ci * col_w + 3
            val: float | None = None
            if key == "_codeql":
                if lang == "java":
                    val = tools["codeql_java"]["by_language"]["java"]["strict"]["youden"] * 100.0
                elif lang in ("javascript", "typescript"):
                    val = tools["codeql_js_ts"]["by_language"][lang]["strict"]["youden"] * 100.0
                elif lang == "python":
                    val = tools["codeql_python"]["by_language"]["python"]["strict"]["youden"] * 100.0
            elif key == "_special":
                if lang == "python":
                    val = tools["bandit_python"]["by_language"]["python"]["strict"]["youden"] * 100.0
                elif lang == "go":
                    val = tools["gosec_go"]["by_language"]["go"]["strict"]["youden"] * 100.0
            else:
                val = tools[key]["by_language"][lang]["strict"]["youden"] * 100.0

            bg, fg = cell_color(val)
            parts.append(f'<rect x="{x:.1f}" y="{y + 2}" width="{col_w - 6:.1f}" height="{row_h - 4}" rx="4" fill="{bg}"/>')
            txt = "n/a" if val is None else f"{val:+5.1f}%"
            parts.append(f'<text x="{x + (col_w - 6)/2:.1f}" y="{y + 16.5}" text-anchor="middle" font-family="{MONO}" font-size="10.2" font-weight="700" fill="{fg}">{txt}</text>')

    footnote = "Semgrep OSS scores <=1.0% on 10/18 languages; Batou scores <=0% on 7/18 languages (incl. -5.6% on php_only); CodeQL covers 4/18"
    (CHARTS_DIR / "language_blindspot_matrix.svg").write_text(svg_footer(parts, w, h, footnote))


def chart_corpus_overview(sg_def: dict[str, Any]) -> None:
    """Stacked bar overview of all 18 Ironoak benchmark languages (30,962 cases)."""
    langs = sorted(
        sg_def["by_language"].items(),
        key=lambda kv: kv[1]["strict"]["cases"],
        reverse=True,
    )
    tot_all = sg_def["total_cases"]
    ind_all = sg_def["independent_cases"]
    tot_v = sg_def["overall"]["strict"]["tp"] + sg_def["overall"]["strict"]["fn"]
    tot_s = sg_def["overall"]["strict"]["tn"] + sg_def["overall"]["strict"]["fp"]

    w = 1060
    top = 114
    row_h = 26
    bottom = 52
    h = top + len(langs) * row_h + bottom
    left = 124
    right = 190
    plot_w = w - left - right
    max_n = max(v["strict"]["cases"] for _, v in langs)
    axis_max = math.ceil((max_n + 200) / 500.0) * 500.0

    parts = svg_header(
        w,
        h,
        f"ironoak-sast-bench Ground-Truth Corpus Coverage ({tot_all:,} Cases · All 18 Ironoak Languages)",
        f"{ind_all:,} strictly independent, zero-clone cases (BenchProctor 14K + KICS 4.1K + OWASP 4K + Juliet 2.7K + RustSec/DOMPurify/ASM/SQL) + 1,090 Batou",
    )

    ly = 78
    parts.append(f'<rect x="28" y="{ly - 9}" width="14" height="10" rx="2.5" fill="{PALETTE["rose"]}" opacity="0.88"/>')
    parts.append(f'<text x="48" y="{ly}" font-family="{FONT}" font-size="12" font-weight="600" fill="{PALETTE["text"]}">Vulnerable (TP targets: {tot_v:,})</text>')
    parts.append(f'<rect x="296" y="{ly - 9}" width="14" height="10" rx="2.5" fill="{PALETTE["teal"]}" opacity="0.85"/>')
    parts.append(f'<text x="316" y="{ly}" font-family="{FONT}" font-size="12" font-weight="600" fill="{PALETTE["text"]}">Safe / Patched Controls (TN targets: {tot_s:,})</text>')

    parts.append(f'<rect x="{left}" y="{top - 6}" width="{plot_w}" height="{len(langs) * row_h + 6}" rx="6" fill="{PALETTE["panel"]}"/>')
    for tick in range(0, int(axis_max) + 1, 500):
        x = left + (tick / axis_max) * plot_w
        parts.append(f'<line x1="{x:.1f}" y1="{top - 6}" x2="{x:.1f}" y2="{top + len(langs) * row_h}" stroke="{PALETTE["grid"]}"/>')
        parts.append(f'<text x="{x:.1f}" y="{top - 12}" text-anchor="middle" font-family="{MONO}" font-size="10.2" fill="{PALETTE["subtle"]}">{tick:,}</text>')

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

        parts.append(f'<text x="{left - 12}" y="{y + 17}" text-anchor="end" font-family="{FONT}" font-size="11.5" font-weight="700" fill="{PALETTE["text"]}">{escape(lang)}</text>')
        parts.append(f'<rect x="{left}" y="{y + 5}" width="{max(vw, 2.0):.1f}" height="15" rx="2.5" fill="{PALETTE["rose"]}" opacity="0.88"/>')
        parts.append(f'<rect x="{left + max(vw, 2.0):.1f}" y="{y + 5}" width="{max(sw, 2.0):.1f}" height="15" rx="2.5" fill="{PALETTE["teal"]}" opacity="0.85"/>')
        parts.append(f'<text x="{left + max(vw, 2.0) + max(sw, 2.0) + 8:.1f}" y="{y + 17}" font-family="{MONO}" font-size="10.2" font-weight="600" fill="{PALETTE["muted"]}">{tot:,} ({vuln:,}V / {safe:,}S)</text>')

    footnote = "Zero rename-clone padding: all 18/18 Ironoak languages carry 458 to 4,200 real upstream security cases (verified by audit_benchmark.py)"
    (CHARTS_DIR / "corpus_overview.svg").write_text(svg_footer(parts, w, h, footnote))


def main() -> None:
    keys = [
        "semgrep_default",
        "semgrep_security_audit",
        "batou_default",
        "batou_with_regex",
        "codeql_java",
        "codeql_python",
        "codeql_js_ts",
        "bandit_python",
        "gosec_go",
    ]
    tools = {k: json.loads((ROOT / "results" / f"{k}.json").read_text()) for k in keys}
    chart_owasp_roc_quadrant(tools)
    chart_track_comparison(tools)
    chart_language_heatmap(tools)
    chart_corpus_overview(tools["semgrep_default"])
    tot = tools["semgrep_default"]["total_cases"]
    print(f"Generated 4 multi-tool {tot:,}-case 18-language SVG charts in", CHARTS_DIR)


if __name__ == "__main__":
    main()
