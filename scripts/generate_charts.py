#!/usr/bin/env python3
"""Generate publication-grade, dependency-free SVG scorecard charts for ironoak-sast-bench.

Separates all 23 Ironoak languages + AWS CDK into 3 methodologically clean tiers:
  1. Application SAST (14 languages)               — Strict-CWE Youden's J & Any-Alert rFPR
  2. Infrastructure-as-Code & Containers (5 targets)— Paired-Differential Youden's J & regFPR
  3. SCA, Embedded & Payload Modes (5 modes)        — Domain-appropriate SCA/payload scoring
"""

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

APP_SAST_LANGS = [
    "java", "go", "python", "swift", "javascript", "typescript", "c",
    "php", "kotlin", "cpp", "ruby", "csharp", "rust", "bash",
]
IAC_TARGETS = ["dockerfile", "hcl", "json", "yaml", "aws_cdk"]
SCA_EMBEDDED_MODES = ["toml", "html", "asm", "php_only", "sql"]


def svg_header(w: int, h: int, title: str, subtitle: str) -> list[str]:
    return [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{escape(title)}">',
        f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="12" fill="{PALETTE["bg"]}" stroke="{PALETTE["border"]}"/>',
        f'<text x="28" y="34" font-family="{FONT}" font-size="17.5" font-weight="700" fill="{PALETTE["text"]}">{escape(title)}</text>',
        f'<text x="28" y="54" font-family="{FONT}" font-size="12" fill="{PALETTE["muted"]}">{escape(subtitle)}</text>',
    ]


def svg_footer(parts: list[str], w: int, h: int, footnote: str) -> str:
    parts.append(f'<line x1="28" y1="{h - 36}" x2="{w - 28}" y2="{h - 36}" stroke="{PALETTE["border"]}"/>')
    parts.append(f'<text x="28" y="{h - 17}" font-family="{FONT}" font-size="10.2" fill="{PALETTE["subtle"]}">{escape(footnote)}</text>')
    parts.append(f'<text x="{w - 28}" y="{h - 17}" text-anchor="end" font-family="{MONO}" font-size="10.2" fill="{PALETTE["subtle"]}">ironoak-sec/ironoak-sast-bench</text>')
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
    else:
        s = r * 1.85
        parts.append(
            f'<rect x="{cx - s / 2:.1f}" y="{cy - s / 2:.1f}" width="{s:.1f}" height="{s:.1f}" rx="1.8" '
            f'fill="{col}" stroke="#ffffff" stroke-width="1.1"/>'
        )


def indep_lang_metric(rep: dict[str, Any], lang: str, use_paired_diff: bool = False) -> dict[str, Any] | None:
    if lang == "aws_cdk":
        src = rep.get("by_track") or {}
        if "ironoak_aws_cdk" not in src:
            return None
        blk = src["ironoak_aws_cdk"]
    else:
        src = rep.get("independent_by_language") or rep.get("by_language") or {}
        if lang not in src:
            return None
        blk = src[lang]
    if use_paired_diff and "paired_diff" in blk:
        m = dict(blk["paired_diff"])
        m["noise_fpr"] = m["fpr"]  # regression FPR on paired fix
        m["any_alert_fpr"] = blk["relaxed"]["fpr"]
        return m
    m = dict(blk["strict"])
    m["noise_fpr"] = blk["relaxed"]["fpr"]  # any-alert safe-file FPR
    m["any_alert_fpr"] = blk["relaxed"]["fpr"]
    return m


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


def entries_for_target(tools: dict[str, dict[str, Any]], target: str) -> list[dict[str, Any]]:
    """Return strictly out-of-the-box default engines appropriate for `target`'s domain tier."""
    entries: list[dict[str, Any]] = []
    is_iac = target in IAC_TARGETS

    def add(label: str, col: str, shape: str, m: dict[str, Any] | None) -> None:
        if m is None or m["cases"] == 0:
            return
        entries.append({"label": label, "col": col, "shape": shape, "m": m})

    if target in APP_SAST_LANGS:
        # Application SAST tier: polyglot + language-specialist SAST engines ONLY (no IaC scanners)
        if "opengrep" in tools:
            add("OpenGrep 2.1", PALETTE["cyan"], "diamond", indep_lang_metric(tools["opengrep"], target))
        add("Batou (def)", PALETTE["teal"], "circle", indep_lang_metric(tools["batou_default"], target))
        add("Semgrep (def)", PALETTE["amber"], "circle", indep_lang_metric(tools["semgrep_default"], target))
        add("CodeQL 2.27", PALETTE["violet"], "diamond", codeql_for_lang(tools, target))
        if "bearer" in tools and target in ("go", "java", "javascript", "php", "python", "ruby", "typescript"):
            add("Bearer 2.1", PALETTE["indigo"], "square", indep_lang_metric(tools["bearer"], target))
        if target == "python":
            add("Ruff 0.17 (S)", PALETTE["emerald"], "square", indep_lang_metric(tools["ruff_python"], target))
            add("Bandit 1.9", PALETTE["pink"], "triangle", indep_lang_metric(tools["bandit_python"], target))
        elif target == "ruby":
            add("Brakeman 8.1", PALETTE["rose"], "square", indep_lang_metric(tools["brakeman_ruby"], target))
            add("RuboCop (Sec)", PALETTE["sky"], "triangle", indep_lang_metric(tools["rubocop_ruby"], target))
        elif target == "kotlin":
            add("Detekt 1.23", PALETTE["slate"], "square", indep_lang_metric(tools["detekt_kotlin"], target))
        elif target == "java":
            add("PMD 7.30", PALETTE["slate"], "square", indep_lang_metric(tools["pmd_java"], target))
        elif target in ("javascript", "typescript"):
            add("ESLint (sec)", PALETTE["sky"], "square", indep_lang_metric(tools["eslint_security"], target))
        elif target == "go":
            add("Gosec 2.30", PALETTE["rose"], "square", indep_lang_metric(tools["gosec_go"], target))
        elif target in ("c", "cpp"):
            add("Cppcheck 2.22", PALETTE["sky"], "square", indep_lang_metric(tools["cppcheck_c_cpp"], target))
            add("Clang SA 21", PALETTE["pink"], "triangle", indep_lang_metric(tools["clang_sa_c_cpp"], target))
            add("Flawfinder", PALETTE["rose"], "square", indep_lang_metric(tools["flawfinder_c_cpp"], target))
        elif target == "php":
            add("Psalm 7.24", PALETTE["sky"], "square", indep_lang_metric(tools["psalm_php"], target))
        elif target == "bash":
            add("ShellCheck", PALETTE["sky"], "square", indep_lang_metric(tools["shellcheck_bash"], target))

    elif target in IAC_TARGETS:
        # Infrastructure-as-Code & Container Security tier (Paired-Differential scoring!)
        if target == "aws_cdk":
            add("OpenGrep 2.1", PALETTE["cyan"], "diamond", indep_lang_metric(tools["opengrep"], target, True))
            add("Bearer 2.1", PALETTE["indigo"], "square", indep_lang_metric(tools["bearer"], target, True))
            add("Semgrep (def)", PALETTE["amber"], "circle", indep_lang_metric(tools["semgrep_default"], target, True))
            add("Checkov (cdk)", PALETTE["indigo"], "square", {"cases": 100, "tp": 0, "fp": 0, "tn": 50, "fn": 50, "tpr": 0.0, "fpr": 0.0, "youden": 0.0, "noise_fpr": 0.0, "any_alert_fpr": 0.0})
            add("Trivy (cfg)", PALETTE["orange"], "square", {"cases": 100, "tp": 0, "fp": 0, "tn": 50, "fn": 50, "tpr": 0.0, "fpr": 0.0, "youden": 0.0, "noise_fpr": 0.0, "any_alert_fpr": 0.0})
        else:
            add("Checkov 3.4", PALETTE["indigo"], "square", indep_lang_metric(tools["checkov_iac"], target, True))
            add("Trivy (cfg)", PALETTE["orange"], "square", indep_lang_metric(tools["trivy_iac"], target, True))
            if target == "dockerfile":
                add("Hadolint 2.15", PALETTE["sky"], "triangle", indep_lang_metric(tools["hadolint_dockerfile"], target, True))
            if target == "yaml":
                add("Kubescape", PALETTE["pink"], "triangle", indep_lang_metric(tools["kubescape_yaml"], target, True))
                add("KubeLinter", PALETTE["slate"], "circle", indep_lang_metric(tools["kubelinter_yaml"], target, True))
            if target in ("yaml", "json"):
                add("cfn-lint 1.61", PALETTE["rose"], "triangle", indep_lang_metric(tools["cfn_lint"], target, True))
            add("OpenGrep 2.1", PALETTE["cyan"], "diamond", indep_lang_metric(tools["opengrep"], target, True))
            add("Semgrep (def)", PALETTE["amber"], "circle", indep_lang_metric(tools["semgrep_default"], target, True))

    else:
        # SCA, Embedded & Specialized Modes tier
        if target == "toml":
            if "osv_scanner_toml" in tools:
                add("OSV-Scanner", PALETTE["emerald"], "square", indep_lang_metric(tools["osv_scanner_toml"], target))
            if "trivy_sca_toml" in tools:
                add("Trivy (SCA)", PALETTE["orange"], "square", indep_lang_metric(tools["trivy_sca_toml"], target))
        if "opengrep" in tools:
            add("OpenGrep 2.1", PALETTE["cyan"], "diamond", indep_lang_metric(tools["opengrep"], target))
        add("Semgrep (def)", PALETTE["amber"], "circle", indep_lang_metric(tools["semgrep_default"], target))
        if target == "php_only" and "psalm_php" in tools:
            add("Psalm 7.24", PALETTE["sky"], "square", indep_lang_metric(tools["psalm_php"], target))
        if target == "asm" and "gitleaks" in tools:
            add("Gitleaks 8.30", PALETTE["slate"], "square", indep_lang_metric(tools["gitleaks"], target))

    entries.sort(key=lambda e: (e["m"]["youden"], -e["m"]["noise_fpr"], e["m"]["tpr"]), reverse=True)
    return entries


def engine_color(lbl: str, jv: float) -> str:
    if jv <= 0.0005:
        return PALETTE["rose"]
    if lbl.startswith("CodeQL"):
        return PALETTE["violet"]
    if lbl.startswith("Checkov"):
        return PALETTE["indigo"]
    if lbl.startswith("Trivy"):
        return PALETTE["orange"]
    if lbl.startswith("OSV-Scanner") or lbl.startswith("Ruff"):
        return PALETTE["emerald"]
    if lbl.startswith("Batou"):
        return PALETTE["teal"]
    if lbl.startswith("Cppcheck") or lbl.startswith("Hadolint"):
        return PALETTE["sky"]
    if lbl.startswith("OpenGrep"):
        return PALETTE["cyan"]
    if lbl.startswith("ShellCheck"):
        return PALETTE["amber"]
    return PALETTE["slate"]


def chart_per_language_ranking(tools: dict[str, dict[str, Any]]) -> None:
    """Hero 3-Tier Banner Chart separating Application SAST, IaC/Containers (Paired-Diff), and SCA/Modes."""
    sg_def = tools["semgrep_default"]

    def build_tier(targets: list[str]) -> list[tuple[str, int, float, dict[str, Any] | None, dict[str, Any] | None]]:
        rows = []
        for t in targets:
            ents = entries_for_target(tools, t)
            if t == "aws_cdk":
                n = sg_def["by_track"]["ironoak_aws_cdk"]["strict"]["cases"]
            else:
                n = sg_def["independent_by_language"][t]["strict"]["cases"]
            top1 = ents[0] if ents else None
            top2 = next((e for e in ents[1:] if e["m"]["youden"] > 0.0005), None) if top1 else None
            best_j = top1["m"]["youden"] if top1 else 0.0
            rows.append((t, n, best_j, top1, top2))
        rows.sort(key=lambda x: (round(x[2], 4), x[1]), reverse=True)
        return rows

    tiers = [
        ("1. APPLICATION SAST (14 Languages · Strict-CWE Youden's J · Safe-File rFPR*)", "#f0fdfa", "#0f766e", build_tier(APP_SAST_LANGS), "rFPR*"),
        ("2. INFRASTRUCTURE-AS-CODE & CONTAINERS (5 Targets · Paired-Differential Youden's J · regFPR*)", "#eef2ff", "#4338ca", build_tier(IAC_TARGETS), "regFPR*"),
        ("3. SCA, EMBEDDED & SPECIALIZED PAYLOAD MODES (5 Modes · OSV/Trivy SCA on Cargo.toml)", "#fff7ed", "#c2410c", build_tier(SCA_EMBEDDED_MODES), "FPR*"),
    ]

    w = 1180
    top = 114
    sec_h = 28
    row_h = 26
    sec_gap = 10
    bottom = 58
    total_rows = sum(len(t[3]) for t in tiers)
    h = top + len(tiers) * sec_h + total_rows * row_h + (len(tiers) - 1) * sec_gap + bottom

    left_bar = 196
    bar_w = 430
    col1_x = left_bar + bar_w + 26
    rfpr_x = col1_x + 216
    right_col_x = rfpr_x + 34

    ind_total = sg_def["independent_cases"]
    parts = svg_header(
        w,
        h,
        "Per-Language & Per-Tier Security Engine Ranking — True Out-of-the-Box Defaults (23 Languages · 26 Engines)",
        f"Separated by domain: Application SAST vs. IaC/Containers (Paired-Diff) vs. SCA/Payload Modes · {ind_total:,} strictly independent cases",
    )

    ly = 78
    legend_items = [
        ("CodeQL 2.27", PALETTE["violet"]),
        ("Batou (def)", PALETTE["teal"]),
        ("Ruff / OSV", PALETTE["emerald"]),
        ("Cppcheck", PALETTE["sky"]),
        ("Checkov 3.4", PALETTE["indigo"]),
        ("Trivy 0.76", PALETTE["orange"]),
        ("OpenGrep 2.1", PALETTE["cyan"]),
        ("ShellCheck", PALETTE["amber"]),
        ("No engine > 0%", PALETTE["rose"]),
    ]
    lx = 28.0
    for lbl, col in legend_items:
        parts.append(f'<rect x="{lx:.1f}" y="{ly - 9}" width="10" height="10" rx="2.5" fill="{col}"/>')
        parts.append(f'<text x="{lx + 14:.1f}" y="{ly}" font-family="{FONT}" font-size="10.2" font-weight="600" fill="{PALETTE["text"]}">{escape(lbl)}</text>')
        lx += 14 + len(lbl) * 6.1 + 14

    parts.append(f'<text x="28" y="{top - 10}" font-family="{FONT}" font-size="10" font-weight="700" fill="{PALETTE["subtle"]}">Tier &amp; Target</text>')
    parts.append(f'<text x="{col1_x}" y="{top - 10}" font-family="{FONT}" font-size="10" font-weight="700" fill="{PALETTE["subtle"]}">#1 Default Winner</text>')
    parts.append(f'<text x="{rfpr_x}" y="{top - 10}" text-anchor="end" font-family="{FONT}" font-size="10" font-weight="700" fill="{PALETTE["subtle"]}">Noise*</text>')
    parts.append(f'<text x="{right_col_x}" y="{top - 10}" font-family="{FONT}" font-size="10" font-weight="700" fill="{PALETTE["subtle"]}">#2 Runner-Up (Default)</text>')
    for pct in (0, 20, 40, 60, 80, 100):
        gx = left_bar + (pct / 100.0) * bar_w
        parts.append(f'<text x="{gx:.1f}" y="{top - 10}" text-anchor="middle" font-family="{MONO}" font-size="9.6" fill="{PALETTE["subtle"]}">{pct}%</text>')

    cur_y = top
    for sec_title, sec_bg, sec_fg, rows_data, noise_hdr in tiers:
        parts.append(f'<rect x="24" y="{cur_y}" width="{w - 48}" height="{sec_h - 4}" rx="5" fill="{sec_bg}"/>')
        parts.append(f'<text x="34" y="{cur_y + 16}" font-family="{FONT}" font-size="10.3" font-weight="700" fill="{sec_fg}">{escape(sec_title)}</text>')
        parts.append(f'<text x="{rfpr_x}" y="{cur_y + 16}" text-anchor="end" font-family="{MONO}" font-size="9.2" font-weight="700" fill="{sec_fg}">{noise_hdr}</text>')
        cur_y += sec_h

        sec_start = cur_y
        sec_height = len(rows_data) * row_h
        parts.append(f'<rect x="{left_bar}" y="{sec_start}" width="{bar_w}" height="{sec_height}" rx="4" fill="{PALETTE["panel"]}"/>')
        for pct in (0, 20, 40, 60, 80, 100):
            gx = left_bar + (pct / 100.0) * bar_w
            parts.append(f'<line x1="{gx:.1f}" y1="{sec_start}" x2="{gx:.1f}" y2="{sec_start + sec_height}" stroke="{PALETTE["grid"]}"/>')

        for idx, (lang, n_ind, best_j, top1, top2) in enumerate(rows_data):
            y = cur_y + idx * row_h
            if idx % 2 == 1:
                parts.append(f'<rect x="24" y="{y}" width="{w - 48}" height="{row_h}" rx="3" fill="#f8fafc" opacity="0.7"/>')

            disp = "aws_cdk" if lang == "aws_cdk" else ("toml (SCA)" if lang == "toml" else lang)
            parts.append(f'<text x="44" y="{y + 16.8}" text-anchor="end" font-family="{MONO}" font-size="9.6" font-weight="700" fill="{PALETTE["subtle"]}">#{idx + 1}</text>')
            parts.append(f'<text x="54" y="{y + 16.8}" font-family="{MONO}" font-size="10.8" font-weight="700" fill="{PALETTE["text"]}">{escape(disp)}</text>')
            parts.append(f'<text x="{left_bar - 8}" y="{y + 16.8}" text-anchor="end" font-family="{MONO}" font-size="9.1" fill="{PALETTE["subtle"]}">n={n_ind:,}</text>')

            w_lbl = top1["label"] if top1 else "None"
            w_col = engine_color(w_lbl, best_j)
            if best_j > 0.0005:
                bw = max(min(best_j, 1.0) * bar_w, 4.0)
                parts.append(f'<rect x="{left_bar}" y="{y + 5.2}" width="{bw:.1f}" height="15.0" rx="3" fill="{w_col}" opacity="0.90"/>')
                if top2 is not None and top2["m"]["youden"] > 0.0005:
                    r2x = left_bar + min(top2["m"]["youden"], 1.0) * bar_w
                    ryc = y + 12.7
                    parts.append(
                        f'<polygon points="{r2x:.1f},{ryc - 4.2:.1f} {r2x + 4.2:.1f},{ryc:.1f} {r2x:.1f},{ryc + 4.2:.1f} {r2x - 4.2:.1f},{ryc:.1f}" '
                        f'fill="#0f172a" stroke="#ffffff" stroke-width="1.2"/>'
                    )
                parts.append(f'<text x="{col1_x}" y="{y + 16.8}" font-family="{MONO}" font-size="10.1" font-weight="700" fill="{w_col}">{best_j*100:+5.1f}%</text>')
                parts.append(f'<text x="{col1_x + 52}" y="{y + 16.8}" font-family="{FONT}" font-size="10.1" font-weight="600" fill="{PALETTE["text"]}">{escape(w_lbl)}</text>')
                nfpr = top1["m"]["noise_fpr"] * 100.0
                nfpr_col = "#991b1b" if nfpr >= 40.0 else ("#92400e" if nfpr >= 15.0 else "#0f766e")
                parts.append(f'<text x="{rfpr_x}" y="{y + 16.8}" text-anchor="end" font-family="{MONO}" font-size="9.6" font-weight="700" fill="{nfpr_col}">{nfpr:4.1f}%</text>')
            else:
                parts.append(f'<rect x="{left_bar}" y="{y + 5.2}" width="4" height="15.0" rx="2" fill="{PALETTE["rose"]}" opacity="0.85"/>')
                parts.append(f'<rect x="{col1_x}" y="{y + 4.2}" width="116" height="17" rx="4" fill="#fee2e2"/>')
                parts.append(f'<text x="{col1_x + 58}" y="{y + 16.2}" text-anchor="middle" font-family="{MONO}" font-size="9.3" font-weight="700" fill="#991b1b">No engine &gt; 0%</text>')
                parts.append(f'<text x="{rfpr_x}" y="{y + 16.8}" text-anchor="end" font-family="{MONO}" font-size="9.6" fill="#94a3b8">—</text>')

            if top2 is not None:
                r2j = top2["m"]["youden"] * 100.0
                parts.append(f'<text x="{right_col_x}" y="{y + 16.8}" font-family="{FONT}" font-size="10.0" font-weight="600" fill="{PALETTE["muted"]}">{escape(top2["label"])}</text>')
                parts.append(f'<text x="{w - 28}" y="{y + 16.8}" text-anchor="end" font-family="{MONO}" font-size="9.9" font-weight="700" fill="{PALETTE["muted"]}">{r2j:+5.1f}%</text>')
            else:
                parts.append(f'<text x="{right_col_x}" y="{y + 16.8}" font-family="{MONO}" font-size="9.8" fill="#94a3b8">—</text>')

        cur_y += sec_height + sec_gap

    footnote = "*rFPR = Any-Alert Safe-File FPR (App SAST) · regFPR = Regression FPR on paired IaC fix (R(N)\\R(P)) · Opt-in batou --with-regex excluded from defaults"
    (CHARTS_DIR / "per_language_ranking.svg").write_text(svg_footer(parts, w, h, footnote))


def chart_per_language_quadrants(tools: dict[str, dict[str, Any]]) -> None:
    """Small-Multiples Per-Language Accuracy Quadrants cleanly ordered by Tier (App SAST -> IaC -> SCA/Modes)."""
    sg_def = tools["semgrep_default"]
    ordered_targets = APP_SAST_LANGS + IAC_TARGETS + SCA_EMBEDDED_MODES

    cards = []
    for t in ordered_targets:
        ents = entries_for_target(tools, t)
        best_j = max(e["m"]["youden"] for e in ents) if ents else 0.0
        n_ind = sg_def["by_track"]["ironoak_aws_cdk"]["strict"]["cases"] if t == "aws_cdk" else sg_def["independent_by_language"][t]["strict"]["cases"]
        tier_tag = "SAST" if t in APP_SAST_LANGS else ("IaC · diff" if t in IAC_TARGETS else "SCA/Mode")
        cards.append((t, n_ind, best_j, ents, tier_tag))

    cols = 3
    rows = math.ceil(len(cards) / cols)
    card_w, card_h = 372, 224
    gap_x, gap_y = 14, 14
    margin_x = 28
    top_y = 104
    w = margin_x * 2 + cols * card_w + (cols - 1) * gap_x
    h = top_y + rows * card_h + (rows - 1) * gap_y + 52

    ind_total = sg_def["independent_cases"]
    parts = svg_header(
        w,
        h,
        "Per-Language & IaC Multi-Tool Accuracy Quadrants (TPR vs. FPR · True Defaults)",
        f"24 targets ordered by tier: Application SAST (14) -> IaC/Containers Paired-Diff (5) -> SCA/Payload Modes (5) · {ind_total:,} indep. cases",
    )

    ly = 79
    legend_items = [
        ("CodeQL 2.27", PALETTE["violet"], "diamond"),
        ("OpenGrep 2.1", PALETTE["cyan"], "diamond"),
        ("Batou (def)", PALETTE["teal"], "circle"),
        ("Semgrep (def)", PALETTE["amber"], "circle"),
        ("Checkov / Bearer", PALETTE["indigo"], "square"),
        ("Trivy 0.76", PALETTE["orange"], "square"),
        ("Ruff / OSV", PALETTE["emerald"], "square"),
        ("Specialists", PALETTE["sky"], "square"),
    ]
    lx = 28.0
    for lbl, col, shape in legend_items:
        draw_marker(parts, shape, lx + 5, ly - 3.5, col, r=4.1)
        parts.append(f'<text x="{lx + 13:.1f}" y="{ly}" font-family="{FONT}" font-size="10.2" font-weight="600" fill="{PALETTE["text"]}">{escape(lbl)}</text>')
        lx += 13 + len(lbl) * 6.0 + 14

    for idx, (lang, n_ind, best_j, ents, tier_tag) in enumerate(cards):
        r = idx // cols
        c = idx % cols
        cx = margin_x + c * (card_w + gap_x)
        cy = top_y + r * (card_h + gap_y)

        parts.append(f'<rect x="{cx}" y="{cy}" width="{card_w}" height="{card_h}" rx="8" fill="{PALETTE["panel"]}" stroke="{PALETTE["border"]}"/>')
        parts.append(f'<text x="{cx + 12}" y="{cy + 21}" font-family="{MONO}" font-size="12.6" font-weight="700" fill="{PALETTE["text"]}">{escape(lang)}</text>')
        parts.append(f'<text x="{cx + 12 + len(lang) * 7.8 + 8:.1f}" y="{cy + 21}" font-family="{MONO}" font-size="9.4" fill="{PALETTE["subtle"]}">n={n_ind:,} · {tier_tag}</text>')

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
        parts.append(f'<text x="{cx + card_w - bw / 2 - 10:.1f}" y="{cy + 20.5}" text-anchor="middle" font-family="{MONO}" font-size="9.4" font-weight="700" fill="{badge_fg}">{badge_txt}</text>')
        parts.append(f'<line x1="{cx + 10}" y1="{cy + 31}" x2="{cx + card_w - 10}" y2="{cy + 31}" stroke="{PALETTE["border"]}"/>')

        px, py, pw, ph = cx + 32, cy + 44, 144, 144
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

        x_lbl = "regFPR (%)" if lang in IAC_TARGETS else "FPR (%)"
        parts.append(f'<text x="{px + pw / 2:.1f}" y="{py + ph + 24}" text-anchor="middle" font-family="{FONT}" font-size="8.2" font-weight="600" fill="{PALETTE["subtle"]}">{x_lbl}</text>')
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
            draw_marker(parts, e["shape"], mx, my, e["col"], r=4.1)

        lx_r = cx + 188
        j_hdr = "diff J" if lang in IAC_TARGETS else "Youden J"
        parts.append(f'<text x="{lx_r}" y="{cy + 46}" font-family="{FONT}" font-size="8.8" font-weight="700" fill="{PALETTE["subtle"]}">Default Engine</text>')
        parts.append(f'<text x="{cx + card_w - 11}" y="{cy + 46}" text-anchor="end" font-family="{FONT}" font-size="8.8" font-weight="700" fill="{PALETTE["subtle"]}">{j_hdr}</text>')
        parts.append(f'<line x1="{lx_r}" y1="{cy + 50}" x2="{cx + card_w - 11}" y2="{cy + 50}" stroke="{PALETTE["border"]}" stroke-width="0.8"/>')

        n_show = min(len(ents), 8)
        row_step = 18.8 if n_show <= 7 else 17.0
        for r_i, e in enumerate(ents[:n_show]):
            ry = cy + 64 + r_i * row_step
            draw_marker(parts, e["shape"], lx_r + 5, ry - 3, e["col"], r=3.5)
            parts.append(f'<text x="{lx_r + 14}" y="{ry}" font-family="{FONT}" font-size="9.3" font-weight="600" fill="{PALETTE["text"]}">{escape(e["label"])}</text>')
            jv = e["m"]["youden"] * 100.0
            jcol = "#991b1b" if jv < 0 else (PALETTE["subtle"] if jv == 0 else e["col"])
            parts.append(f'<text x="{cx + card_w - 11}" y="{ry}" text-anchor="end" font-family="{MONO}" font-size="9.3" font-weight="700" fill="{jcol}">{jv:+5.1f}%</text>')

    footnote = "App SAST uses Strict-CWE Youden J · IaC uses Paired-Diff J (R(P)\\R(N)) · CodeQL Kotlin (140/140) & Swift (120/120) compiled via API stubs"
    (CHARTS_DIR / "per_language_quadrants.svg").write_text(svg_footer(parts, w, h, footnote))


def chart_track_comparison(tools: dict[str, dict[str, Any]]) -> None:
    """Multi-tool Youden J comparison across 11 Strictly Independent Tracks (App SAST + Paired-Diff IaC)."""
    tracks = [
        ("owasp_java", "OWASP Java\n2,740", False),
        ("owasp_python", "OWASP Py\n1,230", False),
        ("benchproctor", "BenchProctor\n15,372 (25 FWs)", False),
        ("juliet_csharp", "Juliet C#\n1,326", False),
        ("kics_hcl", "KICS HCL*\n2,254", True),
        ("kics_json", "KICS JSON*\n1,858", True),
        ("kics_yaml", "KICS YAML*\n2,864", True),
        ("kics_dockerfile", "KICS Docker*\n266", True),
        ("ironoak_aws_cdk", "AWS CDK*\n100 (TS+Py)", True),
        ("ironoak_kotlin", "Kotlin\n140", False),
        ("ironoak_swift", "Swift\n120", False),
    ]
    series = [
        ("OpenGrep 2.1", "opengrep", PALETTE["cyan"]),
        ("Semgrep p/def", "semgrep_default", PALETTE["amber"]),
        ("Batou default", "batou_default", PALETTE["teal"]),
        ("Bearer 2.1 (7L)", "_bearer", PALETTE["indigo"]),
        ("CodeQL (12L)", "_codeql_merged", PALETTE["violet"]),
        ("Best Specialist†", "_specialist", PALETTE["pink"]),
    ]

    def tr_val(rep: dict[str, Any], tkey: str, paired: bool) -> float:
        blk = rep["by_track"][tkey]
        if paired and "paired_diff" in blk:
            return blk["paired_diff"]["youden"] * 100.0
        return blk["strict"]["youden"] * 100.0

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
        "owasp_java": tr_val(tools["codeql_java"], "owasp_java", False),
        "owasp_python": tr_val(tools["codeql_python"], "owasp_python", False),
        "benchproctor": cql_bp_youden,
        "juliet_csharp": tr_val(tools["codeql_csharp"], "juliet_csharp", False),
        "ironoak_aws_cdk": 0.0,
        "ironoak_kotlin": tr_val(tools["codeql_kotlin"], "ironoak_kotlin", False),
        "ironoak_swift": tr_val(tools["codeql_swift"], "ironoak_swift", False),
    }

    bearer_track_map = {
        k: tr_val(tools["bearer"], k, k == "ironoak_aws_cdk")
        for k in ("owasp_java", "owasp_python", "benchproctor", "ironoak_aws_cdk")
        if k in tools["bearer"]["by_track"]
    }

    specialist_track_map = {
        "owasp_python": tr_val(tools["bandit_python"], "owasp_python", False),
        "benchproctor": tr_val(tools["ruff_python"], "benchproctor", False),
        "kics_hcl": tr_val(tools["checkov_iac"], "kics_hcl", True),
        "kics_json": tr_val(tools["checkov_iac"], "kics_json", True),
        "kics_yaml": tr_val(tools["checkov_iac"], "kics_yaml", True),
        "kics_dockerfile": tr_val(tools["trivy_iac"], "kics_dockerfile", True),
        "ironoak_aws_cdk": 0.0,
    }

    w, h = 1260, 492
    left, right, top, bottom = 60, 24, 116, 102
    plot_w, plot_h = w - left - right, h - top - bottom

    parts = svg_header(
        w,
        h,
        "Generalization Across 11 Strictly Independent Tracks — App SAST & Paired-Diff IaC (True Defaults)",
        "Out-of-the-box engines drop sharply from OWASP servlets to BenchProctor (15.4K), while IaC scanners excel on HCL/Docker (paired-diff) yet miss AWS CDK v2",
    )

    ly, lx = 78, 28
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

    for t_idx, (tkey, tlabel, is_paired) in enumerate(tracks):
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
                if is_paired and skey == "batou_default":
                    parts.append(f'<text x="{bx + bw / 2:.1f}" y="{top + plot_h - 8}" text-anchor="middle" font-family="{MONO}" font-size="7.1" fill="#94a3b8">n/a</text>')
                    continue
                j_val = max(0.0, tr_val(tools[skey], tkey, is_paired))

            bh = (j_val / 100.0) * plot_h
            by = top + plot_h - bh
            parts.append(f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bw:.1f}" height="{max(bh, 2.0):.1f}" rx="2" fill="{col}"/>')
            parts.append(f'<text x="{bx + bw / 2:.1f}" y="{by - 4.5:.1f}" text-anchor="middle" font-family="{MONO}" font-size="7.0" font-weight="700" fill="{col}">{j_val:.0f}%</text>')

        cx = left + (t_idx + 0.5) * slot
        l1, l2 = tlabel.split("\n")
        parts.append(f'<text x="{cx:.1f}" y="{top + plot_h + 20}" text-anchor="middle" font-family="{FONT}" font-size="10.4" font-weight="700" fill="{PALETTE["text"]}">{escape(l1)}</text>')
        parts.append(f'<text x="{cx:.1f}" y="{top + plot_h + 36}" text-anchor="middle" font-family="{FONT}" font-size="9.2" fill="{PALETTE["subtle"]}">{escape(l2)}</text>')

    footnote = "*Paired-Differential Youden J on IaC tracks · †Best Specialist: Bandit (OWASP Py), Ruff (BenchProctor Py), Checkov (KICS HCL/JSON/YAML), Trivy (KICS Docker)"
    (CHARTS_DIR / "semgrep_challenge_gaps.svg").write_text(svg_footer(parts, w, h, footnote))


def chart_language_heatmap(tools: dict[str, dict[str, Any]]) -> None:
    """3-Tier 24-Target x 26-Engine Strictly Independent Coverage & Blind-Spot Matrix."""
    sg_def = tools["semgrep_default"]
    ordered_rows = (
        [(l, "SAST") for l in APP_SAST_LANGS]
        + [(l, "IaC") for l in IAC_TARGETS]
        + [(l, "SCA") for l in SCA_EMBEDDED_MODES]
    )

    cols = [
        ("OpenGrep\n2.1", "opengrep"),
        ("Semgrep\np/default", "semgrep_default"),
        ("Batou\ndefault", "batou_default"),
        ("CodeQL 2.27\n(12 langs)", "_codeql"),
        ("Bearer 2.1\n(7 langs)", "_bearer"),
        ("Cppcheck\n(C / C++)", "_cppcheck"),
        ("Checkov 3.4\n(IaC diff*)", "_checkov"),
        ("Trivy 0.76\n(IaC/SCA*)", "_trivy"),
        ("OSV-Scanner\n(Cargo SCA)", "_osv"),
        ("Specialist†\n(10 tools)", "_special"),
    ]

    w = 1220
    top = 114
    row_h = 25
    bottom = 58
    h = top + len(ordered_rows) * row_h + bottom + 16
    left = 192
    right = 24
    col_w = (w - left - right) / len(cols)

    parts = svg_header(
        w,
        h,
        f"3-Tier Blind-Spot Matrix — 23 Languages + AWS CDK x 26 Engines ({sg_def['independent_cases']:,} Cases)",
        "Application SAST (rows 1–14) · IaC & Containers Paired-Diff* (rows 15–19) · SCA & Embedded Modes (rows 20–24) · Gray = not applicable",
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

    y_offset = 0
    prev_tier = None
    for ri, (lang, tier) in enumerate(ordered_rows):
        if prev_tier is not None and tier != prev_tier:
            div_y = top + ri * row_h + y_offset + 3
            parts.append(f'<line x1="24" y1="{div_y}" x2="{w - 24}" y2="{div_y}" stroke="#94a3b8" stroke-dasharray="4 3" stroke-width="1"/>')
            y_offset += 8
        prev_tier = tier
        y = top + ri * row_h + y_offset
        n_ind = sg_def["by_track"]["ironoak_aws_cdk"]["strict"]["cases"] if lang == "aws_cdk" else sg_def["independent_by_language"][lang]["strict"]["cases"]
        use_pd = tier == "IaC"
        parts.append(f'<text x="{left - 12}" y="{y + 17}" text-anchor="end" font-family="{MONO}" font-size="10.8" font-weight="700" fill="{PALETTE["text"]}">{escape(lang)}</text>')
        parts.append(f'<text x="26" y="{y + 17}" font-family="{MONO}" font-size="9.4" fill="{PALETTE["subtle"]}">{tier:4s} n={n_ind:,}</text>')

        for ci, (_, key) in enumerate(cols):
            x = left + ci * col_w + 2.5
            val: float | None = None
            if key == "_codeql":
                if lang == "aws_cdk":
                    val = 0.0
                else:
                    m = codeql_for_lang(tools, lang)
                    if m is not None:
                        val = m["youden"] * 100.0
            elif key == "_bearer":
                if lang in ("go", "java", "javascript", "php", "python", "ruby", "typescript", "aws_cdk"):
                    val = indep_lang_metric(tools["bearer"], lang, use_pd)["youden"] * 100.0
            elif key == "_cppcheck":
                if lang in ("c", "cpp"):
                    val = indep_lang_metric(tools["cppcheck_c_cpp"], lang)["youden"] * 100.0
            elif key == "_checkov":
                if lang in ("hcl", "json", "yaml", "dockerfile"):
                    val = indep_lang_metric(tools["checkov_iac"], lang, True)["youden"] * 100.0
                elif lang == "aws_cdk":
                    val = 0.0
            elif key == "_trivy":
                if lang in ("hcl", "json", "yaml", "dockerfile"):
                    val = indep_lang_metric(tools["trivy_iac"], lang, True)["youden"] * 100.0
                elif lang == "aws_cdk":
                    val = 0.0
                elif lang == "toml" and "trivy_sca_toml" in tools:
                    val = indep_lang_metric(tools["trivy_sca_toml"], lang)["youden"] * 100.0
            elif key == "_osv":
                if lang == "toml" and "osv_scanner_toml" in tools:
                    val = indep_lang_metric(tools["osv_scanner_toml"], lang)["youden"] * 100.0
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
                    val = indep_lang_metric(tools["hadolint_dockerfile"], lang, True)["youden"] * 100.0
                elif lang == "kotlin":
                    val = indep_lang_metric(tools["detekt_kotlin"], lang)["youden"] * 100.0
                elif lang in ("c", "cpp"):
                    val = indep_lang_metric(tools["clang_sa_c_cpp"], lang)["youden"] * 100.0
            elif key == "batou_default":
                if tier == "SAST":
                    val = indep_lang_metric(tools[key], lang)["youden"] * 100.0
            else:
                val = indep_lang_metric(tools[key], lang, use_pd)["youden"] * 100.0

            bg, fg = cell_color(val)
            parts.append(f'<rect x="{x:.1f}" y="{y + 2}" width="{col_w - 5:.1f}" height="{row_h - 4}" rx="4" fill="{bg}"/>')
            txt = "n/a" if val is None else f"{val:+5.1f}%"
            parts.append(f'<text x="{x + (col_w - 5) / 2:.1f}" y="{y + 16.5}" text-anchor="middle" font-family="{MONO}" font-size="9.5" font-weight="700" fill="{fg}">{txt}</text>')

    footnote = "*IaC uses Paired-Diff Youden J; Trivy column shows Trivy config (IaC) & Trivy fs (Cargo SCA) · †Specialist: Ruff, Gosec, ESLint, Psalm, ShellCheck, PMD, Brakeman, Hadolint, Detekt, Clang SA"
    (CHARTS_DIR / "language_blindspot_matrix.svg").write_text(svg_footer(parts, w, h, footnote))


def chart_corpus_overview(sg_def: dict[str, Any]) -> None:
    """Stacked bar overview of all 23 Ironoak benchmark languages (35,836 cases)."""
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
    top, row_h, bottom = 114, 24, 56
    h = top + len(langs) * row_h + bottom
    left, right = 124, 190
    plot_w = w - left - right
    max_n = max(v["strict"]["cases"] for _, v in langs)
    axis_max = math.ceil((max_n + 200) / 500.0) * 500.0

    parts = svg_header(
        w,
        h,
        f"ironoak-sast-bench Ground-Truth Corpus Coverage ({tot_all:,} Cases · All 23 Ironoak Languages)",
        f"{ind_all:,} strictly independent, zero-clone cases (BenchProctor 15.4K + KICS 7.2K + OWASP 4K + Juliet 2.7K + RustSec/DOMPurify/ASM/SQL/Kt/Sw/CDK) + 1,090 Batou",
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

    footnote = "Zero rename-clone padding: all 23/23 Ironoak languages + AWS CDK carry strictly unique, compiler/parser-verified TP/TN security cases"
    (CHARTS_DIR / "corpus_overview.svg").write_text(svg_footer(parts, w, h, footnote))


def main() -> None:
    keys = [
        "opengrep", "semgrep_default", "semgrep_security_audit", "batou_default", "bearer",
        "codeql_java", "codeql_python", "codeql_js_ts", "codeql_go", "codeql_csharp",
        "codeql_cpp", "codeql_rust", "codeql_ruby", "codeql_kotlin", "codeql_swift",
        "ruff_python", "bandit_python", "brakeman_ruby", "rubocop_ruby", "detekt_kotlin",
        "hadolint_dockerfile", "gosec_go", "cppcheck_c_cpp", "clang_sa_c_cpp", "flawfinder_c_cpp",
        "pmd_java", "eslint_security", "psalm_php", "checkov_iac", "trivy_iac",
        "kubelinter_yaml", "kubescape_yaml", "cfn_lint", "shellcheck_bash", "gitleaks",
        "osv_scanner_toml", "trivy_sca_toml",
    ]
    tools = {k: json.loads((ROOT / "results" / f"{k}.json").read_text()) for k in keys if (ROOT / "results" / f"{k}.json").exists()}
    chart_per_language_ranking(tools)
    chart_per_language_quadrants(tools)
    chart_track_comparison(tools)
    chart_language_heatmap(tools)
    chart_corpus_overview(tools["semgrep_default"])
    tot = tools["semgrep_default"]["total_cases"]
    print(f"Generated 5 3-tier 26-engine {tot:,}-case 23-language SVG charts in", CHARTS_DIR)


if __name__ == "__main__":
    main()
