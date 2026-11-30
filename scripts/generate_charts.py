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


def chart_owasp_roc_quadrant(sg_def: dict, sg_sec: dict) -> None:
    """Official OWASP Benchmark style TPR vs FPR quadrant plot across tracks."""
    w, h = 980, 520
    parts = svg_header(
        w,
        h,
        "OWASP-Style SAST Accuracy Quadrant (True Positive Rate vs. False Positive Rate)",
        "Upper-left corner (FPR 0%, TPR 100%) is ideal · Diagonal = random guessing (Youden J = 0%) · Strict CWE scoring",
    )

    # Dedicated legend row
    ly = 78
    parts.append(f'<circle cx="35" cy="{ly - 4}" r="6" fill="{PALETTE["amber"]}" stroke="#ffffff" stroke-width="1.5"/>')
    parts.append(f'<text x="48" y="{ly}" font-family="{FONT}" font-size="12" font-weight="600" fill="{PALETTE["text"]}">Semgrep OSS 1.165 (p/default)</text>')
    parts.append(f'<polygon points="274,{ly - 10} 280,{ly - 4} 274,{ly + 2} 268,{ly - 4}" fill="{PALETTE["sky"]}" stroke="#ffffff" stroke-width="1.3"/>')
    parts.append(f'<text x="288" y="{ly}" font-family="{FONT}" font-size="12" font-weight="600" fill="{PALETTE["text"]}">Semgrep OSS 1.165 (security-audit+owasp+cwe25)</text>')
    parts.append(f'<rect x="615" y="{ly - 10}" width="12" height="12" rx="3" fill="#f0fdfa" stroke="#0f766e" stroke-dasharray="3 2"/>')
    parts.append(f'<text x="633" y="{ly}" font-family="{FONT}" font-size="11.5" fill="{PALETTE["teal"]}">Target Zone (Ironoak SAST goal: J &gt; 75%)</text>')

    px, py, pw, ph = 82, 108, 430, 336
    parts.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="6" fill="{PALETTE["panel"]}"/>')

    # Target ideal zone in upper-left (FPR <= 15%, TPR >= 80%)
    tx = px
    ty = py
    tw = pw * 0.15
    th = ph * 0.20
    parts.append(f'<rect x="{tx}" y="{ty}" width="{tw:.1f}" height="{th:.1f}" rx="4" fill="#ccfbf1" opacity="0.55" stroke="#0f766e" stroke-dasharray="4 3" stroke-width="1.4"/>')
    parts.append(f'<text x="{tx + tw / 2:.1f}" y="{ty + 18}" text-anchor="middle" font-family="{FONT}" font-size="9.5" font-weight="700" fill="#115e59">IDEAL</text>')

    # Gridlines 0..100%
    for pct in range(0, 101, 20):
        gx = px + (pct / 100.0) * pw
        gy = py + ph - (pct / 100.0) * ph
        parts.append(f'<line x1="{gx:.1f}" y1="{py}" x2="{gx:.1f}" y2="{py + ph}" stroke="{PALETTE["grid"]}"/>')
        parts.append(f'<line x1="{px}" y1="{gy:.1f}" x2="{px + pw}" y2="{gy:.1f}" stroke="{PALETTE["grid"]}"/>')
        parts.append(f'<text x="{gx:.1f}" y="{py + ph + 18}" text-anchor="middle" font-family="{MONO}" font-size="10.5" fill="{PALETTE["subtle"]}">{pct}%</text>')
        parts.append(f'<text x="{px - 10}" y="{gy + 4:.1f}" text-anchor="end" font-family="{MONO}" font-size="10.5" fill="{PALETTE["subtle"]}">{pct}%</text>')

    parts.append(f'<text x="{px + pw / 2:.1f}" y="{py + ph + 38}" text-anchor="middle" font-family="{FONT}" font-size="11.5" font-weight="600" fill="{PALETTE["muted"]}">False Positive Rate (FPR — lower is better)</text>')
    parts.append(f'<text x="22" y="{py + ph / 2:.1f}" transform="rotate(-90 22 {py + ph / 2:.1f})" text-anchor="middle" font-family="{FONT}" font-size="11.5" font-weight="600" fill="{PALETTE["muted"]}">True Positive Rate (TPR / Recall)</text>')

    # Random guess diagonal (TPR == FPR)
    parts.append(f'<line x1="{px}" y1="{py + ph}" x2="{px + pw}" y2="{py}" stroke="#94a3b8" stroke-dasharray="6 4" stroke-width="1.5"/>')
    parts.append(f'<text x="{px + pw - 92}" y="{py + 96}" transform="rotate(-38 {px + pw - 92} {py + 96})" font-family="{MONO}" font-size="10" fill="{PALETTE["subtle"]}">Guessing (J = 0%)</text>')

    # Plot each track for both Semgrep configs
    track_labels = [
        ("overall", "Overall (2,362)", -10, 14),
        ("owasp_python", "OWASP Python", 10, 4),
        ("batou_bench", "Batou Polyglot", 10, -8),
        ("batou_cve", "Batou CVEs", 10, 4),
        ("ironoak_challenge", "Ironoak Challenge", 10, -6),
    ]

    def get_metric(rep: dict, key: str) -> dict:
        return rep["overall"]["strict"] if key == "overall" else rep["by_track"][key]["strict"]

    for key, label, dx, dy in track_labels:
        m1 = get_metric(sg_def, key)
        m2 = get_metric(sg_sec, key)
        x1, y1 = px + m1["fpr"] * pw, py + ph - m1["tpr"] * ph
        x2, y2 = px + m2["fpr"] * pw, py + ph - m2["tpr"] * ph

        # Connector segment showing shift between Semgrep rule packs
        parts.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#cbd5e1" stroke-width="1.5"/>')
        parts.append(f'<circle cx="{x1:.1f}" cy="{y1:.1f}" r="5.5" fill="{PALETTE["amber"]}" stroke="#ffffff" stroke-width="1.5"/>')
        parts.append(f'<polygon points="{x2:.1f},{y2 - 6:.1f} {x2 + 6:.1f},{y2:.1f} {x2:.1f},{y2 + 6:.1f} {x2 - 6:.1f},{y2:.1f}" fill="{PALETTE["sky"]}" stroke="#ffffff" stroke-width="1.4"/>')

        if key in ("ironoak_challenge", "batou_cve", "owasp_python"):
            parts.append(f'<text x="{x1 + dx:.1f}" y="{y1 + dy:.1f}" font-family="{FONT}" font-size="10.5" font-weight="600" fill="{PALETTE["text"]}">{escape(label)}</text>')

    # Right-hand Scorecard Summary Table Card
    cx, cy, cw, ch = 544, 108, 408, 336
    parts.append(f'<rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="8" fill="{PALETTE["panel"]}" stroke="{PALETTE["border"]}"/>')
    parts.append(f'<text x="{cx + 16}" y="{cy + 26}" font-family="{FONT}" font-size="13" font-weight="700" fill="{PALETTE["text"]}">Day-1 Baseline Scorecard (Strict CWE)</text>')
    parts.append(f'<line x1="{cx + 16}" y1="{cy + 36}" x2="{cx + cw - 16}" y2="{cy + 36}" stroke="{PALETTE["border"]}"/>')

    headers = [("Track", cx + 16, "start"), ("p/default J", cx + 258, "end"), ("sec-audit J", cx + 388, "end")]
    for htxt, hx, anc in headers:
        parts.append(f'<text x="{hx}" y="{cy + 54}" text-anchor="{anc}" font-family="{FONT}" font-size="10.5" font-weight="700" fill="{PALETTE["subtle"]}">{htxt}</text>')

    rows = [
        ("Overall (2,362 cases)", "overall"),
        ("OWASP BenchmarkPython (1,230)", "owasp_python"),
        ("Batou Polyglot Bench (996)", "batou_bench"),
        ("Batou Real CVEs (94)", "batou_cve"),
        ("Ironoak Challenge (42)", "ironoak_challenge"),
    ]
    for idx, (lbl, key) in enumerate(rows):
        ry = cy + 80 + idx * 34
        if idx == 0:
            parts.append(f'<rect x="{cx + 10}" y="{ry - 15}" width="{cw - 20}" height="26" rx="5" fill="#fef3c7" opacity="0.7"/>')
        m1 = get_metric(sg_def, key)
        m2 = get_metric(sg_sec, key)
        fw = "700" if idx == 0 else "600"
        parts.append(f'<text x="{cx + 16}" y="{ry + 2}" font-family="{FONT}" font-size="11.2" font-weight="{fw}" fill="{PALETTE["text"]}">{escape(lbl)}</text>')
        parts.append(f'<text x="{cx + 258}" y="{ry + 2}" text-anchor="end" font-family="{MONO}" font-size="11" font-weight="700" fill="{PALETTE["amber"]}">{m1["youden"]*100:+5.1f}%</text>')
        parts.append(f'<text x="{cx + 388}" y="{ry + 2}" text-anchor="end" font-family="{MONO}" font-size="11" font-weight="700" fill="{PALETTE["sky"]}">{m2["youden"]*100:+5.1f}%</text>')

    # Scan speed callout inside card
    sy = cy + 260
    parts.append(f'<line x1="{cx + 16}" y1="{sy - 12}" x2="{cx + cw - 16}" y2="{sy - 12}" stroke="{PALETTE["border"]}"/>')
    parts.append(f'<text x="{cx + 16}" y="{sy + 6}" font-family="{FONT}" font-size="11.5" font-weight="700" fill="{PALETTE["text"]}">Scan Speed Baseline (2,386 files · 2.67 MB)</text>')
    parts.append(f'<text x="{cx + 16}" y="{sy + 26}" font-family="{MONO}" font-size="10.8" fill="{PALETTE["muted"]}">Semgrep p/default:  {sg_def["performance"]["elapsed_sec"]:.2f}s  ({sg_def["performance"]["mb_per_sec"]:.2f} MB/s)</text>')
    parts.append(f'<text x="{cx + 16}" y="{sy + 44}" font-family="{MONO}" font-size="10.8" fill="{PALETTE["muted"]}">Semgrep sec-audit:  {sg_sec["performance"]["elapsed_sec"]:.2f}s  ({sg_sec["performance"]["mb_per_sec"]:.2f} MB/s)</text>')
    parts.append(f'<text x="{cx + 16}" y="{sy + 62}" font-family="{MONO}" font-size="10.8" font-weight="700" fill="{PALETTE["teal"]}">Ironoak-IR parse+CFG: 1.21s  (4.31 MB/s, 3,712 files)</text>')

    footnote = "Youden's Index J = TPR - FPR (official OWASP Benchmark metric) · Evaluated via universal SARIF 2.1.0 scorer (scripts/evaluate.py)"
    (CHARTS_DIR / "owasp_roc_quadrant.svg").write_text(svg_footer(parts, w, h, footnote))


def chart_challenge_tiers(sg_def: dict, sg_sec: dict) -> None:
    """Breakdown of Semgrep OSS TPR vs FPR across all 8 difficulty tiers."""
    tiers = [
        ("secondary_parse_sink", "Secondary-Parse\nUnknown Wrappers (10)"),
        ("cfg_allowlist_guard", "CFG Allowlist\nGuards (6)"),
        ("bitmask_sanitizer", "Bitmask Sanitizer\nTraps (8)"),
        ("cross_file_wrapper", "3-File Cross-Module\nWrappers (12)"),
        ("polyglot_infra_cli", "Polyglot CLI / HCL /\nC# (6)"),
        ("real_cve", "Batou Real-World\nCVEs (94)"),
        ("owasp_polyglot", "Batou OWASP\nPolyglot (996)"),
        ("owasp_official", "OWASP Official\nPython (1,230)"),
    ]
    w = 1000
    top = 114
    row_h = 42
    bottom = 54
    h = top + len(tiers) * row_h + bottom
    left = 200
    right = 128
    plot_w = w - left - right

    parts = svg_header(
        w,
        h,
        "Where Legacy SAST Struggles: Semgrep OSS Recall (TPR) vs. False Positive Rate (FPR)",
        "Semgrep OSS 1.165 (p/default) strict CWE scoring · High FPR or low TPR reveals architectural blind spots",
    )

    # Dedicated legend row
    ly = 78
    parts.append(f'<rect x="28" y="{ly - 9}" width="14" height="10" rx="2.5" fill="{PALETTE["teal"]}"/>')
    parts.append(f'<text x="48" y="{ly}" font-family="{FONT}" font-size="12" font-weight="600" fill="{PALETTE["text"]}">True Positive Rate / Recall (higher is better)</text>')
    parts.append(f'<rect x="360" y="{ly - 9}" width="14" height="10" rx="2.5" fill="{PALETTE["rose"]}"/>')
    parts.append(f'<text x="380" y="{ly}" font-family="{FONT}" font-size="12" font-weight="600" fill="{PALETTE["text"]}">False Positive Rate (lower is better)</text>')
    parts.append(f'<text x="{w - right + 54}" y="{top - 12}" text-anchor="middle" font-family="{FONT}" font-size="11" font-weight="600" fill="{PALETTE["muted"]}">Youden (J)</text>')

    parts.append(f'<rect x="{left}" y="{top - 6}" width="{plot_w}" height="{len(tiers) * row_h + 6}" rx="6" fill="{PALETTE["panel"]}"/>')
    for pct in range(0, 101, 20):
        x = left + (pct / 100.0) * plot_w
        parts.append(f'<line x1="{x:.1f}" y1="{top - 6}" x2="{x:.1f}" y2="{top + len(tiers) * row_h}" stroke="{PALETTE["grid"]}"/>')
        parts.append(f'<text x="{x:.1f}" y="{top - 12}" text-anchor="middle" font-family="{MONO}" font-size="10.5" fill="{PALETTE["subtle"]}">{pct}%</text>')

    for idx, (tkey, label) in enumerate(tiers):
        y = top + idx * row_h
        if idx % 2 == 1:
            parts.append(f'<rect x="{left}" y="{y}" width="{plot_w}" height="{row_h}" fill="#f1f5f9" opacity="0.6"/>')
        m = sg_def["by_tier"][tkey]["strict"]
        tpr_w = m["tpr"] * plot_w
        fpr_w = m["fpr"] * plot_w

        line1, line2 = label.split("\n")
        parts.append(f'<text x="{left - 12}" y="{y + 17}" text-anchor="end" font-family="{FONT}" font-size="11.5" font-weight="700" fill="{PALETTE["text"]}">{escape(line1)}</text>')
        parts.append(f'<text x="{left - 12}" y="{y + 31}" text-anchor="end" font-family="{FONT}" font-size="10" fill="{PALETTE["subtle"]}">{escape(line2)}</text>')

        parts.append(f'<rect x="{left}" y="{y + 6}" width="{max(tpr_w, 2.0):.1f}" height="13" rx="3" fill="{PALETTE["teal"]}"/>')
        parts.append(f'<rect x="{left}" y="{y + 22}" width="{max(fpr_w, 2.0):.1f}" height="12" rx="3" fill="{PALETTE["rose"]}" opacity="0.85"/>')

        parts.append(f'<text x="{left + tpr_w + 7:.1f}" y="{y + 16}" font-family="{MONO}" font-size="10.5" font-weight="700" fill="{PALETTE["teal"]}">{m["tpr"]*100:.1f}%</text>')
        parts.append(f'<text x="{left + fpr_w + 7:.1f}" y="{y + 32}" font-family="{MONO}" font-size="10" font-weight="600" fill="{PALETTE["rose"]}">{m["fpr"]*100:.1f}%</text>')

        # Youden badge
        j_pct = m["youden"] * 100.0
        bx = w - right + 18
        bg = "#fef2f2" if j_pct <= 15.0 else "#fefce8" if j_pct < 50.0 else "#f0fdfa"
        bd = "#fecaca" if j_pct <= 15.0 else "#fde68a" if j_pct < 50.0 else "#99f6e4"
        fg = "#991b1b" if j_pct <= 15.0 else "#92400e" if j_pct < 50.0 else "#115e59"
        parts.append(f'<rect x="{bx}" y="{y + 10}" width="74" height="22" rx="11" fill="{bg}" stroke="{bd}"/>')
        parts.append(f'<text x="{bx + 37}" y="{y + 25}" text-anchor="middle" font-family="{MONO}" font-size="11" font-weight="700" fill="{fg}">{j_pct:+.1f}%</text>')

    footnote = "Semgrep OSS 1.165 (p/default) · CFG allowlist guards score J=0.0% (coin flip); unknown custom wrappers score only 20.0% recall"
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
    sg_def = json.loads((ROOT / "results" / "semgrep_default.json").read_text())
    sg_sec = json.loads((ROOT / "results" / "semgrep_security_audit.json").read_text())
    chart_owasp_roc_quadrant(sg_def, sg_sec)
    chart_challenge_tiers(sg_def, sg_sec)
    chart_corpus_overview(sg_def)
    print("Generated 3 SAST benchmark SVG charts in", CHARTS_DIR)


if __name__ == "__main__":
    main()
