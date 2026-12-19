#!/usr/bin/env python3
"""Generate Classic Macintosh System 7 (Light) & Retro Workstation (Dark) SVGs for 1yuxiangJ."""

from __future__ import annotations

import html
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

SANS = "-apple-system, BlinkMacSystemFont, 'Helvetica Neue', Helvetica, Arial, sans-serif"
MONO = "'SF Mono', Menlo, ui-monospace, SFMono-Regular, 'Courier New', monospace"

THEMES = {
    "light": {
        "win_bg": "#FAF8F2",
        "sub_bg": "#F2EFE6",
        "strip_bg": "#ECE9DF",
        "inset_bg": "#FFFFFF",
        "ink": "#161616",
        "shadow": "#161616",
        "stripe": "#161616",
        "stripe_opacity": "1",
        "rule": "#161616",
        "soft_rule": "#C8C4B8",
        "dot": "#9B978C",
        "text_primary": "#161616",
        "text_secondary": "#333330",
        "text_muted": "#66635A",
        "accent_blue": "#2563EB",
        "accent_amber": "#F59E0B",
        "accent_iris": "#7C3AED",
        "accent_green": "#15803D",
        "tag_baton_bg": "#FFE066",
        "tag_baton_fg": "#161616",
        "tag_dreamer_bg": "#E4DAFF",
        "tag_dreamer_fg": "#161616",
        "btn_primary_bg": "#FFE066",
        "btn_bg": "#FAF8F2",
        "pr_bg": "#161616",
        "pr_fg": "#FAF8F2",
        "mac_case": "#FAF8F2",
        "mac_screen_bg": "#E3F0FF",
        "mac_face": "#161616",
        "mac_led": "#FF4D00",
        "link_color": "#0055CC",
    },
    "dark": {
        "win_bg": "#181C23",
        "sub_bg": "#12161C",
        "strip_bg": "#141820",
        "inset_bg": "#0E1117",
        "ink": "#D8D2C5",
        "shadow": "#05070A",
        "stripe": "#9AA3B2",
        "stripe_opacity": "0.65",
        "rule": "#384050",
        "soft_rule": "#2D3442",
        "dot": "#4E5768",
        "text_primary": "#F3EFE6",
        "text_secondary": "#C2C8D4",
        "text_muted": "#8891A2",
        "accent_blue": "#7EE787",
        "accent_amber": "#E5B85B",
        "accent_iris": "#C4A7F7",
        "accent_green": "#7EE787",
        "tag_baton_bg": "#2B2414",
        "tag_baton_fg": "#E5B85B",
        "tag_dreamer_bg": "#241D36",
        "tag_dreamer_fg": "#C4A7F7",
        "btn_primary_bg": "#E5B85B",
        "btn_bg": "#181C23",
        "pr_bg": "#E5B85B",
        "pr_fg": "#14171D",
        "mac_case": "#252B36",
        "mac_screen_bg": "#11281B",
        "mac_face": "#7EE787",
        "mac_led": "#E5B85B",
        "link_color": "#7EE787",
    },
}


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def pinstripes(x1: float, x2: float, y_top: float, color: str, opacity: str) -> str:
    """Classic 5-line horizontal Macintosh window titlebar stripes."""
    lines = []
    for i in range(5):
        y = y_top + i * 2.8
        lines.append(
            f'  <line x1="{x1:.1f}" y1="{y:.1f}" x2="{x2:.1f}" y2="{y:.1f}" stroke="{color}" stroke-width="1.3" opacity="{opacity}" />'
        )
    return "\n".join(lines)


def window_titlebar(w: float, title: str, t: dict, title_half_w: float) -> str:
    cx = w / 2
    left_end = cx - title_half_w
    right_start = cx + title_half_w
    s_left = pinstripes(32, left_end, 8.5, t["stripe"], t["stripe_opacity"])
    s_right = pinstripes(right_start, w - 12, 8.5, t["stripe"], t["stripe_opacity"])
    return f'''  <!-- Title Bar -->
  <rect x="1" y="1" width="{w - 2}" height="28" fill="{t['win_bg']}" />
  <line x1="1" y1="29" x2="{w - 1}" y2="29" stroke="{t['ink']}" stroke-width="2" />
  <rect x="10" y="8" width="13" height="13" fill="{t['win_bg']}" stroke="{t['ink']}" stroke-width="1.6" />
{s_left}
{s_right}
  <text x="{cx:.1f}" y="19.5" text-anchor="middle" fill="{t['text_primary']}" font-size="12.5" font-family="{SANS}" font-weight="800">{esc(title)}</text>'''


def render_menubar(theme: str) -> str:
    t = THEMES[theme]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="864" height="34" viewBox="0 0 864 34" role="img" aria-label="Classic Mac Menu Bar — 1yuxiangJ">
  <rect x="4" y="4" width="858" height="28" rx="4" fill="{t['shadow']}" />
  <rect x="1" y="1" width="858" height="28" rx="4" fill="{t['win_bg']}" stroke="{t['ink']}" stroke-width="2" />
  <!-- Command Symbol + Menu Items -->
  <text x="16" y="19.5" fill="{t['text_primary']}" font-size="14" font-family="{SANS}" font-weight="700">⌘</text>
  <text x="38" y="19" fill="{t['text_primary']}" font-size="12.5" font-family="{SANS}" font-weight="800">1yuxiangJ</text>
  <text x="120" y="19" fill="{t['text_secondary']}" font-size="12" font-family="{SANS}" font-weight="500">Projects</text>
  <text x="188" y="19" fill="{t['text_secondary']}" font-size="12" font-family="{SANS}" font-weight="500">OpenSource</text>
  <text x="282" y="19" fill="{t['text_secondary']}" font-size="12" font-family="{SANS}" font-weight="500">ControlPanel</text>
  <!-- Right System Status -->
  <text x="844" y="19" text-anchor="end" fill="{t['text_muted']}" font-size="11" font-family="{MONO}" font-weight="600">BYTEDANCE (INCOMING)  ·  CHINA (UTC+8)</text>
</svg>
'''


def render_hero(theme: str) -> str:
    t = THEMES[theme]
    tid = f"hero-{theme}"
    w, h = 858, 282
    tb = window_titlebar(w, "About This Engineer…", t, 88)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="864" height="288" viewBox="0 0 864 288" role="img" aria-label="About Yuxiang Jiang — Incoming Software Engineer @ ByteDance">
  <defs>
    <style>
      @keyframes blink-{tid} {{
        0%, 49% {{ opacity: 1; }}
        50%, 100% {{ opacity: 0.15; }}
      }}
      .cursor {{ animation: blink-{tid} 1.4s steps(1, end) infinite; }}
    </style>
  </defs>

  <!-- Hard Offset Drop Shadow -->
  <rect x="5" y="5" width="{w}" height="{h}" fill="{t['shadow']}" />
  <!-- Window Frame -->
  <rect x="1" y="1" width="{w}" height="{h}" fill="{t['win_bg']}" stroke="{t['ink']}" stroke-width="2" />
{tb}

  <!-- UPPER SECTION: Happy Mac + Identity + Spec Sheet -->
  <!-- Happy Mac Pixel Art Frame -->
  <g transform="translate(22, 46)">
    <rect x="2" y="2" width="118" height="110" fill="{t['soft_rule']}" opacity="0.55" />
    <rect x="0" y="0" width="118" height="110" fill="{t['strip_bg']}" stroke="{t['ink']}" stroke-width="1.8" />
    <!-- Classic Compact Macintosh Pixel Sprite -->
    <g transform="translate(21, 13)" shape-rendering="crispEdges">
      <rect x="10" y="2" width="56" height="72" fill="{t['ink']}" />
      <rect x="14" y="6" width="48" height="64" fill="{t['mac_case']}" />
      <!-- Bezel + CRT Screen -->
      <rect x="20" y="12" width="36" height="30" fill="{t['ink']}" />
      <rect x="23" y="15" width="30" height="24" fill="{t['mac_screen_bg']}" />
      <!-- Happy Mac Face -->
      <rect x="29" y="20" width="3" height="6" fill="{t['mac_face']}" />
      <rect x="44" y="20" width="3" height="6" fill="{t['mac_face']}" />
      <rect x="36" y="20" width="3" height="9" fill="{t['mac_face']}" />
      <rect x="33" y="29" width="3" height="3" fill="{t['mac_face']}" />
      <rect x="30" y="32" width="16" height="3" fill="{t['mac_face']}" />
      <!-- Tiny blinking pixel cursor at bottom-right of CRT -->
      <rect x="48" y="34" width="3" height="3" fill="{t['mac_face']}" class="cursor" />
      <!-- Floppy Slot & Power LED -->
      <rect x="40" y="53" width="16" height="3" fill="{t['ink']}" />
      <rect x="21" y="52" width="7" height="5" fill="{t['mac_led']}" />
      <!-- Base Pedestal -->
      <rect x="16" y="74" width="44" height="6" fill="{t['ink']}" />
      <rect x="20" y="74" width="36" height="3" fill="{t['soft_rule']}" />
    </g>
  </g>

  <!-- Center Identity & Bio -->
  <text x="164" y="83" fill="{t['text_primary']}" font-size="35" font-family="{SANS}" font-weight="800" letter-spacing="-0.8">Yuxiang Jiang</text>
  <text x="164" y="105" fill="{t['text_muted']}" font-size="12" font-family="{MONO}" font-weight="600">System Software 2026.12  ·  @1yuxiangJ</text>
  <text x="164" y="131" fill="{t['text_secondary']}" font-size="13.2" font-family="{SANS}">Building OS-level build schedulers, distributed backends,</text>
  <text x="164" y="151" fill="{t['text_secondary']}" font-size="13.2" font-family="{SANS}">and long-term memory infrastructure for AI agents.</text>

  <!-- Right Spec Sheet -->
  <line x1="600" y1="48" x2="600" y2="154" stroke="{t['soft_rule']}" stroke-width="1.5" stroke-dasharray="4 4" />
  <g font-family="{MONO}" font-size="11.5">
    <text x="618" y="68"><tspan fill="{t['text_muted']}">Role:  </tspan><tspan fill="{t['link_color']}" font-weight="700">Incoming SWE</tspan></text>
    <text x="618" y="92"><tspan fill="{t['text_muted']}">Org:   </tspan><tspan fill="{t['text_primary']}" font-weight="700">ByteDance</tspan></text>
    <text x="618" y="116"><tspan fill="{t['text_muted']}">Lang:  </tspan><tspan fill="{t['text_primary']}" font-weight="700">Java · Go · Py · Rs</tspan></text>
    <text x="618" y="140"><tspan fill="{t['text_muted']}">OSS:   </tspan><tspan fill="{t['text_primary']}" font-weight="700">DataFusion · OTel</tspan></text>
  </g>

  <!-- LOWER SECTION: Iconic About This Macintosh Focus Allocation Bars -->
  <rect x="2" y="170" width="{w - 2}" height="112" fill="{t['sub_bg']}" />
  <line x1="1" y1="170" x2="{w - 1}" y2="170" stroke="{t['ink']}" stroke-width="1.8" />

  <text x="22" y="191" fill="{t['text_muted']}" font-size="10.5" font-family="{MONO}" font-weight="700" letter-spacing="0.6">ENGINEERING FOCUS ALLOCATION</text>
  <text x="836" y="191" text-anchor="end" fill="{t['text_muted']}" font-size="10.5" font-family="{MONO}" font-weight="700">TOTAL CAPACITY: 100%</text>

  <!-- Bar 1: Distributed Systems -->
  <text x="22" y="214" fill="{t['text_primary']}" font-size="11.5" font-family="{MONO}" font-weight="600">Distributed Systems</text>
  <rect x="196" y="202" width="528" height="15" fill="{t['inset_bg']}" stroke="{t['ink']}" stroke-width="1.5" />
  <rect x="198.5" y="204.5" width="452" height="10" fill="{t['accent_blue']}" />
  <text x="836" y="214" text-anchor="end" fill="{t['text_secondary']}" font-size="11" font-family="{MONO}">Java / Go</text>

  <!-- Bar 2: OS & Build Tooling -->
  <text x="22" y="239" fill="{t['text_primary']}" font-size="11.5" font-family="{MONO}" font-weight="600">OS &amp; Build Tooling</text>
  <rect x="196" y="227" width="528" height="15" fill="{t['inset_bg']}" stroke="{t['ink']}" stroke-width="1.5" />
  <rect x="198.5" y="229.5" width="394" height="10" fill="{t['accent_amber']}" />
  <text x="836" y="239" text-anchor="end" fill="{t['text_secondary']}" font-size="11" font-family="{MONO}">macOS / Rust</text>

  <!-- Bar 3: AI Agent Infra -->
  <text x="22" y="264" fill="{t['text_primary']}" font-size="11.5" font-family="{MONO}" font-weight="600">AI Agent Infra</text>
  <rect x="196" y="252" width="528" height="15" fill="{t['inset_bg']}" stroke="{t['ink']}" stroke-width="1.5" />
  <rect x="198.5" y="254.5" width="368" height="10" fill="{t['accent_iris']}" />
  <text x="836" y="264" text-anchor="end" fill="{t['text_secondary']}" font-size="11" font-family="{MONO}">Python / MCP</text>
</svg>
'''


def render_button(theme: str, label: str, width: int, primary: bool, icon_pixels: str) -> str:
    t = THEMES[theme]
    bg = t["btn_primary_bg"] if primary else t["btn_bg"]
    fg = "#161616" if primary else t["text_primary"]
    border_col = t["ink"]
    bw = width - 4
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="38" viewBox="0 0 {width} 38" role="img" aria-label="{esc(label)}">
  <rect x="4" y="4" width="{bw}" height="32" fill="{t['shadow']}" />
  <rect x="1" y="1" width="{bw}" height="32" fill="{bg}" stroke="{border_col}" stroke-width="1.8" />
  <g transform="translate(12, 9)" shape-rendering="crispEdges">
    {icon_pixels}
  </g>
  <text x="36" y="21.5" fill="{fg}" font-size="11.5" font-family="{MONO}" font-weight="700">{esc(label)}</text>
</svg>
'''


def render_finder_card(
    theme: str,
    win_title: str,
    status_l: str,
    status_r: str,
    name: str,
    tag: str,
    tag_bg: str,
    tag_fg: str,
    tag_w: int,
    desc1: str,
    desc2: str,
    desc3: str,
    footer_l: str,
    accent_open: str,
    icon_svg: str,
    slug: str,
) -> str:
    t = THEMES[theme]
    w, h = 420, 232
    tb = window_titlebar(w, win_title, t, len(win_title) * 3.8 + 14)
    tag_x = 388 - tag_w
    tag_cx = tag_x + tag_w / 2
    dot_id = f"sb-dots-{slug}-{theme}"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="426" height="238" viewBox="0 0 426 238" role="img" aria-label="{esc(name)} — {esc(desc1)}">
  <defs>
    <pattern id="{dot_id}" width="3" height="3" patternUnits="userSpaceOnUse">
      <rect x="0" y="0" width="1" height="1" fill="{t['dot']}" />
      <rect x="1.5" y="1.5" width="1" height="1" fill="{t['dot']}" />
    </pattern>
  </defs>

  <!-- Hard Offset Shadow -->
  <rect x="5" y="5" width="{w}" height="{h}" fill="{t['shadow']}" />
  <!-- Window Frame -->
  <rect x="1" y="1" width="{w}" height="{h}" fill="{t['win_bg']}" stroke="{t['ink']}" stroke-width="2" />
{tb}

  <!-- Finder Status Bar -->
  <rect x="2" y="30" width="{w - 2}" height="23" fill="{t['strip_bg']}" />
  <line x1="1" y1="53" x2="{w - 1}" y2="53" stroke="{t['ink']}" stroke-width="1.6" />
  <text x="14" y="45.5" fill="{t['text_muted']}" font-size="10.2" font-family="{MONO}">{esc(status_l)}</text>
  <text x="{w - 12}" y="45.5" text-anchor="end" fill="{t['text_muted']}" font-size="10.2" font-family="{MONO}">{esc(status_r)}</text>

  <!-- Right Classic Scrollbar -->
  <rect x="{w - 17}" y="54" width="16" height="{h - 54}" fill="url(#{dot_id})" />
  <line x1="{w - 17}" y1="53" x2="{w - 17}" y2="{h}" stroke="{t['ink']}" stroke-width="1.6" />
  <!-- Top scroll arrow box -->
  <rect x="{w - 17}" y="53" width="16" height="16" fill="{t['win_bg']}" stroke="{t['ink']}" stroke-width="1.4" />
  <polygon points="{w - 9},58 {w - 13},64 {w - 5},64" fill="{t['ink']}" />
  <!-- Scrollbar thumb -->
  <rect x="{w - 15}" y="82" width="12" height="34" fill="{t['win_bg']}" stroke="{t['ink']}" stroke-width="1.4" />
  <!-- Bottom scroll arrow box -->
  <rect x="{w - 17}" y="{h - 16}" width="16" height="16" fill="{t['win_bg']}" stroke="{t['ink']}" stroke-width="1.4" />
  <polygon points="{w - 9},{h - 5} {w - 13},{h - 11} {w - 5},{h - 11}" fill="{t['ink']}" />

  <!-- Content Area -->
  <!-- Pixel App Icon -->
  <g transform="translate(18, 68)">
    <rect x="2" y="2" width="38" height="38" fill="{t['soft_rule']}" opacity="0.65" />
    <rect x="0" y="0" width="38" height="38" fill="{t['inset_bg']}" stroke="{t['ink']}" stroke-width="1.6" />
    <g transform="translate(7, 7)" shape-rendering="crispEdges">
      {icon_svg}
    </g>
  </g>

  <text x="68" y="94" fill="{t['text_primary']}" font-size="22" font-family="{SANS}" font-weight="800" letter-spacing="-0.4">{esc(name)}</text>
  <rect x="{tag_x}" y="75" width="{tag_w}" height="23" fill="{tag_bg}" stroke="{t['ink']}" stroke-width="1.5" />
  <text x="{tag_cx:.1f}" y="90.5" text-anchor="middle" fill="{tag_fg}" font-size="10.8" font-family="{MONO}" font-weight="700">{esc(tag)}</text>

  <!-- 3-Line Description -->
  <text x="18" y="130" fill="{t['text_secondary']}" font-size="12.6" font-family="{SANS}">{esc(desc1)}</text>
  <text x="18" y="149" fill="{t['text_secondary']}" font-size="12.6" font-family="{SANS}">{esc(desc2)}</text>
  <text x="18" y="168" fill="{t['text_secondary']}" font-size="12.6" font-family="{SANS}">{esc(desc3)}</text>

  <!-- Footer -->
  <line x1="18" y1="188" x2="388" y2="188" stroke="{t['soft_rule']}" stroke-width="1.4" stroke-dasharray="3 3" />
  <text x="18" y="212" fill="{t['text_muted']}" font-size="11" font-family="{MONO}">{esc(footer_l)}</text>
  <text x="388" y="212" text-anchor="end" fill="{accent_open}" font-size="11.5" font-family="{MONO}" font-weight="700">Open ↗</text>
</svg>
'''


def render_folder_divider(theme: str, title: str, right_meta: str) -> str:
    t = THEMES[theme]
    # Classic Mac folder pixel icon + bold label + crisp dashed rule
    rule_x1 = 36 + len(title) * 8.4 + 14
    rule_x2 = 856 - len(right_meta) * 6.8 - 14
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="864" height="28" viewBox="0 0 864 28" role="img" aria-label="{esc(title)}">
  <!-- Classic Mac Pixel Folder Icon -->
  <g transform="translate(2, 5)" shape-rendering="crispEdges">
    <rect x="2" y="1" width="8" height="3" fill="{t['ink']}" />
    <rect x="0" y="3" width="22" height="14" fill="{t['ink']}" />
    <rect x="2" y="5" width="18" height="10" fill="{t['win_bg']}" />
    <rect x="4" y="3" width="5" height="2" fill="{t['win_bg']}" />
  </g>
  <text x="34" y="19" fill="{t['text_primary']}" font-size="14.5" font-family="{SANS}" font-weight="800">{esc(title)}</text>
  <line x1="{rule_x1:.1f}" y1="14.5" x2="{rule_x2:.1f}" y2="14.5" stroke="{t['soft_rule']}" stroke-width="1.6" stroke-dasharray="4 4" />
  <text x="860" y="18.5" text-anchor="end" fill="{t['text_muted']}" font-size="10.8" font-family="{MONO}" font-weight="600">{esc(right_meta)}</text>
</svg>
'''


OSS_ITEMS = [
    {
        "slug": "datafusion",
        "org": "apache",
        "repo": "datafusion",
        "pr": "#28295",
        "pr_w": 64,
        "lang": "Rust",
        "category": "Execution Engine",
        "line1": "Eliminated stack overflow in BoundedWindowAggStream",
        "line2": "by replacing recursion with iteration on empty batches.",
    },
    {
        "slug": "otel-kotlin",
        "org": "open-telemetry",
        "repo": "opentelemetry-kotlin",
        "pr": "#1836",
        "pr_w": 56,
        "lang": "Kotlin",
        "category": "Observability SDK",
        "line1": "Unified UTF-8-safe percent-decoding parser for resource",
        "line2": "attributes and removed duplicated buggy SDK parsing.",
    },
    {
        "slug": "otel-arrow",
        "org": "open-telemetry",
        "repo": "otel-arrow",
        "pr": "#5079",
        "pr_w": 56,
        "lang": "Rust",
        "category": "Dataflow Perf",
        "line1": "Removed mimalloc debug feature overhead in Rust",
        "line2": "OTAP dataflow production builds.",
    },
    {
        "slug": "deja-vu",
        "org": "vshulcz",
        "repo": "deja-vu",
        "pr": "#6502 · #6503",
        "pr_w": 106,
        "lang": "Go · Python",
        "category": "Tooling & E2E",
        "line1": "Added fish PATH installer with Go httptest harness,",
        "line2": "plus stdlib Python unit & real-binary E2E suite.",
    },
]


def render_oss_card(theme: str, item: dict) -> str:
    t = THEMES[theme]
    w, h = 420, 128
    pr_w = item["pr_w"]
    pr_x = w - 16 - pr_w
    pr_cx = pr_x + pr_w / 2
    repo_font = 13.5 if len(item["org"] + item["repo"]) > 26 else 14.5
    cat_x = 18 + len(item["lang"]) * 7.0 + 12
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="426" height="134" viewBox="0 0 426 134" role="img" aria-label="{esc(item['org'])}/{esc(item['repo'])} {esc(item['pr'])}">
  <!-- Hard Offset Shadow -->
  <rect x="4" y="4" width="{w}" height="{h}" fill="{t['shadow']}" />
  <!-- Classic Mac Patch Card -->
  <rect x="1" y="1" width="{w}" height="{h}" fill="{t['win_bg']}" stroke="{t['ink']}" stroke-width="2" />
  <!-- Top Header Strip -->
  <rect x="2" y="2" width="{w - 2}" height="34" fill="{t['strip_bg']}" />
  <line x1="1" y1="36" x2="{w - 1}" y2="36" stroke="{t['ink']}" stroke-width="1.6" />

  <!-- Classic Pixel Patch/Document Icon -->
  <g transform="translate(14, 10)" shape-rendering="crispEdges">
    <rect x="0" y="0" width="12" height="16" fill="{t['ink']}" />
    <rect x="2" y="2" width="6" height="12" fill="{t['win_bg']}" />
    <rect x="8" y="4" width="2" height="10" fill="{t['win_bg']}" />
    <rect x="4" y="6" width="4" height="2" fill="{t['ink']}" />
    <rect x="4" y="10" width="4" height="2" fill="{t['ink']}" />
  </g>

  <text x="34" y="24" font-size="{repo_font}" font-family="{SANS}">
    <tspan fill="{t['text_muted']}" font-weight="500">{esc(item['org'])}/</tspan><tspan fill="{t['text_primary']}" font-weight="800">{esc(item['repo'])}</tspan>
  </text>

  <!-- Crisp Inverted PR Tag -->
  <rect x="{pr_x}" y="9" width="{pr_w}" height="20" fill="{t['pr_bg']}" />
  <text x="{pr_cx:.1f}" y="22.8" text-anchor="middle" fill="{t['pr_fg']}" font-size="10.8" font-family="{MONO}" font-weight="800">{esc(item['pr'])}</text>

  <!-- Summary Lines -->
  <text x="16" y="62" fill="{t['text_secondary']}" font-size="12.4" font-family="{SANS}">{esc(item['line1'])}</text>
  <text x="16" y="81" fill="{t['text_secondary']}" font-size="12.4" font-family="{SANS}">{esc(item['line2'])}</text>

  <!-- Footer -->
  <line x1="16" y1="96" x2="{w - 16}" y2="96" stroke="{t['soft_rule']}" stroke-width="1.3" stroke-dasharray="3 3" />
  <text x="16" y="114" fill="{t['text_primary']}" font-size="11" font-family="{MONO}" font-weight="700">{esc(item['lang'])}</text>
  <text x="{cat_x:.1f}" y="114" fill="{t['text_muted']}" font-size="11" font-family="{MONO}">· {esc(item['category'])}</text>
  <text x="{w - 16}" y="114" text-anchor="end" fill="{t['link_color']}" font-size="11" font-family="{MONO}" font-weight="700">MERGED ↗</text>
</svg>
'''


def render_control_panel(theme: str) -> str:
    t = THEMES[theme]
    w, h = 858, 250
    tb = window_titlebar(w, "Control Panel — Engineering Stack", t, 126)

    columns = [
        ("01 LANGUAGES", t["accent_blue"], ["Java", "Go", "Python", "Rust", "Kotlin", "Shell / Bash"]),
        ("02 BACKEND & AI", t["accent_iris"], ["Spring Boot", "Spring Cloud", "Netty", "gRPC · Protobuf", "LangGraph", "MCP Protocol"]),
        ("03 DATA & QUEUE", t["accent_amber"], ["MySQL", "PostgreSQL", "pgvector", "Redis", "Kafka", "RocketMQ · ES"]),
        ("04 INFRA & OBS", t["accent_green"], ["Docker", "Kubernetes", "Linux · macOS", "OpenTelemetry", "Prometheus", "Nginx · Actions"]),
    ]

    col_w = 200
    gap = 10
    start_x = 14
    chunks = []
    for i, (heading, accent, items) in enumerate(columns):
        x0 = start_x + i * (col_w + gap)
        # Recessed Control Panel Group Box
        chunks.append(
            f'  <rect x="{x0}" y="44" width="{col_w}" height="192" fill="{t["sub_bg"]}" stroke="{t["ink"]}" stroke-width="1.5" />'
            f'\n  <rect x="{x0}" y="44" width="{col_w}" height="24" fill="{t["strip_bg"]}" stroke="{t["ink"]}" stroke-width="1.5" />'
            f'\n  <rect x="{x0 + 8}" y="52" width="8" height="8" fill="{accent}" stroke="{t["ink"]}" stroke-width="1" />'
            f'\n  <text x="{x0 + 22}" y="60" fill="{t["text_primary"]}" font-size="10.5" font-family="{MONO}" font-weight="800">{esc(heading)}</text>'
        )
        for r, item in enumerate(items):
            ry = 80 + r * 25
            # Classic Mac checked checkbox [x] + crisp monospace item
            chunks.append(
                f'  <rect x="{x0 + 12}" y="{ry}" width="11" height="11" fill="{t["inset_bg"]}" stroke="{t["ink"]}" stroke-width="1.3" />'
                f'\n  <line x1="{x0 + 14.5}" y1="{ry + 2.5}" x2="{x0 + 20.5}" y2="{ry + 8.5}" stroke="{accent}" stroke-width="1.5" />'
                f'\n  <line x1="{x0 + 20.5}" y1="{ry + 2.5}" x2="{x0 + 14.5}" y2="{ry + 8.5}" stroke="{accent}" stroke-width="1.5" />'
                f'\n  <text x="{x0 + 32}" y="{ry + 9.5}" fill="{t["text_primary"]}" font-size="11.5" font-family="{MONO}" font-weight="500">{esc(item)}</text>'
            )

    body = "\n".join(chunks)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="864" height="256" viewBox="0 0 864 256" role="img" aria-label="Control Panel — Engineering Stack">
  <rect x="5" y="5" width="{w}" height="{h}" fill="{t['shadow']}" />
  <rect x="1" y="1" width="{w}" height="{h}" fill="{t['win_bg']}" stroke="{t['ink']}" stroke-width="2" />
{tb}
{body}
</svg>
'''


def render_activity_bar(theme: str) -> str:
    t = THEMES[theme]
    w, h = 858, 30
    tb = window_titlebar(w, "Activity Monitor — Contribution Pulse", t, 140)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="864" height="36" viewBox="0 0 864 36" role="img" aria-label="Activity Monitor — Contribution Pulse">
  <rect x="5" y="5" width="{w}" height="{h}" fill="{t['shadow']}" />
  <rect x="1" y="1" width="{w}" height="{h}" fill="{t['win_bg']}" stroke="{t['ink']}" stroke-width="2" />
{tb}
</svg>
'''


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    # Remove any stale SVG files from earlier drafts
    for old in ASSETS.glob("*.svg"):
        old.unlink()

    # Crisp pixel icons for buttons (16x14 grid)
    icon_mail = lambda ink, fill: (
        f'<rect x="0" y="1" width="16" height="12" fill="{ink}"/>'
        f'<rect x="1.5" y="2.5" width="13" height="9" fill="{fill}"/>'
        f'<rect x="3" y="4" width="2" height="1.5" fill="{ink}"/>'
        f'<rect x="5" y="5.5" width="2" height="1.5" fill="{ink}"/>'
        f'<rect x="7" y="7" width="2" height="1.5" fill="{ink}"/>'
        f'<rect x="9" y="5.5" width="2" height="1.5" fill="{ink}"/>'
        f'<rect x="11" y="4" width="2" height="1.5" fill="{ink}"/>'
    )
    icon_pr = lambda ink, acc: (
        f'<rect x="2" y="1" width="4" height="4" fill="{acc}"/>'
        f'<rect x="2" y="9" width="4" height="4" fill="{ink}"/>'
        f'<rect x="10" y="9" width="4" height="4" fill="{acc}"/>'
        f'<rect x="3.5" y="5" width="1.5" height="4" fill="{ink}"/>'
        f'<rect x="6" y="4" width="5" height="1.5" fill="{ink}"/>'
        f'<rect x="11" y="4" width="1.5" height="5" fill="{ink}"/>'
    )
    icon_floppy = lambda ink, fill, acc: (
        f'<rect x="1" y="0" width="14" height="14" fill="{ink}"/>'
        f'<rect x="2.5" y="1.5" width="11" height="11" fill="{fill}"/>'
        f'<rect x="4" y="1.5" width="7" height="4.5" fill="{acc}"/>'
        f'<rect x="8.5" y="2.5" width="1.5" height="2.5" fill="{fill}"/>'
        f'<rect x="4" y="8" width="8" height="4.5" fill="{ink}"/>'
        f'<rect x="5" y="9" width="6" height="2.5" fill="{fill}"/>'
    )

    # Pixel icons for Finder project windows (24x24 grid)
    icon_baton = lambda ink, acc: (
        f'<rect x="4" y="4" width="16" height="16" fill="{ink}"/>'
        f'<rect x="6" y="6" width="12" height="12" fill="{acc}"/>'
        f'<rect x="8" y="8" width="8" height="2" fill="{ink}"/>'
        f'<rect x="8" y="12" width="5" height="2" fill="{ink}"/>'
        f'<rect x="10" y="0" width="4" height="4" fill="{ink}"/>'
        f'<rect x="10" y="20" width="4" height="4" fill="{ink}"/>'
        f'<rect x="0" y="10" width="4" height="4" fill="{ink}"/>'
        f'<rect x="20" y="10" width="4" height="4" fill="{ink}"/>'
    )
    icon_dreamer = lambda ink, c1, c2, c3: (
        f'<rect x="9" y="2" width="6" height="6" fill="{c1}"/>'
        f'<rect x="2" y="16" width="6" height="6" fill="{c2}"/>'
        f'<rect x="16" y="16" width="6" height="6" fill="{c3}"/>'
        f'<rect x="8" y="8" width="2" height="4" fill="{ink}"/>'
        f'<rect x="6" y="12" width="2" height="4" fill="{ink}"/>'
        f'<rect x="14" y="8" width="2" height="4" fill="{ink}"/>'
        f'<rect x="16" y="12" width="2" height="4" fill="{ink}"/>'
        f'<rect x="8" y="18" width="8" height="2" fill="{ink}"/>'
    )

    for theme in ("light", "dark"):
        t = THEMES[theme]
        (ASSETS / f"menubar-{theme}.svg").write_text(render_menubar(theme), encoding="utf-8")
        (ASSETS / f"hero-{theme}.svg").write_text(render_hero(theme), encoding="utf-8")
        (ASSETS / f"stack-{theme}.svg").write_text(render_control_panel(theme), encoding="utf-8")
        (ASSETS / f"sec-oss-{theme}.svg").write_text(
            render_folder_divider(theme, "Upstream Patches — Merged PRs", "OPEN SOURCE LOG"),
            encoding="utf-8",
        )
        (ASSETS / f"sec-activity-{theme}.svg").write_text(render_activity_bar(theme), encoding="utf-8")

        # 3 Classic Mac Push Buttons
        (ASSETS / f"btn-email-{theme}.svg").write_text(
            render_button(theme, "Email · 16640613928@163.com", 260, True, icon_mail("#161616", "#FAF8F2")),
            encoding="utf-8",
        )
        (ASSETS / f"btn-oss-{theme}.svg").write_text(
            render_button(theme, "Merged PRs · OSS ↗", 204, False, icon_pr(t["ink"], t["accent_iris"])),
            encoding="utf-8",
        )
        (ASSETS / f"btn-tap-{theme}.svg").write_text(
            render_button(theme, "Homebrew · 1yuxiangJ/tap ↗", 252, False, icon_floppy(t["ink"], t["win_bg"], t["accent_blue"])),
            encoding="utf-8",
        )

        # 2 Finder Project Windows
        (ASSETS / f"card-baton-{theme}.svg").write_text(
            render_finder_card(
                theme=theme,
                win_title="Baton.app",
                status_l="1 binary · Apple Silicon",
                status_r="brew tap 1yuxiangJ/tap",
                name="Baton",
                tag="Go · macOS",
                tag_bg=t["tag_baton_bg"],
                tag_fg=t["tag_baton_fg"],
                tag_w=92,
                desc1="Local build scheduler for parallel coding agents on",
                desc2="Apple Silicon. Shared FIFO jobserver, P/E-core",
                desc3="isolation & AIMD thermal pressure control.",
                footer_l="kqueue · PRIO_DARWIN_BG",
                accent_open=t["link_color"],
                icon_svg=icon_baton(t["ink"], t["tag_baton_bg"] if theme == "light" else t["accent_amber"]),
                slug="baton",
            ),
            encoding="utf-8",
        )
        (ASSETS / f"card-dreamer-{theme}.svg").write_text(
            render_finder_card(
                theme=theme,
                win_title="Dreamer.mcp",
                status_l="MCP Service · pgvector",
                status_r="Awake-Sleep Loop",
                name="Dreamer",
                tag="Python · MCP",
                tag_bg=t["tag_dreamer_bg"],
                tag_fg=t["tag_dreamer_fg"],
                tag_w=104,
                desc1="Awake-Sleep long-term memory agent for external",
                desc2="AI agents. Decouples fast ReAct recall from",
                desc3="asynchronous sleep consolidation & resolution.",
                footer_l="LangGraph · PostgreSQL",
                accent_open=t["link_color"],
                icon_svg=icon_dreamer(t["ink"], t["accent_iris"], t["accent_blue"], t["accent_green"]),
                slug="dreamer",
            ),
            encoding="utf-8",
        )

        # 4 Clickable Patch Cards
        for item in OSS_ITEMS:
            (ASSETS / f"oss-{item['slug']}-{theme}.svg").write_text(
                render_oss_card(theme, item), encoding="utf-8"
            )

    print(f"Generated Classic Mac System 7 SVG assets in {ASSETS}")


if __name__ == "__main__":
    main()
