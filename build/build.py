"""Génère site/index.html (FR) et site/en/index.html (EN) à partir de content.py.

    python build/build.py
"""
import json
import pathlib

from content import EN, FR

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
BASE = "https://zakaria-missoum.com"

CSS = r"""
:root {
  color-scheme: light;
  --paper: #EFEEEA; --surface: #FFFFFF; --tint: #E6E7E2;
  --ink: #0E2A47; --ink-2: #44566B; --line: #D5D6D0;
  --plan-line: #2E5C8E; --plan-grid: rgba(46,92,142,.14);
  --accent: #FFC53D; --accent-ink: #1B1400;
  --sf: #00A1E0; --d365: #2B5FB8; --ai: #7A5AF8;
  --ok: #1E8E5A;
  --font: "Hanken Grotesk", "Helvetica Neue", Arial, sans-serif;
  --mono: "IBM Plex Mono", "SFMono-Regular", Consolas, monospace;
  --measure: 1120px;
}
@font-face { font-family: "Hanken Grotesk"; font-style: normal; font-weight: 400; font-display: swap; src: url(/fonts/hanken-grotesk-latin-400-normal.woff2) format("woff2"); }
@font-face { font-family: "Hanken Grotesk"; font-style: normal; font-weight: 500; font-display: swap; src: url(/fonts/hanken-grotesk-latin-500-normal.woff2) format("woff2"); }
@font-face { font-family: "Hanken Grotesk"; font-style: normal; font-weight: 600; font-display: swap; src: url(/fonts/hanken-grotesk-latin-600-normal.woff2) format("woff2"); }
@font-face { font-family: "Hanken Grotesk"; font-style: normal; font-weight: 700; font-display: swap; src: url(/fonts/hanken-grotesk-latin-700-normal.woff2) format("woff2"); }
@font-face { font-family: "Hanken Grotesk"; font-style: italic; font-weight: 400; font-display: swap; src: url(/fonts/hanken-grotesk-latin-400-italic.woff2) format("woff2"); }
@font-face { font-family: "IBM Plex Mono"; font-style: normal; font-weight: 400; font-display: swap; src: url(/fonts/ibm-plex-mono-latin-400-normal.woff2) format("woff2"); }
@font-face { font-family: "IBM Plex Mono"; font-style: normal; font-weight: 500; font-display: swap; src: url(/fonts/ibm-plex-mono-latin-500-normal.woff2) format("woff2"); }
* { box-sizing: border-box; }
html { scroll-behavior: smooth; scroll-padding-top: 72px; }
@media (prefers-reduced-motion: reduce) { html { scroll-behavior: auto; } }
body { margin: 0; background: var(--paper); color: var(--ink); font-family: var(--font); font-size: 17px; line-height: 1.55; -webkit-font-smoothing: antialiased; text-rendering: optimizeLegibility; }
a { color: inherit; text-decoration: underline; text-decoration-thickness: 1px; text-underline-offset: 3px; }
a:hover { text-decoration-thickness: 2px; }
:focus-visible { outline: 3px solid var(--accent); outline-offset: 3px; border-radius: 2px; }
h1, h2, h3 { margin: 0; line-height: 1.1; font-weight: 700; letter-spacing: -0.015em; text-wrap: balance; }
h2 { font-size: clamp(1.7rem, 1.2rem + 1.6vw, 2.3rem); }
h3 { font-size: 1.15rem; letter-spacing: -0.005em; }
p { margin: 0; }
ul { margin: 0; padding: 0; list-style: none; }
.wrap { max-width: var(--measure); margin: 0 auto; padding-left: max(16px, env(safe-area-inset-left, 0px)); padding-right: max(16px, env(safe-area-inset-right, 0px)); }
.skip { position: absolute; left: -999px; top: 8px; background: var(--accent); color: var(--accent-ink); padding: 8px 12px; border-radius: 6px; z-index: 20; }
.skip:focus { left: 16px; }

/* Nav */
.nav { position: sticky; top: 0; z-index: 9; background: color-mix(in srgb, var(--paper) 90%, transparent); backdrop-filter: blur(10px); border-bottom: 1px solid var(--line); }
.nav .wrap { display: flex; align-items: center; justify-content: space-between; gap: 10px 20px; padding-block: 12px; flex-wrap: wrap; }
.brand { font-weight: 700; text-decoration: none; letter-spacing: -0.01em; display: inline-flex; align-items: center; gap: 10px; }
.brand img { width: 28px; height: 28px; border-radius: 7px; }
.nav ul { display: flex; gap: 4px 18px; flex-wrap: wrap; align-items: center; }
.nav li a { text-decoration: none; color: var(--ink-2); font-weight: 500; padding: 4px 0; border-bottom: 2px solid transparent; }
.nav li a:hover, .nav li a.on { color: var(--ink); border-bottom-color: var(--accent); }
.nav li a.lang { border: 1px solid var(--line); border-radius: 5px; padding: 2px 8px; font-size: .85rem; font-weight: 600; color: var(--ink); background: var(--surface); }

/* Hero */
.hero .wrap { display: grid; grid-template-columns: minmax(0, 1.05fr) minmax(0, 1fr); gap: clamp(28px, 5vw, 64px); align-items: center; padding-block: clamp(36px, 5vw, 64px) 28px; }
.id { display: flex; align-items: center; gap: 16px; margin-bottom: 22px; }
.id img { width: 76px; height: 76px; border-radius: 50%; object-fit: cover; box-shadow: 0 0 0 3px var(--surface), 0 0 0 4px var(--line); flex: none; }
.id .who { font-size: 1.15rem; font-weight: 700; letter-spacing: -0.01em; }
.id .role { color: var(--ink-2); font-weight: 500; font-size: .98rem; }
.status { display: inline-flex; align-items: center; gap: 8px; font-size: .92rem; font-weight: 500; color: var(--ink-2); margin-bottom: 14px; }
.status::before { content: ""; width: 9px; height: 9px; border-radius: 50%; background: var(--ok); box-shadow: 0 0 0 3px color-mix(in srgb, var(--ok) 22%, transparent); flex: none; }
.hero h1 { font-size: clamp(2.05rem, 1.4rem + 2.6vw, 3.4rem); max-width: 18ch; }
.hero .lead { margin-top: 18px; font-size: clamp(1.05rem, 1rem + .35vw, 1.18rem); max-width: 52ch; color: var(--ink-2); }
.cta { display: flex; gap: 12px; flex-wrap: wrap; margin-top: 26px; }
.btn { display: inline-flex; align-items: center; gap: 8px; padding: 12px 20px; border-radius: 6px; font-weight: 600; text-decoration: none; border: 1.5px solid transparent; }
.btn.primary { background: var(--accent); color: var(--accent-ink); }
.btn.primary:hover { filter: brightness(1.04); }
.btn.ghost { border-color: var(--line); color: var(--ink); background: var(--surface); }
.btn.ghost:hover { border-color: var(--ink-2); }
.btn svg { width: 16px; height: 16px; }

/* Stats band */
.stats .wrap { padding-block: 8px clamp(36px, 5vw, 56px); }
.stats ul { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); background: var(--surface); border: 1px solid var(--line); border-radius: 8px; }
.stats li { padding: 18px 20px; border-left: 1px solid var(--line); }
.stats li:first-child { border-left: 0; }
.stats b { display: block; font-size: 1.7rem; letter-spacing: -0.02em; line-height: 1.1; }
.stats span { display: block; margin-top: 4px; color: var(--ink-2); font-size: .92rem; line-height: 1.4; }
.with { margin-top: 12px; color: var(--ink-2); font-size: .95rem; }
.with strong { color: var(--ink); font-weight: 600; }

/* The plan */
.sheet { background: var(--surface); border: 1px solid var(--line); border-radius: 6px; padding: 6px; }
.plan { width: 100%; height: auto; display: block; }
.plan .grid-rect { fill: url(#dots); }
.plan .frame { fill: none; stroke: var(--plan-line); stroke-width: 1; opacity: .5; }
.plan .hdr { fill: var(--ink); font-family: var(--font); font-weight: 700; font-size: 15px; }
.plan .hdr-sub { fill: var(--ink-2); font-family: var(--font); font-size: 11px; }
.plan .tb { fill: var(--ink-2); font-family: var(--mono); font-size: 9.5px; }
.plan .tb-strong { fill: var(--ink); font-family: var(--mono); font-size: 9.5px; font-weight: 500; }
.plan .box { fill: var(--surface); stroke: var(--plan-line); stroke-width: 1; }
.plan .lbl { fill: var(--ink); font-family: var(--mono); font-size: 11.5px; font-weight: 500; }
.plan .sys { fill: var(--ink-2); font-family: var(--mono); font-size: 9px; }
.plan .link { fill: none; stroke: var(--plan-line); stroke-width: 1.3; stroke-dasharray: 100; stroke-dashoffset: 0; }
.plan .core-box { fill: color-mix(in srgb, var(--accent) 22%, var(--surface)); stroke: var(--ink); stroke-width: 1.4; }
.plan .dot { fill: var(--plan-line); }
.plan .crm-frame { fill: var(--surface); stroke: var(--ink); stroke-width: 1.2; stroke-dasharray: 5 4; }
.plan .core-t { fill: var(--ink); font-family: var(--font); font-weight: 700; font-size: 13px; }
.plan .tip { fill: var(--plan-line); }
.plan .row:hover .box, .plan .row.on .box { stroke: var(--ink); stroke-width: 1.6; fill: color-mix(in srgb, var(--accent) 28%, var(--surface)); }
.plan .row:hover .link, .plan .row.on .link { stroke: var(--ink); stroke-width: 1.8; }
.plan .row:hover .tip, .plan .row.on .tip { fill: var(--ink); }
.plan.draw .link { animation: draw 1.1s cubic-bezier(.4,0,.2,1) both; animation-delay: calc(var(--i) * 90ms + 250ms); }
@keyframes draw { from { stroke-dashoffset: 100; } to { stroke-dashoffset: 0; } }
@media (prefers-reduced-motion: reduce) { .plan.draw .link { animation: none; } }

/* Sections */
.section .wrap { padding-block: clamp(40px, 5vw, 64px); border-top: 1px solid var(--line); }
.section-head { margin-bottom: clamp(24px, 3vw, 36px); display: grid; gap: 10px; }
.section-head p { max-width: 64ch; font-size: 1.05rem; color: var(--ink-2); }
.num { font-family: var(--mono); font-size: .8rem; color: var(--plan-line); font-weight: 500; letter-spacing: .04em; display: block; margin-bottom: 10px; }

/* Expertise */
.cols { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 36px; }
.col h3 { margin-bottom: 10px; }
.col p { color: var(--ink-2); margin-bottom: 14px; }
.col ul, .tl ul { display: grid; gap: 7px; }
.col li, .tl li { padding-left: 18px; position: relative; }
.col li::before, .tl li::before { content: ""; position: absolute; left: 0; top: .66em; width: 8px; height: 2px; background: var(--plan-line); }

/* Livrables */
.deliv { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 16px; }
.dv { background: var(--surface); border: 1px solid var(--line); border-radius: 6px; padding: 20px 22px; display: grid; gap: 8px; align-content: start; }
.dv p { color: var(--ink-2); }
.dv .ex { font-size: .9rem; color: var(--ink); border-top: 1px dashed var(--line); padding-top: 8px; margin-top: 4px; }

/* Études de cas */
.cases { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 20px; }
.case { background: var(--surface); border: 1px solid var(--line); border-radius: 6px; padding: 24px; display: grid; gap: 14px; align-content: start; }
.case .ctx { color: var(--ink-2); font-size: .9rem; font-weight: 500; }
.case h3 { font-size: 1.2rem; }
.kpis { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }
.kpi { background: var(--paper); border-radius: 5px; padding: 10px 12px; }
.kpi b { display: block; font-size: 1.35rem; letter-spacing: -0.02em; line-height: 1.15; overflow-wrap: anywhere; }
.kpi span { font-size: .84rem; color: var(--ink-2); line-height: 1.35; display: block; }
.case dl { margin: 0; display: grid; gap: 10px; }
.case dt { font-weight: 600; font-size: .9rem; color: var(--ink-2); }
.case dd { margin: 2px 0 0; }
.case .res { border-top: 1px solid var(--line); padding-top: 12px; }
.case .res dd { font-weight: 500; }

/* Parcours */
.timeline { position: relative; padding-left: 26px; }
.timeline::before { content: ""; position: absolute; left: 5px; top: 10px; bottom: 10px; width: 2px; background: var(--line); }
.tl { position: relative; display: grid; grid-template-columns: 140px minmax(0, 1fr); gap: 8px 36px; padding-block: 18px; }
.tl::before { content: ""; position: absolute; left: -26px; top: 25px; width: 12px; height: 12px; border-radius: 50%; background: var(--paper); border: 2px solid var(--plan-line); }
.tl.now::before { background: var(--ok); border-color: var(--ok); box-shadow: 0 0 0 4px color-mix(in srgb, var(--ok) 20%, transparent); }
.tl time { font-variant-numeric: tabular-nums; color: var(--ink-2); font-weight: 500; padding-top: 2px; }
.tl.now time { color: var(--ink); }
.tl h3 { font-size: 1.12rem; }
.tl .org { color: var(--ink-2); font-weight: 500; }
.tl p, .tl ul { margin-top: 8px; max-width: 72ch; }

/* Produits */
.legend { display: flex; gap: 18px; flex-wrap: wrap; font-size: .88rem; color: var(--ink-2); margin-top: 4px; }
.legend span { display: inline-flex; align-items: center; gap: 6px; }
.tag { display: inline-block; width: 10px; height: 10px; flex: none; }
.tag.sf { background: var(--sf); border-radius: 50%; }
.tag.d { background: var(--d365); border-radius: 2px; }
.tag.ai { background: var(--ai); transform: rotate(45deg) scale(.85); border-radius: 1px; }
.products { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 16px; }
.prod { background: var(--surface); border: 1px solid var(--line); border-radius: 6px; padding: 20px 22px; display: grid; grid-template-columns: minmax(0, 1fr) auto; gap: 8px 16px; align-content: start; }
.prod .name { font-size: 1.2rem; font-weight: 700; letter-spacing: -0.01em; display: flex; align-items: center; gap: 12px; }
.prod .tile { width: 42px; height: 42px; border-radius: 9px; background: var(--paper); border: 1px solid var(--line); display: grid; place-items: center; flex: none; }
.prod .tile img { width: 28px; height: 28px; border-radius: 6px; }
.prod .name a { text-decoration: none; }
.prod .name a:hover { text-decoration: underline; }
.prod .st { font-size: .88rem; color: var(--ink-2); white-space: nowrap; padding-top: 10px; }
.prod .st.live { color: var(--ink); }
.prod .st.live::before { content: ""; display: inline-block; width: 8px; height: 8px; border-radius: 50%; background: var(--ok); margin-right: 7px; vertical-align: 1px; }
.prod p { grid-column: 1 / -1; color: var(--ink-2); }
.prod .for { grid-column: 1 / -1; display: flex; gap: 6px; align-items: center; font-size: .88rem; color: var(--ink-2); }

/* Distinctions et certifications */
.award { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1.1fr); gap: 28px; align-items: center; background: var(--surface); border: 1px solid var(--line); border-radius: 8px; padding: 22px; margin-bottom: 36px; }
.award img { width: 100%; height: auto; border-radius: 4px; border: 1px solid var(--line); display: block; }
.award .badge { display: inline-block; font-family: var(--mono); font-size: .78rem; font-weight: 500; background: color-mix(in srgb, var(--accent) 35%, var(--surface)); color: var(--accent-ink); padding: 3px 8px; border-radius: 4px; margin-bottom: 10px; }
.award h3 { font-size: 1.35rem; margin-bottom: 10px; }
.award p { color: var(--ink-2); }
.award .when { margin-top: 10px; font-size: .92rem; }
.award a.open { display: inline-block; margin-top: 12px; font-weight: 600; }
.certs { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 36px; }
.certs h3 { margin-bottom: 10px; }
.certs ul { display: grid; }
.certs li { padding: 8px 0; border-top: 1px solid var(--line); }
.verify { margin-top: 20px; color: var(--ink-2); }

/* Contact */
.contact { background: var(--tint); }
.contact .wrap { padding-block: clamp(40px, 5vw, 64px); display: grid; grid-template-columns: minmax(0, 1.1fr) minmax(0, 1fr); gap: 40px; align-items: start; }
.contact h2 { max-width: 16ch; }
.contact p { color: var(--ink-2); max-width: 48ch; margin-top: 14px; }
.terms { display: grid; gap: 8px; margin-top: 20px; }
.terms li { display: grid; grid-template-columns: 110px minmax(0, 1fr); gap: 12px; }
.terms li span:first-child { color: var(--ink-2); font-weight: 500; }
.mail { display: flex; align-items: center; gap: 10px; flex-wrap: wrap; margin-top: 24px; }
.mail code { font-family: var(--mono); font-size: 1rem; background: var(--surface); border: 1px solid var(--line); padding: 10px 14px; border-radius: 6px; user-select: all; overflow-wrap: anywhere; }
.mail button { font: inherit; font-weight: 600; padding: 10px 16px; border-radius: 6px; border: 1.5px solid var(--ink); background: transparent; color: var(--ink); cursor: pointer; }
.mail button.done { background: var(--accent); color: var(--accent-ink); border-color: var(--accent); }
.links { display: grid; }
.links a { display: grid; grid-template-columns: auto minmax(0, 1fr); gap: 14px; align-items: center; text-decoration: none; padding: 13px 0; border-top: 1px solid var(--line); }
.links a:last-child { border-bottom: 1px solid var(--line); }
.links a:hover .u { text-decoration: underline; }
.links .k { font-weight: 600; min-width: 90px; }
.links .u { color: var(--ink-2); overflow-wrap: anywhere; }

/* Footer */
.foot { color: var(--ink-2); font-size: .92rem; }
.foot .wrap { padding-block: 24px 32px; border-top: 1px solid var(--line); display: grid; gap: 16px; }
.foot .row { display: flex; justify-content: space-between; gap: 12px 24px; flex-wrap: wrap; align-items: center; }
.foot .row span:first-child { display: inline-flex; align-items: center; gap: 8px; }
.foot .row img { width: 18px; height: 18px; border-radius: 4px; }
.foot details { border: 1px solid var(--line); border-radius: 6px; background: var(--surface); }
.foot summary { cursor: pointer; padding: 12px 16px; font-weight: 600; color: var(--ink); }
.foot .legal { padding: 4px 16px 16px; display: grid; gap: 14px; max-width: 76ch; }
.foot .legal h3 { font-size: 1rem; }
.foot .legal dl { margin: 0; display: grid; grid-template-columns: 190px minmax(0, 1fr); gap: 6px 14px; }
.foot .legal dt { font-weight: 500; } .foot .legal dd { margin: 0; color: var(--ink); overflow-wrap: anywhere; }
.foot .legal p + p { margin-top: 8px; }

@media (max-width: 960px) {
  .stats ul { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .stats li:nth-child(3) { border-left: 0; }
  .stats li:nth-child(n+3) { border-top: 1px solid var(--line); }
}
@media (max-width: 880px) {
  .hero .wrap, .cols, .deliv, .cases, .products, .certs, .contact .wrap, .award { grid-template-columns: 1fr; }
  .hero h1 { max-width: none; }
  .tl { grid-template-columns: 1fr; gap: 2px; }
  .foot .legal dl { grid-template-columns: 1fr; }
  .nav ul { gap: 4px 14px; font-size: .95rem; }
}
@media (max-width: 600px) {
  .hero .sheet { display: none; }
  .nav .wrap { flex-wrap: nowrap; gap: 12px; }
  .nav .brand { flex: none; font-size: 0; gap: 0; }
  .nav nav { min-width: 0; flex: 1; }
  .nav ul { flex-wrap: nowrap; overflow-x: auto; scrollbar-width: none; justify-content: flex-start; padding-bottom: 2px; -webkit-mask-image: linear-gradient(90deg, #000 85%, transparent); mask-image: linear-gradient(90deg, #000 85%, transparent); }
  .nav ul::-webkit-scrollbar { display: none; }
  .nav li { flex: none; }
}
@media (max-width: 420px) {
  .id img { width: 64px; height: 64px; }
  .stats b { font-size: 1.45rem; }
}
"""

PLAN_ROWS = dict(
    title="Le CRM dans son SI", sub="migration, interfaces, données, agents",
    frame="CRM", mig="migration",
    left=[("ERP", "SAP, commandes"), ("ETL · intégration", "Talend, DataStage"), ("Historiques", "outils à retirer")],
    right=[("Agents IA", "Copilot Studio, Teams"), ("RPA · services", "robots, web services"), ("Data · BI", "data lake, Power BI")],
)
PLAN_ROWS_EN = dict(
    title="The CRM in its landscape", sub="migration, interfaces, data, agents",
    frame="CRM", mig="migration",
    left=[("ERP", "SAP, orders"), ("ETL · integration", "Talend, DataStage"), ("Legacy data", "tools to retire")],
    right=[("AI agents", "Copilot Studio, Teams"), ("RPA · services", "bots, web services"), ("Data · BI", "data lake, Power BI")],
)

DOWNLOAD = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M8 2v8m0 0 3-3M8 10 5 7M3 13h10" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def plan(t, d):
    W, NW, NH = 520, 146, 44
    LX, RX = 24, W - 24 - NW
    FX, FW, FY, FH = 204, 112, 96, 248
    ys = [84, 196, 308]
    out = [f'<svg class="plan draw" viewBox="0 0 {W} 430" role="img" aria-labelledby="plan-title plan-desc">',
           f'<title id="plan-title">{t["plan_title"]}</title><desc id="plan-desc">{t["plan_desc"]}</desc>',
           '<defs><pattern id="dots" width="20" height="20" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r="1" fill="var(--plan-grid)"/></pattern>',
           '<marker id="tip" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="tip" d="M0 0 L8 4 L0 8 z"/></marker></defs>',
           f'<rect class="grid-rect" x="0" y="0" width="{W}" height="430"/><rect class="frame" x="8" y="8" width="504" height="414"/>',
           f'<text class="hdr" x="24" y="44">{d["title"]}</text><text class="hdr-sub" x="24" y="60">{d["sub"]}</text>']
    targets = [FY + 40, FY + FH / 2, FY + FH - 40]
    i = 0
    for side, nodes in (("l", d["left"]), ("r", d["right"])):
        for k, (name, sub) in enumerate(nodes):
            x = LX if side == "l" else RX
            y = ys[k]
            ny = y + NH / 2
            x0, x1 = (x + NW, FX) if side == "l" else (x, FX + FW)
            mx = (x0 + x1) / 2
            path = f"M{x0} {ny} C{mx} {ny} {mx} {targets[k]} {x1} {targets[k]}"
            out.append(f'<g class="row" style="--i:{i}"><path class="link" pathLength="100" d="{path}" /><circle class="dot" cx="{x0}" cy="{ny}" r="3"/><circle class="dot" cx="{x1}" cy="{targets[k]}" r="3"/>'
                       f'<rect class="box" x="{x}" y="{y}" width="{NW}" height="{NH}" rx="3"/>'
                       f'<text class="lbl" x="{x + 10}" y="{y + 19}">{name}</text><text class="sys" x="{x + 10}" y="{y + 34}">{sub}</text></g>')
            i += 1
    bx, bw, bh = FX + 10, FW - 20, 52
    y1, y2 = FY + 34, FY + FH - 34 - bh
    cx = FX + FW / 2
    out.append(f'<g class="core"><rect class="crm-frame" x="{FX}" y="{FY}" width="{FW}" height="{FH}" rx="6"/>'
               f'<text class="sys" x="{FX + 10}" y="{FY + 18}">{d["frame"]}</text>'
               f'<rect class="box core-box" x="{bx}" y="{y1}" width="{bw}" height="{bh}" rx="4"/>'
               f'<text class="core-t" x="{cx}" y="{y1 + 31}" text-anchor="middle">Salesforce</text>'
               f'<rect class="box core-box" x="{bx}" y="{y2}" width="{bw}" height="{bh}" rx="4"/>'
               f'<text class="core-t" x="{cx}" y="{y2 + 31}" text-anchor="middle">Dynamics 365</text>'
               f'<path class="link mig" pathLength="100" d="M{cx} {y1 + bh + 4} V{y2 - 4}" marker-start="url(#tip)" marker-end="url(#tip)"/>'
               f'<text class="sys" transform="translate({cx + 13} {(y1 + bh + y2) / 2}) rotate(-90)" text-anchor="middle">{d["mig"]}</text></g>')
    out.append('<line x1="24" y1="388" x2="496" y2="388" stroke="var(--plan-line)" stroke-width="1" opacity=".5"/>'
               f'<text class="tb-strong" x="24" y="406">PLAN CRM · SI</text><text class="tb" x="140" y="406">{t["plan_rev"]}</text>'
               f'<text class="tb" x="316" y="406">{t["plan_by"]}</text><text class="tb" x="24" y="418">{t["plan_foot"]}</text></svg>')
    return "\n".join(out)


def tags(kinds):
    return "".join(f'<i class="tag {k}"></i>' for k in kinds)


def page(t, rows):
    other = BASE + t["other_path"]
    nav = "".join(f'<li><a href="#{a}">{l}</a></li>' for a, l in t["nav"])
    nav += f'<li><a class="lang" href="{t["other_path"]}" hreflang="{"en" if t["lang"] == "fr" else "fr"}" lang="{"en" if t["lang"] == "fr" else "fr"}" title="{t["other_name"]}">{t["other_label"]}</a></li>'
    stats = "".join(f"<li><b>{v}</b><span>{l}</span></li>" for v, l in t["stats"])
    cols = ""
    for i, (h, p, items) in enumerate(t["cols"], 1):
        cols += f'<div class="col"><span class="num">0{i}</span><h3>{h}</h3><p>{p}</p><ul>{"".join(f"<li>{x}</li>" for x in items)}</ul></div>'
    deliv = ""
    for i, (h, p, ex) in enumerate(t["deliv"], 1):
        deliv += f'<article class="dv"><span class="num">0{i}</span><h3>{h}</h3><p>{p}</p><p class="ex">{ex}</p></article>'
    cases = ""
    for ctx, h, kpis, c, r, res in t["cases"]:
        k = "".join(f'<div class="kpi"><b>{v}</b><span>{l}</span></div>' for v, l in kpis)
        cases += (f'<article class="case"><div class="ctx">{ctx}</div><h3>{h}</h3><div class="kpis">{k}</div><dl>'
                  f'<div><dt>{t["ctx_l"]}</dt><dd>{c}</dd></div><div><dt>{t["role_l"]}</dt><dd>{r}</dd></div>'
                  f'<div class="res"><dt>{t["res_l"]}</dt><dd>{res}</dd></div></dl></article>')
    tl = ""
    for i, (dt, when, h, org, p, items) in enumerate(t["timeline"]):
        body = f"<p>{p}</p>" if p else "<ul>" + "".join(f"<li>{x}</li>" for x in items) + "</ul>"
        tl += f'<article class="tl{" now" if i == 0 else ""}"><time datetime="{dt}">{when}</time><div><h3>{h}</h3><div class="org">{org}</div>{body}</div></article>'
    prods = ""
    for img, name, url, st, live, p, kinds, for_ in t["products"]:
        n = f'<a href="{url}">{name}</a>' if url else name
        prods += (f'<article class="prod"><div class="name"><span class="tile"><img src="/img/{img}" alt="" width="28" height="28"></span>{n}</div>'
                  f'<div class="st{" live" if live else ""}">{st}</div><p>{p}</p><div class="for">{tags(kinds)}{for_}</div></article>')
    certs = "".join(f'<div><h3>{h}</h3><ul>{"".join(f"<li>{x}</li>" for x in items)}</ul></div>' for h, items in t["certs"])
    terms = "".join(f"<li><span>{k}</span><span>{v}</span></li>" for k, v in t["terms"])
    legal = ""
    for h, rows_ in t["legal"]:
        legal += f'<div><h3>{h}</h3><dl>{"".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in rows_)}</dl></div>'
    legal += f'<div><h3>{t["privacy_h"]}</h3><p>{t["privacy"]}</p></div>'
    legal += f'<div><h3>{t["marks_h"]}</h3>{"".join(f"<p>{m}</p>" for m in t["marks"])}</div>'
    ld = {"@context": "https://schema.org", "@type": "Person", "name": "Zakaria Missoum",
          "jobTitle": "CRM & Data Architect, Salesforce and Dynamics 365", "image": BASE + "/img/zakaria-missoum.jpg",
          "url": BASE + t["path"], "worksFor": {"@type": "Organization", "name": "ZKLOUD"},
          "award": "M&S Innovation Awards 2026, TotalEnergies (Realization Challenge)",
          "sameAs": ["https://www.linkedin.com/in/zakaria-missoum", "https://github.com/zmissoum",
                     "https://www.malt.fr/profile/zakariamissoum", "https://www.salesforce.com/trailblazer/zakariamissoum"]}
    script = f"""
(function () {{
  var btn = document.getElementById('copy'), mail = document.getElementById('mail');
  if (btn && mail) {{
    btn.addEventListener('click', function () {{
      function done() {{ btn.textContent = {json.dumps(t["copied"])}; btn.classList.add('done'); setTimeout(function () {{ btn.textContent = {json.dumps(t["copy"])}; btn.classList.remove('done'); }}, 2200); }}
      function fallback() {{ var r = document.createRange(); r.selectNodeContents(mail); var s = window.getSelection(); s.removeAllRanges(); s.addRange(r); try {{ document.execCommand('copy'); done(); }} catch (e) {{ btn.textContent = {json.dumps(t["copy_fail"])}; }} }}
      if (navigator.clipboard && navigator.clipboard.writeText) {{ navigator.clipboard.writeText(mail.textContent).then(done, fallback); }} else {{ fallback(); }}
    }});
  }}
  var rows = document.querySelectorAll('.plan .row');
  rows.forEach(function (row) {{
    row.addEventListener('mouseenter', function () {{ rows.forEach(function (r) {{ r.classList.remove('on'); }}); row.classList.add('on'); }});
    row.addEventListener('mouseleave', function () {{ row.classList.remove('on'); }});
  }});
  if ('IntersectionObserver' in window) {{
    var links = {{}};
    document.querySelectorAll('.nav li a[href^="#"]').forEach(function (a) {{ links[a.getAttribute('href').slice(1)] = a; }});
    var io = new IntersectionObserver(function (entries) {{
      entries.forEach(function (e) {{
        if (e.isIntersecting && links[e.target.id]) {{ Object.keys(links).forEach(function (k) {{ links[k].classList.remove('on'); }}); links[e.target.id].classList.add('on'); }}
      }});
    }}, {{ rootMargin: '-45% 0px -50% 0px' }});
    Object.keys(links).forEach(function (id) {{ var el = document.getElementById(id); if (el) io.observe(el); }});
  }}
}})();
"""
    return f"""<!doctype html>
<html lang="{t["lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t["title"]}</title>
<meta name="description" content="{t["description"]}">
<meta name="theme-color" content="#EFEEEA">
<link rel="canonical" href="{BASE}{t["path"]}">
<link rel="alternate" hreflang="fr" href="{BASE}/">
<link rel="alternate" hreflang="en" href="{BASE}/en/">
<link rel="alternate" hreflang="x-default" href="{BASE}/">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:title" content="{t["title"]}">
<meta property="og:description" content="{t["description"]}">
<meta property="og:url" content="{BASE}{t["path"]}">
<meta property="og:image" content="{BASE}/img/{"og-image.jpg" if t["lang"] == "fr" else "og-image-en.jpg"}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="627">
<meta property="og:image:alt" content="Zakaria Missoum, {"architecte CRM & Data" if t["lang"] == "fr" else "CRM & Data architect"}">
<meta property="og:site_name" content="Zakaria Missoum">
<meta name="twitter:card" content="summary_large_image">
<meta property="og:type" content="website">
<meta property="og:locale" content="{"fr_FR" if t["lang"] == "fr" else "en_GB"}">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<link rel="preload" href="/fonts/hanken-grotesk-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/hanken-grotesk-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<style>{CSS}</style>
</head>
<body>
<a class="skip" href="#top">{t["skip"]}</a>
<header class="nav">
  <div class="wrap">
    <a class="brand" href="{t["path"]}#top"><img src="/favicon.svg" alt="" width="28" height="28">Zakaria Missoum</a>
    <nav aria-label="{t["nav_label"]}"><ul>{nav}</ul></nav>
  </div>
</header>

<main id="top">
<section class="hero">
  <div class="wrap">
    <div>
      <div class="id">
        <picture><source srcset="/img/zakaria-missoum.webp" type="image/webp"><img src="/img/zakaria-missoum.jpg" alt="{t["portrait_alt"]}" width="76" height="76"></picture>
        <div><div class="who">Zakaria Missoum</div><div class="role">{t["role"]}</div></div>
      </div>
      <p class="status">{t["status"]}</p>
      <h1>{t["h1"]}</h1>
      <p class="lead">{t["lead"]}</p>
      <div class="cta">
        <a class="btn primary" href="#contact">{t["cta_contact"]}</a>
        <a class="btn ghost" href="{t["cv_file"]}">{DOWNLOAD}{t["cta_cv"]}</a>
      </div>
    </div>
    <div class="sheet">
{plan(t, rows)}
    </div>
  </div>
</section>

<section class="stats" aria-label="{t["stats_label"]}">
  <div class="wrap">
    <ul>{stats}</ul>
    <p class="with">{t["with_label"]} <strong>{t["with_list"]}</strong></p>
  </div>
</section>

<section class="section" id="expertise">
  <div class="wrap">
    <div class="section-head"><h2>{t["expertise_h"]}</h2><p>{t["expertise_p"]}</p></div>
    <div class="cols">{cols}</div>
  </div>
</section>

<section class="section" id="livrables">
  <div class="wrap">
    <div class="section-head"><h2>{t["deliv_h"]}</h2><p>{t["deliv_p"]}</p></div>
    <div class="deliv">{deliv}</div>
  </div>
</section>

<section class="section" id="cas">
  <div class="wrap">
    <div class="section-head"><h2>{t["cases_h"]}</h2><p>{t["cases_p"]}</p></div>
    <div class="cases">{cases}</div>
  </div>
</section>

<section class="section" id="parcours">
  <div class="wrap">
    <div class="section-head"><h2>{t["path_h"]}</h2><p>{t["path_p"]}</p></div>
    <div class="timeline">{tl}</div>
  </div>
</section>

<section class="section" id="produits">
  <div class="wrap">
    <div class="section-head"><h2>{t["prod_h"]}</h2><p>{t["prod_p"]}</p>
      <div class="legend" aria-hidden="true"><span><i class="tag sf"></i>{t["legend"]}</span><span><i class="tag d"></i>{t["legend_d"]}</span><span><i class="tag ai"></i>{t["legend_ai"]}</span></div>
    </div>
    <div class="products">{prods}</div>
  </div>
</section>

<section class="section" id="distinctions">
  <div class="wrap">
    <div class="section-head"><h2>{t["award_h"]}</h2><p>{t["award_p"]}</p></div>
    <div class="award">
      <a href="/img/certificat-ms-innovation-awards-2026-scan.jpg"><img src="/img/certificat-ms-innovation-awards-2026-scan-mini.jpg" alt="{t["award_alt"]}" width="720" height="496"></a>
      <div>
        <span class="badge">TotalEnergies · 2026</span>
        <h3>{t["award_title"]}</h3>
        <p>{t["award_text"]}</p>
        <p class="when">{t["award_date"]}</p>
        <a class="open" href="/img/certificat-ms-innovation-awards-2026-scan.jpg">{t["award_open"]}</a>
      </div>
    </div>
    <div class="certs">{certs}</div>
    <p class="verify">{t["verify"]}</p>
  </div>
</section>

<section class="contact" id="contact">
  <div class="wrap">
    <div>
      <h2>{t["contact_h"]}</h2>
      <p>{t["contact_p"]}</p>
      <ul class="terms">{terms}</ul>
      <div class="mail"><code id="mail">zakaria.missoum.pro@gmail.com</code><button type="button" id="copy">{t["copy"]}</button></div>
    </div>
    <div class="links">
      <a href="https://www.linkedin.com/in/zakaria-missoum"><span class="k">LinkedIn</span><span class="u">linkedin.com/in/zakaria-missoum</span></a>
      <a href="https://www.malt.fr/profile/zakariamissoum"><span class="k">Malt</span><span class="u">malt.fr/profile/zakariamissoum</span></a>
      <a href="https://github.com/zmissoum"><span class="k">GitHub</span><span class="u">github.com/zmissoum</span></a>
      <a href="https://www.salesforce.com/trailblazer/zakariamissoum"><span class="k">Trailblazer</span><span class="u">salesforce.com/trailblazer/zakariamissoum</span></a>
      <a href="{t["cv_file"]}"><span class="k">CV</span><span class="u">{t["cv_link"]}</span></a>
    </div>
  </div>
</section>
</main>

<footer class="foot" id="mentions">
  <div class="wrap">
    <div class="row"><span><img src="/img/zkloud.svg" alt="ZKLOUD" width="18" height="18">{t["foot_left"]}</span><span>{t["foot_right"]}</span></div>
    <details><summary>{t["legal_sum"]}</summary><div class="legal">{legal}</div></details>
  </div>
</footer>
<script>{script}</script>
</body>
</html>
"""


if __name__ == "__main__":
    (SITE / "index.html").write_text(page(FR, PLAN_ROWS), encoding="utf-8")
    (SITE / "en").mkdir(exist_ok=True)
    (SITE / "en" / "index.html").write_text(page(EN, PLAN_ROWS_EN), encoding="utf-8")
    print("ok")
