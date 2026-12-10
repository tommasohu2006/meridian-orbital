#!/usr/bin/env python3
"""Apply the input-escaping fixes described in SECURITY.md to index.html.

Usage:  python3 tools/apply_input_escaping.py index.html
Every anchor must occur exactly once. If any check fails nothing is written.
A backup is saved next to the file as index.original.html on first run.
"""
import sys, shutil, pathlib

HELPERS = (
    "function esc(s){return String(s==null?'':s).replace(/[&<>\"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','\"':'&quot;',\"'\":'&#39;'}[c]})}"
    "function unesc(s){return String(s==null?'':s).replace(/&lt;/g,'<').replace(/&gt;/g,'>').replace(/&quot;/g,'\"').replace(/&#39;/g,\"'\").replace(/&amp;/g,'&')}"
    "function resc(s){return esc(unesc(s))}"
    "function safeId(s){return String(s==null?'':s).replace(/[^A-Za-z0-9_-]/g,'')}\n"
)

# (label, anchor, replacement)
PATCHES = [
    ("helpers", "/* ---------- thermal signature lab ---------- */",
     HELPERS + "/* ---------- thermal signature lab ---------- */"),
    ("mission name", "const name=$('#mfName').value.trim();",
     "const name=esc($('#mfName').value.trim());"),
    ("mission objective", "$('#mfObj').value.trim()||'Objective not set.'",
     "esc($('#mfObj').value.trim())||'Objective not set.'"),
    ("accident summary", "title:$('#cfSum').value.trim()||",
     "title:esc($('#cfSum').value.trim())||"),
    ("accident unit", "unit:$('#cfUnit').value.trim()||'Unknown unit'",
     "unit:esc($('#cfUnit').value.trim())||'Unknown unit'"),
    ("note text", "function addNote(o,text,tag){const n={",
     "function addNote(o,text,tag){text=esc(text);const n={"),
    ("notes on load", "Correction:'#ff6a5c'};",
     "Correction:'#ff6a5c'};NOTES=(Array.isArray(NOTES)?NOTES:[]).filter(function(n){return n&&typeof n==='object'}).map(function(n){n.text=resc(n.text);n.title=resc(n.title);n.id=safeId(n.id);n.k=String(n.k||'');n.kind=safeId(n.kind);if(!NTAG[n.tag])n.tag='Assessment';n.t=+n.t||Date.now();n.pt=+n.pt||n.t;return n});"),
    ("view name", "const name=$('#viewName').value.trim()||`View ${VIEWS.length+1}`;",
     "const name=esc($('#viewName').value.trim())||`View ${VIEWS.length+1}`;"),
    ("views on load", "function saveViews(){",
     "VIEWS=(Array.isArray(VIEWS)?VIEWS:[]).filter(function(v){return v&&typeof v==='object'}).map(function(v){return{name:resc(v.name),lon:+v.lon||0,lat:+v.lat||0,zoom:+v.zoom||1,mode:safeId(v.mode),layers:v.layers&&typeof v.layers==='object'?v.layers:undefined}});function saveViews(){"),
    ("workspace name", "const name=$('#wsName').value.trim();const keys=",
     "const name=esc($('#wsName').value.trim());const keys="),
    ("workspace name in editor", "$('#wsName').value=wsEditing?wsEditing.name:'';",
     "$('#wsName').value=wsEditing?unesc(wsEditing.name):'';"),
    ("workspaces on load", "LAYOUT.custom=Array.isArray(savedLayout.custom)?savedLayout.custom:[];",
     "LAYOUT.custom=(Array.isArray(savedLayout.custom)?savedLayout.custom:[]).filter(function(c){return c&&typeof c==='object'}).map(function(c){return{id:safeId(c.id),name:resc(c.name),keys:(Array.isArray(c.keys)?c.keys:[]).map(safeId)}});"),
    ("palette empty message", "Nothing matches \"${$('#palQ').value}\".",
     "Nothing matches \"${esc($('#palQ').value)}\"."),
]

def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    path = pathlib.Path(sys.argv[1])
    src = path.read_text(encoding="utf-8")
    if "function esc(s){" in src:
        sys.exit("Already patched: function esc() is present. Nothing done.")
    problems = [f"  {label}: found {src.count(a)} times (need exactly 1)"
                for label, a, _ in PATCHES if src.count(a) != 1]
    if problems:
        sys.exit("Not applied. Anchor check failed:\n" + "\n".join(problems))
    backup = path.with_name(path.stem + ".original" + path.suffix)
    if not backup.exists():
        shutil.copy2(path, backup)
    for _, a, b in PATCHES:
        src = src.replace(a, b)
    path.write_text(src, encoding="utf-8")
    print(f"Applied {len(PATCHES)} patches to {path}. Backup: {backup.name}")

if __name__ == "__main__":
    main()
