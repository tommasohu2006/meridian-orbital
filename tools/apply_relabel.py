#!/usr/bin/env python3
"""Relabel Meridian Orbital so the interface states plainly that it is a simulation.

Usage:  python3 tools/apply_relabel.py index.html
Run after apply_input_escaping.py. Text and colour changes only; no behaviour changes.
Every anchor must occur exactly once. If any check fails nothing is written.
"""
import sys, re, pathlib

PATCHES = [
 ("banner text", '<div class="classbar">Unclassified // Notional data // Concept mock-up</div>',
  '<div class="classbar">Meridian Orbital — Experimental Simulation · All data synthetic</div>'),
 ("banner colour", "--banner:#2fbf71; --banner-fg:#04150b;", "--banner:#1b2a44; --banner-fg:#cfe0f5;"),
 ("header pill", '<span class="pill vio" title="Not a live product">Concept mock-up</span>',
  '<span class="pill vio" title="Educational prototype. Not a live product">Experimental simulation</span>'),
 ("ticker label", '<div class="ticker" aria-label="Live incidents"><span class="tklab">LIVE</span>',
  '<div class="ticker" aria-label="Simulated incidents"><span class="tklab">SIM</span>'),
 ("kpi satellites", '<span class="lbl">Satellites tracked</span>', '<span class="lbl">Simulated satellites</span>'),
 ("kpi detections", '<span class="lbl">Detections · 24h</span>', '<span class="lbl">Simulated observations · 24h</span>'),
 ("kpi trend", '<span class="d up">+22% vs 7-day avg</span>', '<span class="d fl">illustrative figure</span>'),
 ("kpi vessels", '<span class="lbl">Vessels tracked</span>', '<span class="lbl">Simulated vessels</span>'),
 ("kpi vessels source", '<span class="d up">AIS + imagery derived</span>', '<span class="d fl">generated in the browser</span>'),
 ("kpi flights", '<span class="lbl">Flights tracked</span>', '<span class="lbl">Simulated flights</span>'),
 ("kpi flights source", '<span class="d up">ADS-B + derived</span>', '<span class="d fl">generated in the browser</span>'),
 ("notifications count", 'id="notCount">live<', 'id="notCount">simulated<'),
 ("model matrix title", '<h2>AI model matrix</h2><span class="count">precision · AOI test set</span>',
  '<h2>Illustrative Model Concepts — No Models Executed</h2><span class="count">placeholder values</span>'),
 ("model matrix columns", "<th>Tessera</th><th>YOLOv5</th><th>Mask R-CNN</th>",
  "<th>Concept A</th><th>Concept B</th><th>Concept C</th>"),
 ("observation panel label", 'aria-label="Detection alert"', 'aria-label="Simulated sensor observation"'),
 ("observation panel title", "<h2>Detection alert</h2>", "<h2>Simulated sensor observation</h2>"),
 ("observation pill", '<span class="pill wait" id="detState">Pending</span>',
  '<span class="pill vio">Simulated</span><span class="pill wait" id="detState">Pending</span>'),
 ("score label", '<span class="lbl">Algorithm score</span>', '<span class="lbl">Illustrative scores · no model executed</span>'),
 ("shortcut text", "Previous / next detection alert", "Previous / next simulated observation"),
 ("detections chart", "last 7 days · all regions", "simulated · last 7 days"),
 ("risk watchlist", "behavioural indicators", "randomly generated · illustrative"),
 ("region heading", "<h2>Region intelligence</h2>", "<h2>Region analytics</h2>"),
 ("region nav", "['Region intel','#region-intel']", "['Region analytics','#region-intel']"),
 ("camera log", "detected · conf", "simulated object · score"),
 ("notification 1", "'Submarine detected at area of interest'", "'Simulated observation at area of interest'"),
 ("notification 2", "'Model drift flagged: Semi-submersible class'", "'Simulated notice: review queue growing'"),
 ("reject notice", "rejected; model feedback logged", "rejected; review logged"),
 ("context button", "Open detection in context", "Open observation in context"),
 ("footer", "Meridian Orbital is a fictional product. Every asset, detection and location label here is notional.",
  "Meridian Orbital is an independent educational simulation prototype. Every object, observation, event and sensor output is synthetic. No real-world data, surveillance capability or AI model is used."),
]
SCORE = re.compile(r"sc:\[\['[^']+',([\d.]+)\],\['[^']+',([\d.]+)\]\]")

def main():
    if len(sys.argv) != 2: sys.exit(__doc__)
    path = pathlib.Path(sys.argv[1]); src = path.read_text(encoding="utf-8")
    if "Experimental Simulation · All data synthetic" in src:
        sys.exit("Already relabelled. Nothing done.")
    if "function esc(s){" not in src:
        sys.exit("Run apply_input_escaping.py first.")
    bad = [f"  {l}: found {src.count(a)} times (need exactly 1)" for l, a, _ in PATCHES if src.count(a) != 1]
    n_scores = len(SCORE.findall(src))
    if n_scores == 0: bad.append("  score names: none found")
    if bad: sys.exit("Not applied. Anchor check failed:\n" + "\n".join(bad))
    for _, a, b in PATCHES: src = src.replace(a, b)
    src = SCORE.sub(lambda m: f"sc:[['Illustrative score A',{m.group(1)}],['Illustrative score B',{m.group(2)}]]", src)
    path.write_text(src, encoding="utf-8")
    print(f"Applied {len(PATCHES)} label changes and renamed score labels on {n_scores} simulated observations.")

if __name__ == "__main__": main()
