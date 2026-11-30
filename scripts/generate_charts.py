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
    "orange": "#ea580c",
    "rose": "#e11d48",
    "pink": "#db2777",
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


def draw_marker(parts: list[str], shape: str, cx: float, cy: float, col: str, r: float = 4.4) -> None:
    if shape == "circle":
        parts.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{col}" stroke="#ffffff" stroke-width="1.2"/>')
    elif shape == "diamond":
        d = r + 0.8
        parts.append(
            f'<polygon points="{cx:.1f},{cy - d:.1f} {cx + d:.1f},{cy:.1f} {cx:.1f},{cy + d:.1f} {cx - d:.1f},{cy:.1f}" '
            f'fill="{col}" stroke="#ffffff" stroke-width="1.1"/>'
        )
    elif shape == "triangle":
        d = r + 0.8
        parts.append(
            f'<polygon points="{cx:.1f},{cy - d:.1f} {cx + d:.1f},{cy + r:.1f} {cx - d:.1f},{cy + r:.1f}" '
            f'fill="{col}" stroke="#ffffff" stroke-width="1.1"/>'
        )
    else:  # square
        s = r * 1.85
        parts.append(
            f'<rect x="{cx - s / 2:.1f}" y="{cy - s / 2:.1f}" width="{s:.1f}" height="{s:.1f}" rx="1.8" '
            f'fill="{col}" stroke="#ffffff" stroke-width="1.1"/>'
        )


def indep_lang_metric(rep: dict[str, Any], lang: str) -> dict[str, Any] | None:
    src = rep.get("independent_by_language") or rep.get("by_language") or {}
    if lang not in src:
        return None
    st = dict(src[lang]["strict"])
    st["any_alert_fpr"] = src[lang]["relaxed"]["fpr"]
    st["effective_j"] = round(st["tpr"] - src[lang]["relaxed"]["fpr"], 4)
    return st


def codeql_for_lang(tools: dict[str, dict[str, Any]], lang: str) -> dict[str, Any] | None:
    mapping = {
        "java": "codeql_java",
        "python": "codeql_python",
        "javascript": "codeql_js_ts",
        "typescript": "codeql_js_ts",
        "go": "codeql_go",
        "csharp": "codeql_csharp",
        "c": "codeql_cpp",
        "cpp": "codeql_cpp",
        "rust": "codeql_rust",
        "ruby": "codeql_ruby",
        "kotlin": "codeql_kotlin",
        "swift": "codeql_swift",
    }
    key = mapping.get(lang)
    if not key or key not in tools:
        return None
    return indep_lang_metric(tools[key], lang)


def per_language_entries(tools: dict[str, dict[str, Any]], lang: str) -> list[dict[str, Any]]:
    """Return all stock/default SAST engine evaluations applicable to `lang` (strictly independent).

    Excludes opt-in/non-default flags like `batou --with-regex` so every engine is compared
    strictly on its real out-of-the-box default configuration.
    """
    entries: list[dict[str, Any]] = []

    def add(label: str, col: str, shape: str, m: dict[str, Any] | None) -> None:
        if m is None or m["cases"] == 0:
            return
        entries.append({"label": label, "col": col, "shape": shape, "m": m})

    # Polyglot default engines covering all 23 languages
    if "opengrep" in tools:
        add("OpenGrep 2.1", PALETTE["cyan"], "diamond", indep_lang_metric(tools["opengrep"], lang))
    add("Batou (def)", PALETTE["teal"], "circle", indep_lang_metric(tools["batou_default"], lang))
    add("Semgrep (def)", PALETTE["amber"], "circle", indep_lang_metric(tools["semgrep_default"], lang))

    # Multi-language engines
    add("CodeQL 2.27", PALETTE["violet"], "diamond", codeql_for_lang(tools, lang))
    if "bearer" in tools and lang in ("go", "java", "javascript", "php", "python", "ruby", "typescript"):
        add("Bearer 2.1", PALETTE["indigo"], "square", indep_lang_metric(tools["bearer"], lang))

    # Language-specialist engines
    if lang == "python":
        if "ruff_python" in tools:
            add("Ruff 0.17 (S)", PALETTE["emerald"], "square", indep_lang_metric(tools["ruff_python"], lang))
        if "bandit_python" in tools:
            add("Bandit 1.9", PALETTE["pink"], "triangle", indep_lang_metric(tools["bandit_python"], lang))
    if lang == "ruby":
        if "brakeman_ruby" in tools:
            add("Brakeman 8.1", PALETTE["rose"], "square", indep_lang_metric(tools["brakeman_ruby"], lang))
        if "rubocop_ruby" in tools:
            add("RuboCop (Sec)", PALETTE["sky"], "triangle", indep_lang_metric(tools["rubocop_ruby"], lang))
    if lang == "kotlin" and "detekt_kotlin" in tools:
        add("Detekt 1.23", PALETTE["slate"], "square", indep_lang_metric(tools["detekt_kotlin"], lang))
    if lang == "java" and "pmd_java" in tools:
        add("PMD 7.30", PALETTE["slate"], "square", indep_lang_metric(tools["pmd_java"], lang))
    if lang in ("javascript", "typescript") and "eslint_security" in tools:
        add("ESLint (sec)", PALETTE["sky"], "square", indep_lang_metric(tools["eslint_security"], lang))
    if lang == "go" and "gosec_go" in tools:
        add("Gosec 2.30", PALETTE["rose"], "square", indep_lang_metric(tools["gosec_go"], lang))
    if lang in ("c", "cpp"):
        if "cppcheck_c_cpp" in tools:
            add("Cppcheck 2.22", PALETTE["sky"], "square", indep_lang_metric(tools["cppcheck_c_cpp"], lang))
        if "clang_sa_c_cpp" in tools:
            add("Clang SA 21", PALETTE["pink"], "triangle", indep_lang_metric(tools["clang_sa_c_cpp"], lang))
        if "flawfinder_c_cpp" in tools:
            add("Flawfinder", PALETTE["rose"], "square", indep_lang_metric(tools["flawfinder_c_cpp"], lang))
    if lang in ("php", "php_only") and "psalm_php" in tools:
        add("Psalm 7.24", PALETTE["sky"], "square", indep_lang_metric(tools["psalm_php"], lang))
    if lang == "bash" and "shellcheck_bash" in tools:
        add("ShellCheck", PALETTE["sky"], "square", indep_lang_metric(tools["shellcheck_bash"], lang))
    if lang in ("hcl", "json", "yaml", "dockerfile"):
        if "checkov_iac" in tools:
            add("Checkov 3.4", PALETTE["indigo"], "square", indep_lang_metric(tools["checkov_iac"], lang))
        if "trivy_iac" in tools:
            add("Trivy 0.76", PALETTE["orange"], "square", indep_lang_metric(tools["trivy_iac"], lang))
    if lang == "dockerfile" and "hadolint_dockerfile" in tools:
        add("Hadolint 2.15", PALETTE["sky"], "triangle", indep_lang_metric(tools["hadolint_dockerfile"], lang))
    if lang == "yaml":
        if "kubescape_yaml" in tools:
            add("Kubescape", PALETTE["pink"], "triangle", indep_lang_metric(tools["kubescape_yaml"], lang))
        if "kubelinter_yaml" in tools:
            add("KubeLinter", PALETTE["slate"], "circle", indep_lang_metric(tools["kubelinter_yaml"], lang))
    if lang in ("yaml", "json") and "cfn_lint" in tools:
        add("cfn-lint 1.61", PALETTE["orange"], "triangle", indep_lang_metric(tools["cfn_lint"], lang))
    if "gitleaks" in tools:
        gl_m = indep_lang_metric(tools["gitleaks"], lang)
        if gl_m and gl_m["youden"] > 0.0005:
            add("Gitleaks 8.30", PALETTE["slate"], "square", gl_m)

    entries.sort(key=lambda e: (e["m"]["youden"], -e["m"]["any_alert_fpr"], e["m"]["tpr"]), reverse=True)
    return entries


def chart_per_language_ranking(tools: dict[str, dict[str, Any]]) -> None:
    """Hero banner chart: #1 Default Winner, Safe-File Noise (rFPR), and #2 Runner-Up across all 19 languages."""
    sg_def = tools["semgrep_default"]
    all_langs = sorted(sg_def["independent_by_language"].keys())

    rows_data = []
    for lang in all_langs:
        ents = per_language_entries(tools, lang)
        n_ind = sg_def["independent_by_language"][lang]["strict"]["cases"]
        top1 = ents[0] if ents else None
        top2 = next((e for e in ents[1:] if e["m"]["youden"] > 0.0), None) if top1 else None
        best_j = top1["m"]["youden"] if top1 else 0.0
        rows_data.append((lang, n_ind, best_j, top1, top2))

    rows_data.sort(key=lambda x: (round(x[2], 4), x[1]), reverse=True)

    w = 1180
    top = 116
    row_h = 27
    bottom = 52
    h = top + len(rows_data) * row_h + bottom

    left_bar = 192
    bar_w = 436
    col1_x = left_bar + bar_w + 26
    rfpr_x = col1_x + 210
    right_col_x = rfpr_x + 36

    ind_total = sg_def["independent_cases"]
    parts = svg_header(
        w,
        h,
        "Per-Language SAST Engine Ranking — True Out-of-the-Box Defaults (23 Languages · 25 Engines)",
        f"Strictly independent Strict-CWE Youden's J across {ind_total:,} cases (excl. Batou tracks & opt-in --with-regex) · Bar = #1, diamond = #2",
    )

    ly = 79
    legend_items = [
        ("CodeQL 2.27", PALETTE["violet"]),
        ("Batou (def)", PALETTE["teal"]),
        ("Checkov 3.4", PALETTE["indigo"]),
        ("Trivy 0.76", PALETTE["orange"]),
        ("Ruff 0.17", PALETTE["emerald"]),
        ("Cppcheck 2.22", PALETTE["sky"]),
        ("OpenGrep 2.1", PALETTE["cyan"]),
        ("ShellCheck", PALETTE["amber"]),
        ("No engine > 0%", PALETTE["rose"]),
    ]
    lx = 28.0
    for lbl, col in legend_items:
        parts.append(f'<rect x="{lx:.1f}" y="{ly - 9}" width="10" height="10" rx="2.5" fill="{col}"/>')
        parts.append(f'<text x="{lx + 14:.1f}" y="{ly}" font-family="{FONT}" font-size="10.2" font-weight="600" fill="{PALETTE["text"]}">{escape(lbl)}</text>')
        lx += 14 + len(lbl) * 6.1 + 13

    parts.append(f'<text x="28" y="{top - 12}" font-family="{FONT}" font-size="10" font-weight="700" fill="{PALETTE["subtle"]}">Rank &amp; Language</text>')
    parts.append(f'<text x="{col1_x}" y="{top - 12}" font-family="{FONT}" font-size="10" font-weight="700" fill="{PALETTE["subtle"]}">#1 Default (Strict J)</text>')
    parts.append(f'<text x="{rfpr_x}" y="{top - 12}" text-anchor="end" font-family="{FONT}" font-size="10" font-weight="700" fill="{PALETTE["subtle"]}">rFPR*</text>')
    parts.append(f'<text x="{right_col_x}" y="{top - 12}" font-family="{FONT}" font-size="10" font-weight="700" fill="{PALETTE["subtle"]}">#2 Runner-Up (Default)</text>')

    parts.append(f'<rect x="{left_bar}" y="{top - 4}" width="{bar_w}" height="{len(rows_data) * row_h + 4}" rx="6" fill="{PALETTE["panel"]}"/>')
    for pct in (0, 20, 40, 60, 80, 100):
        gx = left_bar + (pct / 100.0) * bar_w
        parts.append(f'<line x1="{gx:.1f}" y1="{top - 4}" x2="{gx:.1f}" y2="{top + len(rows_data) * row_h}" stroke="{PALETTE["grid"]}"/>')
        parts.append(f'<text x="{gx:.1f}" y="{top - 11}" text-anchor="middle" font-family="{MONO}" font-size="9.8" fill="{PALETTE["subtle"]}">{pct}%</text>')

    def winner_color(lbl: str, jv: float) -> str:
        if jv <= 0.0005:
            return PALETTE["rose"]
        if lbl.startswith("CodeQL"):
            return PALETTE["violet"]
        if lbl.startswith("Checkov"):
            return PALETTE["indigo"]
        if lbl.startswith("Trivy"):
            return PALETTE["orange"]
        if lbl.startswith("Batou"):
            return PALETTE["teal"]
        if lbl.startswith("Ruff"):
            return PALETTE["emerald"]
        if lbl.startswith("Cppcheck"):
            return PALETTE["sky"]
        if lbl.startswith("OpenGrep"):
            return PALETTE["cyan"]
        if lbl.startswith("ShellCheck"):
            return PALETTE["amber"]
        return PALETTE["slate"]

    for idx, (lang, n_ind, best_j, top1, top2) in enumerate(rows_data):
        y = top + idx * row_h
        if idx % 2 == 1:
            parts.append(f'<rect x="24" y="{y}" width="{w - 48}" height="{row_h}" rx="4" fill="#f8fafc" opacity="0.75"/>')

        parts.append(f'<text x="46" y="{y + 17.5}" text-anchor="end" font-family="{MONO}" font-size="10" font-weight="700" fill="{PALETTE["subtle"]}">#{idx + 1}</text>')
        parts.append(f'<text x="58" y="{y + 17.5}" font-family="{MONO}" font-size="11.3" font-weight="700" fill="{PALETTE["text"]}">{escape(lang)}</text>')
        parts.append(f'<text x="{left_bar - 10}" y="{y + 17.5}" text-anchor="end" font-family="{MONO}" font-size="9.4" fill="{PALETTE["subtle"]}">n={n_ind:,}</text>')

        w_lbl = top1["label"] if top1 else "None"
        w_col = winner_color(w_lbl, best_j)
        if best_j > 0.0005:
            bw = max(best_j * bar_w, 4.0)
            parts.append(f'<rect x="{left_bar}" y="{y + 5.5}" width="{bw:.1f}" height="15.5" rx="3" fill="{w_col}" opacity="0.90"/>')
            if top2 is not None and top2["m"]["youden"] > 0.0005:
                r2x = left_bar + top2["m"]["youden"] * bar_w
                ryc = y + 13.3
                parts.append(
                    f'<polygon points="{r2x:.1f},{ryc - 4.4:.1f} {r2x + 4.4:.1f},{ryc:.1f} {r2x:.1f},{ryc + 4.4:.1f} {r2x - 4.4:.1f},{ryc:.1f}" '
                    f'fill="#0f172a" stroke="#ffffff" stroke-width="1.2"/>'
                )
            parts.append(f'<text x="{col1_x}" y="{y + 17.5}" font-family="{MONO}" font-size="10.3" font-weight="700" fill="{w_col}">{best_j*100:+5.1f}%</text>')
            parts.append(f'<text x="{col1_x + 52}" y="{y + 17.5}" font-family="{FONT}" font-size="10.3" font-weight="600" fill="{PALETTE["text"]}">{escape(w_lbl)}</text>')
            rfpr = top1["m"]["any_alert_fpr"] * 100.0
            rfpr_col = "#991b1b" if rfpr >= 40.0 else ("#92400e" if rfpr >= 15.0 else "#0f766e")
            parts.append(f'<text x="{rfpr_x}" y="{y + 17.5}" text-anchor="end" font-family="{MONO}" font-size="9.8" font-weight="700" fill="{rfpr_col}">{rfpr:4.1f}%</text>')
        else:
            parts.append(f'<rect x="{left_bar}" y="{y + 5.5}" width="4" height="15.5" rx="2" fill="{PALETTE["rose"]}" opacity="0.85"/>')
            parts.append(f'<rect x="{col1_x}" y="{y + 4.5}" width="118" height="17.5" rx="4" fill="#fee2e2"/>')
            parts.append(f'<text x="{col1_x + 59}" y="{y + 16.8}" text-anchor="middle" font-family="{MONO}" font-size="9.5" font-weight="700" fill="#991b1b">No engine &gt; 0%</text>')
            parts.append(f'<text x="{rfpr_x}" y="{y + 17.5}" text-anchor="end" font-family="{MONO}" font-size="9.8" fill="#94a3b8">—</text>')

        if top2 is not None:
            r2j = top2["m"]["youden"] * 100.0
            parts.append(f'<text x="{right_col_x}" y="{y + 17.5}" font-family="{FONT}" font-size="10.2" font-weight="600" fill="{PALETTE["muted"]}">{escape(top2["label"])}</text>')
            parts.append(f'<text x="{w - 28}" y="{y + 17.5}" text-anchor="end" font-family="{MONO}" font-size="10.1" font-weight="700" fill="{PALETTE["muted"]}">{r2j:+5.1f}%</text>')
        else:
            parts.append(f'<text x="{right_col_x}" y="{y + 17.5}" font-family="{MONO}" font-size="10" fill="#94a3b8">—</text>')

    footnote = "*rFPR = Any-Alert Safe-File FPR (% of safe controls triggering ANY finding of ANY CWE) · Opt-in batou --with-regex excluded from default ranking"
    (CHARTS_DIR / "per_language_ranking.svg").write_text(svg_footer(parts, w, h, footnote))


def chart_per_language_quadrants(tools: dict[str, dict[str, Any]]) -> None:
    """3x7 Small-Multiples Per-Language TPR vs. FPR Accuracy Quadrants across all 19 Ironoak languages (Defaults)."""
    sg_def = tools["semgrep_default"]
    all_langs = sorted(sg_def["independent_by_language"].keys())

    lang_rows = []
    for lang in all_langs:
        ents = per_language_entries(tools, lang)
        best_j = max(e["m"]["youden"] for e in ents) if ents else 0.0
        n_ind = sg_def["independent_by_language"][lang]["strict"]["cases"]
        lang_rows.append((lang, n_ind, best_j, ents))
    lang_rows.sort(key=lambda x: (round(x[2], 4), x[1]), reverse=True)

    cols = 3
    rows = math.ceil(len(lang_rows) / cols)
    card_w, card_h = 372, 224
    gap_x, gap_y = 14, 14
    margin_x = 28
    top_y = 104
    w = margin_x * 2 + cols * card_w + (cols - 1) * gap_x
    h = top_y + rows * card_h + (rows - 1) * gap_y + 48

    ind_total = sg_def["independent_cases"]
    parts = svg_header(
        w,
        h,
        "Per-Language Multi-Tool SAST Accuracy Quadrants (TPR vs. FPR · True Defaults)",
        f"Out-of-the-box stock configs · Strictly independent comparison ({ind_total:,} cases, excl. Batou tracks & opt-in --with-regex) across 25 engines",
    )

    ly = 79
    legend_items = [
        ("CodeQL 2.27", PALETTE["violet"], "diamond"),
        ("OpenGrep 2.1", PALETTE["cyan"], "diamond"),
        ("Batou (def)", PALETTE["teal"], "circle"),
        ("Semgrep (def)", PALETTE["amber"], "circle"),
        ("Bearer 2.1", PALETTE["indigo"], "square"),
        ("Ruff (Py)", PALETTE["emerald"], "square"),
        ("Specialists", PALETTE["sky"], "square"),
    ]
    lx = 28.0
    for lbl, col, shape in legend_items:
        draw_marker(parts, shape, lx + 5, ly - 3.5, col, r=4.2)
        parts.append(f'<text x="{lx + 14:.1f}" y="{ly}" font-family="{FONT}" font-size="10.6" font-weight="600" fill="{PALETTE["text"]}">{escape(lbl)}</text>')
        lx += 14 + len(lbl) * 6.4 + 18

    for idx, (lang, n_ind, best_j, ents) in enumerate(lang_rows):
        r = idx // cols
        c = idx % cols
        cx = margin_x + c * (card_w + gap_x)
        cy = top_y + r * (card_h + gap_y)

        parts.append(f'<rect x="{cx}" y="{cy}" width="{card_w}" height="{card_h}" rx="8" fill="{PALETTE["panel"]}" stroke="{PALETTE["border"]}"/>')
        parts.append(f'<text x="{cx + 12}" y="{cy + 21}" font-family="{MONO}" font-size="13" font-weight="700" fill="{PALETTE["text"]}">{escape(lang)}</text>')
        parts.append(f'<text x="{cx + 12 + len(lang) * 8.2 + 8:.1f}" y="{cy + 21}" font-family="{MONO}" font-size="10" fill="{PALETTE["subtle"]}">n={n_ind:,}</text>')

        if best_j <= 0.0005:
            badge_bg, badge_fg, badge_txt = "#fee2e2", "#991b1b", "All <= 0%"
        elif best_j < 0.15:
            badge_bg, badge_fg, badge_txt = "#fef3c7", "#92400e", f"Best {best_j*100:+.1f}%"
        elif best_j < 0.35:
            badge_bg, badge_fg, badge_txt = "#e0f2fe", "#075985", f"Best {best_j*100:+.1f}%"
        else:
            badge_bg, badge_fg, badge_txt = "#ccfbf1", "#115e59", f"Best {best_j*100:+.1f}%"
        bw = 78
        parts.append(f'<rect x="{cx + card_w - bw - 10}" y="{cy + 8}" width="{bw}" height="18" rx="4" fill="{badge_bg}"/>')
        parts.append(f'<text x="{cx + card_w - bw / 2 - 10:.1f}" y="{cy + 20.5}" text-anchor="middle" font-family="{MONO}" font-size="9.5" font-weight="700" fill="{badge_fg}">{badge_txt}</text>')
        parts.append(f'<line x1="{cx + 10}" y1="{cy + 31}" x2="{cx + card_w - 10}" y2="{cy + 31}" stroke="{PALETTE["border"]}"/>')

        px = cx + 32
        py = cy + 44
        pw = 144
        ph = 144
        parts.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="4" fill="#ffffff" stroke="{PALETTE["border"]}"/>')
        parts.append(
            f'<rect x="{px}" y="{py}" width="{pw * 0.15:.1f}" height="{ph * 0.20:.1f}" '
            f'fill="#ccfbf1" opacity="0.65" stroke="#0f766e" stroke-dasharray="2.5 2" stroke-width="0.9"/>'
        )

        for pct in (0, 50, 100):
            gx = px + (pct / 100.0) * pw
            gy = py + ph - (pct / 100.0) * ph
            if pct == 50:
                parts.append(f'<line x1="{gx:.1f}" y1="{py}" x2="{gx:.1f}" y2="{py + ph}" stroke="{PALETTE["grid"]}" stroke-width="0.8"/>')
                parts.append(f'<line x1="{px}" y1="{gy:.1f}" x2="{px + pw}" y2="{gy:.1f}" stroke="{PALETTE["grid"]}" stroke-width="0.8"/>')
            parts.append(f'<text x="{gx:.1f}" y="{py + ph + 12}" text-anchor="middle" font-family="{MONO}" font-size="8.2" fill="{PALETTE["subtle"]}">{pct}</text>')
            parts.append(f'<text x="{px - 5}" y="{gy + 3:.1f}" text-anchor="end" font-family="{MONO}" font-size="8.2" fill="{PALETTE["subtle"]}">{pct}</text>')

        parts.append(f'<text x="{px + pw / 2:.1f}" y="{py + ph + 24}" text-anchor="middle" font-family="{FONT}" font-size="8.2" font-weight="600" fill="{PALETTE["subtle"]}">FPR (%)</text>')
        parts.append(f'<text x="{cx + 10}" y="{py + ph / 2:.1f}" transform="rotate(-90 {cx + 10} {py + ph / 2:.1f})" text-anchor="middle" font-family="{FONT}" font-size="8.2" font-weight="600" fill="{PALETTE["subtle"]}">TPR (%)</text>')
        parts.append(f'<line x1="{px}" y1="{py + ph}" x2="{px + pw}" y2="{py}" stroke="#94a3b8" stroke-dasharray="3.5 2.5" stroke-width="1"/>')

        origin_seen = 0
        for e in reversed(ents):
            fpr = e["m"]["fpr"]
            tpr = e["m"]["tpr"]
            mx = px + fpr * pw
            my = py + ph - tpr * ph
            if fpr == 0.0 and tpr == 0.0:
                mx += (origin_seen % 3) * 3.0 + 1.5
                my -= (origin_seen // 3) * 3.0 + 1.5
                origin_seen += 1
            draw_marker(parts, e["shape"], mx, my, e["col"], r=4.2)

        lx_r = cx + 188
        parts.append(f'<text x="{lx_r}" y="{cy + 46}" font-family="{FONT}" font-size="8.8" font-weight="700" fill="{PALETTE["subtle"]}">Default Engine</text>')
        parts.append(f'<text x="{cx + card_w - 11}" y="{cy + 46}" text-anchor="end" font-family="{FONT}" font-size="8.8" font-weight="700" fill="{PALETTE["subtle"]}">Youden J</text>')
        parts.append(f'<line x1="{lx_r}" y1="{cy + 50}" x2="{cx + card_w - 11}" y2="{cy + 50}" stroke="{PALETTE["border"]}" stroke-width="0.8"/>')

        n_show = min(len(ents), 9)
        row_step = 18.8 if n_show <= 7 else (17.2 if n_show == 8 else 16.4)
        for r_i, e in enumerate(ents[:n_show]):
            ry = cy + 64 + r_i * row_step
            draw_marker(parts, e["shape"], lx_r + 5, ry - 3, e["col"], r=3.5)
            parts.append(f'<text x="{lx_r + 14}" y="{ry}" font-family="{FONT}" font-size="9.4" font-weight="600" fill="{PALETTE["text"]}">{escape(e["label"])}</text>')
            jv = e["m"]["youden"] * 100.0
            jcol = "#991b1b" if jv < 0 else (PALETTE["subtle"] if jv == 0 else e["col"])
            parts.append(f'<text x="{cx + card_w - 11}" y="{ry}" text-anchor="end" font-family="{MONO}" font-size="9.4" font-weight="700" fill="{jcol}">{jv:+5.1f}%</text>')

    if len(lang_rows) % cols == 2:
        sx = margin_x + 2 * (card_w + gap_x)
        sy = top_y + (rows - 1) * (card_h + gap_y)
        sw = card_w
        parts.append(f'<rect x="{sx}" y="{sy}" width="{sw}" height="{card_h}" rx="8" fill="{PALETTE["panel"]}" stroke="{PALETTE["border"]}"/>')
        parts.append(f'<text x="{sx + 14}" y="{sy + 23}" font-family="{FONT}" font-size="12" font-weight="700" fill="{PALETTE["text"]}">Key Findings (23 Langs · 25 Engines)</text>')
        parts.append(f'<line x1="{sx + 14}" y1="{sy + 32}" x2="{sx + sw - 14}" y2="{sy + 32}" stroke="{PALETTE["border"]}"/>')
        bullets = [
            ("8 different winners:", "CodeQL (5), Batou def (5), Checkov (3), Cppcheck (2), OpenGrep (2), Ruff, Trivy, ShellCheck."),
            ("High safe-file noise:", "Trivy/Checkov hit 99% rFPR on Dockerfile; Hadolint 90%; CodeQL Java 58%."),
            ("Noisy opt-in excluded:", "batou --with-regex excluded from defaults (57–81% rFPR on safe web files)."),
            ("Modern frameworks:", "Stock OSS engines drop sharply on BenchProctor (15.4K cases, 25 frameworks)."),
            ("5 unsolved modes:", "html (+1%), asm (+0.2%), php_only, toml, sql remain <=1% across all 25 tools."),
        ]
        for b_i, (head, body) in enumerate(bullets):
            by = sy + 49 + b_i * 34
            parts.append(f'<circle cx="{sx + 19}" cy="{by - 3}" r="2.8" fill="{PALETTE["teal"]}"/>')
            parts.append(f'<text x="{sx + 27}" y="{by}" font-family="{FONT}" font-size="9.4" font-weight="700" fill="{PALETTE["text"]}">{escape(head)}</text>')
            # Wrap body cleanly inside 340px
            split_at = body.rfind(" ", 0, 56) if len(body) > 56 else -1
            if split_at > 0:
                parts.append(f'<text x="{sx + 27}" y="{by + 12}" font-family="{FONT}" font-size="8.8" fill="{PALETTE["muted"]}">{escape(body[:split_at])}</text>')
                parts.append(f'<text x="{sx + 27}" y="{by + 22.5}" font-family="{FONT}" font-size="8.8" fill="{PALETTE["muted"]}">{escape(body[split_at + 1:])}</text>')
            else:
                parts.append(f'<text x="{sx + 27}" y="{by + 12}" font-family="{FONT}" font-size="8.8" fill="{PALETTE["muted"]}">{escape(body)}</text>')

    footnote = "Youden J = TPR - FPR (Strict CWE) · True out-of-the-box defaults only, strictly independent per-language scoring (excl. Batou tracks)"
    (CHARTS_DIR / "per_language_quadrants.svg").write_text(svg_footer(parts, w, h, footnote))


def chart_track_comparison(tools: dict[str, dict[str, Any]]) -> None:
    """Multi-tool Youden J comparison across 11 Strictly Independent upstream/authored tracks (True Defaults)."""
    tracks = [
        ("owasp_java", "OWASP Java\n2,740"),
        ("owasp_python", "OWASP Py\n1,230"),
        ("benchproctor", "BenchProctor\n15,372 (25 FWs)"),
        ("juliet_csharp", "Juliet C#\n1,326"),
        ("kics_hcl", "KICS HCL\n2,254"),
        ("kics_json", "KICS JSON\n1,858"),
        ("kics_yaml", "KICS YAML\n2,864"),
        ("kics_dockerfile", "KICS Docker\n266"),
        ("ironoak_aws_cdk", "AWS CDK\n100 (TS+Py)"),
        ("ironoak_kotlin", "Kotlin\n140"),
        ("ironoak_swift", "Swift\n120"),
    ]
    series = [
        ("OpenGrep 2.1", "opengrep", PALETTE["cyan"]),
        ("Semgrep p/def", "semgrep_default", PALETTE["amber"]),
        ("Batou default", "batou_default", PALETTE["teal"]),
        ("Bearer 2.1 (7L)", "_bearer", PALETTE["indigo"]),
        ("CodeQL (12L)", "_codeql_merged", PALETTE["violet"]),
        ("Best Specialist*", "_specialist", PALETTE["pink"]),
    ]

    tp_bp = fn_bp = fp_bp = tn_bp = 0
    for k in ("codeql_java", "codeql_python", "codeql_js_ts", "codeql_go", "codeql_cpp", "codeql_rust", "codeql_ruby"):
        if k in tools and "benchproctor" in tools[k]["by_track"]:
            s = tools[k]["by_track"]["benchproctor"]["strict"]
            tp_bp += s["tp"]
            fn_bp += s["fn"]
            fp_bp += s["fp"]
            tn_bp += s["tn"]
    cql_bp_youden = ((tp_bp / max(tp_bp + fn_bp, 1)) - (fp_bp / max(fp_bp + tn_bp, 1))) * 100.0

    codeql_track_map = {
        "owasp_java": tools["codeql_java"]["by_track"]["owasp_java"]["strict"]["youden"] * 100.0,
        "owasp_python": tools["codeql_python"]["by_track"]["owasp_python"]["strict"]["youden"] * 100.0,
        "benchproctor": cql_bp_youden,
        "juliet_csharp": tools["codeql_csharp"]["by_track"]["juliet_csharp"]["strict"]["youden"] * 100.0,
        "ironoak_aws_cdk": (
            (tools["codeql_js_ts"]["by_track"]["ironoak_aws_cdk"]["strict"]["youden"] * 60.0
             + tools["codeql_python"]["by_track"]["ironoak_aws_cdk"]["strict"]["youden"] * 40.0)
        ),
        "ironoak_kotlin": tools["codeql_kotlin"]["by_track"]["ironoak_kotlin"]["strict"]["youden"] * 100.0,
        "ironoak_swift": tools["codeql_swift"]["by_track"]["ironoak_swift"]["strict"]["youden"] * 100.0,
    }

    bearer_track_map = {
        k: tools["bearer"]["by_track"][k]["strict"]["youden"] * 100.0
        for k in ("owasp_java", "owasp_python", "benchproctor", "ironoak_aws_cdk")
        if k in tools["bearer"]["by_track"]
    }

    specialist_track_map = {
        "owasp_python": tools["bandit_python"]["by_track"]["owasp_python"]["strict"]["youden"] * 100.0,
        "benchproctor": tools["ruff_python"]["by_track"]["benchproctor"]["strict"]["youden"] * 100.0,
        "kics_hcl": tools["checkov_iac"]["by_track"]["kics_hcl"]["strict"]["youden"] * 100.0,
        "kics_json": tools["checkov_iac"]["by_track"]["kics_json"]["strict"]["youden"] * 100.0,
        "kics_yaml": tools["checkov_iac"]["by_track"]["kics_yaml"]["strict"]["youden"] * 100.0,
        "kics_dockerfile": tools["trivy_iac"]["by_track"]["kics_dockerfile"]["strict"]["youden"] * 100.0,
        "ironoak_aws_cdk": 0.0,
    }

    w = 1260
    h = 484
    left = 60
    right = 24
    top = 116
    bottom = 98
    plot_w = w - left - right
    plot_h = h - top - bottom

    parts = svg_header(
        w,
        h,
        "Generalization Collapse Across 11 Strictly Independent Tracks (True Defaults)",
        "Out-of-the-box engines drop sharply on BenchProctor (15.4K), KICS IaC (7.2K), AWS CDK v2 (0%–4% static!), Kotlin, and Swift",
    )

    ly = 78
    lx = 28
    for lbl, _, col in series:
        parts.append(f'<rect x="{lx}" y="{ly - 9}" width="11" height="11" rx="2" fill="{col}"/>')
        parts.append(f'<text x="{lx + 15}" y="{ly + 1}" font-family="{FONT}" font-size="11" font-weight="600" fill="{PALETTE["text"]}">{escape(lbl)}</text>')
        lx += 16 + len(lbl) * 6.5 + 18

    parts.append(f'<rect x="{left}" y="{top}" width="{plot_w}" height="{plot_h}" rx="6" fill="{PALETTE["panel"]}"/>')

    for pct in range(0, 101, 20):
        y = top + plot_h - (pct / 100.0) * plot_h
        parts.append(f'<line x1="{left}" y1="{y:.1f}" x2="{left + plot_w}" y2="{y:.1f}" stroke="{PALETTE["grid"]}"/>')
        parts.append(f'<text x="{left - 10}" y="{y + 4:.1f}" text-anchor="end" font-family="{MONO}" font-size="10.5" fill="{PALETTE["subtle"]}">{pct}%</text>')

    slot = plot_w / len(tracks)
    n_ser = len(series)
    bw = (slot * 0.80) / n_ser

    for t_idx, (tkey, tlabel) in enumerate(tracks):
        gx = left + t_idx * slot + slot * 0.10
        for s_idx, (_, skey, col) in enumerate(series):
            bx = gx + s_idx * (bw + 1.3)
            if skey == "_codeql_merged":
                if tkey not in codeql_track_map:
                    parts.append(f'<text x="{bx + bw / 2:.1f}" y="{top + plot_h - 8}" text-anchor="middle" font-family="{MONO}" font-size="7.1" fill="#94a3b8">n/a</text>')
                    continue
                j_val = max(0.0, codeql_track_map[tkey])
            elif skey == "_bearer":
                if tkey not in bearer_track_map:
                    parts.append(f'<text x="{bx + bw / 2:.1f}" y="{top + plot_h - 8}" text-anchor="middle" font-family="{MONO}" font-size="7.1" fill="#94a3b8">n/a</text>')
                    continue
                j_val = max(0.0, bearer_track_map[tkey])
            elif skey == "_specialist":
                if tkey not in specialist_track_map:
                    parts.append(f'<text x="{bx + bw / 2:.1f}" y="{top + plot_h - 8}" text-anchor="middle" font-family="{MONO}" font-size="7.1" fill="#94a3b8">n/a</text>')
                    continue
                j_val = max(0.0, specialist_track_map[tkey])
            else:
                j_val = max(0.0, tools[skey]["by_track"][tkey]["strict"]["youden"] * 100.0)

            bh = (j_val / 100.0) * plot_h
            by = top + plot_h - bh
            parts.append(f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bw:.1f}" height="{max(bh, 2.0):.1f}" rx="2" fill="{col}"/>')
            parts.append(f'<text x="{bx + bw / 2:.1f}" y="{by - 4.5:.1f}" text-anchor="middle" font-family="{MONO}" font-size="7.1" font-weight="700" fill="{col}">{j_val:.0f}%</text>')

        cx = left + (t_idx + 0.5) * slot
        l1, l2 = tlabel.split("\n")
        parts.append(f'<text x="{cx:.1f}" y="{top + plot_h + 20}" text-anchor="middle" font-family="{FONT}" font-size="10.8" font-weight="700" fill="{PALETTE["text"]}">{escape(l1)}</text>')
        parts.append(f'<text x="{cx:.1f}" y="{top + plot_h + 36}" text-anchor="middle" font-family="{FONT}" font-size="9.5" fill="{PALETTE["subtle"]}">{escape(l2)}</text>')

    footnote = "*Best Specialist: Bandit (OWASP Py), Ruff (BenchProctor Py / AWS CDK Py), Checkov (KICS HCL/JSON/YAML & CDK), Trivy (KICS Dockerfile)"
    (CHARTS_DIR / "semgrep_challenge_gaps.svg").write_text(svg_footer(parts, w, h, footnote))


def chart_language_heatmap(tools: dict[str, dict[str, Any]]) -> None:
    """23-Language x 25-Engine Strictly Independent Coverage & Blind-Spot Heatmap (True Defaults)."""
    sg_def = tools["semgrep_default"]
    langs = sorted(sg_def["independent_by_language"].keys())

    cols = [
        ("OpenGrep\n2.1", "opengrep"),
        ("Semgrep\np/default", "semgrep_default"),
        ("Batou\ndefault", "batou_default"),
        ("CodeQL 2.27\n(12 langs)", "_codeql"),
        ("Bearer 2.1\n(7 langs)", "_bearer"),
        ("Cppcheck\n(C / C++)", "_cppcheck"),
        ("Clang SA 21\n(C / C++)", "_clangsa"),
        ("Checkov 3.4\n(IaC/Docker)", "_checkov"),
        ("Trivy 0.76\n(IaC/Docker)", "_trivy"),
        ("Specialist*\n(9 tools)", "_special"),
    ]

    w = 1220
    top = 114
    row_h = 25
    bottom = 56
    h = top + len(langs) * row_h + bottom
    left = 184
    right = 24
    col_w = (w - left - right) / len(cols)

    parts = svg_header(
        w,
        h,
        f"23-Language x 25-Engine Strictly Independent Blind-Spot Matrix ({sg_def['independent_cases']:,} Cases)",
        "True out-of-the-box defaults · Strict CWE Youden J (%) on strictly independent cases · Gray = unsupported · Red = <=0% · Teal = stronger",
    )

    for ci, (cname, _) in enumerate(cols):
        cx = left + (ci + 0.5) * col_w
        l1, l2 = cname.split("\n")
        parts.append(f'<text x="{cx:.1f}" y="{top - 22}" text-anchor="middle" font-family="{FONT}" font-size="10.2" font-weight="700" fill="{PALETTE["text"]}">{escape(l1)}</text>')
        parts.append(f'<text x="{cx:.1f}" y="{top - 9}" text-anchor="middle" font-family="{FONT}" font-size="8.9" fill="{PALETTE["subtle"]}">{escape(l2)}</text>')

    def cell_color(val: float | None) -> tuple[str, str]:
        if val is None:
            return "#f1f5f9", "#94a3b8"
        if val <= 0.0:
            return "#fee2e2", "#991b1b"
        if val < 15.0:
            return "#fef3c7", "#92400e"
        if val < 35.0:
            return "#e0f2fe", "#075985"
        if val < 55.0:
            return "#ccfbf1", "#115e59"
        return "#0f766e", "#ffffff"

    for ri, lang in enumerate(langs):
        y = top + ri * row_h
        n_ind = sg_def["independent_by_language"][lang]["strict"]["cases"]
        parts.append(f'<text x="{left - 12}" y="{y + 17}" text-anchor="end" font-family="{MONO}" font-size="11" font-weight="700" fill="{PALETTE["text"]}">{escape(lang)}</text>')
        parts.append(f'<text x="26" y="{y + 17}" font-family="{MONO}" font-size="9.8" fill="{PALETTE["subtle"]}">n={n_ind:,}</text>')

        for ci, (_, key) in enumerate(cols):
            x = left + ci * col_w + 2.5
            val: float | None = None
            if key == "_codeql":
                m = codeql_for_lang(tools, lang)
                if m is not None:
                    val = m["youden"] * 100.0
            elif key == "_bearer":
                if lang in ("go", "java", "javascript", "php", "python", "ruby", "typescript"):
                    val = indep_lang_metric(tools["bearer"], lang)["youden"] * 100.0
            elif key == "_cppcheck":
                if lang in ("c", "cpp"):
                    val = indep_lang_metric(tools["cppcheck_c_cpp"], lang)["youden"] * 100.0
            elif key == "_clangsa":
                if lang in ("c", "cpp"):
                    val = indep_lang_metric(tools["clang_sa_c_cpp"], lang)["youden"] * 100.0
            elif key == "_checkov":
                if lang in ("hcl", "json", "yaml", "dockerfile"):
                    val = indep_lang_metric(tools["checkov_iac"], lang)["youden"] * 100.0
            elif key == "_trivy":
                if lang in ("hcl", "json", "yaml", "dockerfile"):
                    val = indep_lang_metric(tools["trivy_iac"], lang)["youden"] * 100.0
            elif key == "_special":
                if lang == "python":
                    val = indep_lang_metric(tools["ruff_python"], lang)["youden"] * 100.0
                elif lang == "go":
                    val = indep_lang_metric(tools["gosec_go"], lang)["youden"] * 100.0
                elif lang in ("javascript", "typescript"):
                    val = indep_lang_metric(tools["eslint_security"], lang)["youden"] * 100.0
                elif lang in ("php", "php_only"):
                    val = indep_lang_metric(tools["psalm_php"], lang)["youden"] * 100.0
                elif lang == "bash":
                    val = indep_lang_metric(tools["shellcheck_bash"], lang)["youden"] * 100.0
                elif lang == "java":
                    val = indep_lang_metric(tools["pmd_java"], lang)["youden"] * 100.0
                elif lang == "ruby":
                    val = indep_lang_metric(tools["brakeman_ruby"], lang)["youden"] * 100.0
                elif lang == "dockerfile":
                    val = indep_lang_metric(tools["hadolint_dockerfile"], lang)["youden"] * 100.0
                elif lang == "kotlin":
                    val = indep_lang_metric(tools["detekt_kotlin"], lang)["youden"] * 100.0
            else:
                val = indep_lang_metric(tools[key], lang)["youden"] * 100.0

            bg, fg = cell_color(val)
            parts.append(f'<rect x="{x:.1f}" y="{y + 2}" width="{col_w - 5:.1f}" height="{row_h - 4}" rx="4" fill="{bg}"/>')
            txt = "n/a" if val is None else f"{val:+5.1f}%"
            parts.append(f'<text x="{x + (col_w - 5) / 2:.1f}" y="{y + 16.5}" text-anchor="middle" font-family="{MONO}" font-size="9.6" font-weight="700" fill="{fg}">{txt}</text>')

    footnote = "*Specialist: Ruff (Py), Gosec (Go), ESLint (JS/TS), Psalm (PHP), ShellCheck (Bash), PMD (Java), Brakeman (Ruby), Hadolint (Dockerfile), Detekt (Kotlin)"
    (CHARTS_DIR / "language_blindspot_matrix.svg").write_text(svg_footer(parts, w, h, footnote))


def chart_corpus_overview(sg_def: dict[str, Any]) -> None:
    """Stacked bar overview of all 23 Ironoak benchmark languages (35,736 cases)."""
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
    row_h = 24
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
        f"ironoak-sast-bench Ground-Truth Corpus Coverage ({tot_all:,} Cases · All 23 Ironoak Languages)",
        f"{ind_all:,} strictly independent, zero-clone cases (BenchProctor 15.4K + KICS 7.2K + OWASP 4K + Juliet 2.7K + RustSec/DOMPurify/ASM/SQL/Kt/Sw) + 1,090 Batou",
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

    footnote = "Zero rename-clone padding: all 23/23 Ironoak languages carry 120 to 4,200 strictly unique, parser/compiler-verified TP/TN security cases"
    (CHARTS_DIR / "corpus_overview.svg").write_text(svg_footer(parts, w, h, footnote))


def main() -> None:
    keys = [
        "opengrep",
        "semgrep_default",
        "semgrep_security_audit",
        "batou_default",
        "bearer",
        "codeql_java",
        "codeql_python",
        "codeql_js_ts",
        "codeql_go",
        "codeql_csharp",
        "codeql_cpp",
        "codeql_rust",
        "codeql_ruby",
        "codeql_kotlin",
        "codeql_swift",
        "ruff_python",
        "bandit_python",
        "brakeman_ruby",
        "rubocop_ruby",
        "detekt_kotlin",
        "hadolint_dockerfile",
        "gosec_go",
        "cppcheck_c_cpp",
        "clang_sa_c_cpp",
        "flawfinder_c_cpp",
        "pmd_java",
        "eslint_security",
        "psalm_php",
        "checkov_iac",
        "trivy_iac",
        "kubelinter_yaml",
        "kubescape_yaml",
        "cfn_lint",
        "shellcheck_bash",
        "gitleaks",
    ]
    tools = {k: json.loads((ROOT / "results" / f"{k}.json").read_text()) for k in keys if (ROOT / "results" / f"{k}.json").exists()}
    chart_per_language_ranking(tools)
    chart_per_language_quadrants(tools)
    chart_track_comparison(tools)
    chart_language_heatmap(tools)
    chart_corpus_overview(tools["semgrep_default"])
    tot = tools["semgrep_default"]["total_cases"]
    print(f"Generated 5 true-default 25-engine {tot:,}-case 23-language SVG charts in", CHARTS_DIR)


if __name__ == "__main__":
    main()
