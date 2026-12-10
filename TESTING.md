# Test record — 9 December 2026

Automated checks run in headless Chrome (1440 × 900) against `index.html` after `tools/apply_input_escaping.py` and `tools/apply_relabel.py` were applied, rebuilt from the unmodified download. The unmodified download is kept locally as `index.original.html` (not committed) and was tested alongside for comparison. Google Fonts were blocked during the run, so fallback fonts were used.

## Input escaping

Payload typed into each field: `<img src=x onerror="...">`

| Check | Original file | Patched file |
| --- | --- | --- |
| Mission name and objective | Script executed (3 times) | Not executed; shown as plain text |
| Accident summary and unit, saved-view name, note text, custom workspace name, search "nothing matches" message | Not tested individually | Not executed |
| After reload, with the payloads saved in localStorage | — | Not executed |
| Hostile values written directly into localStorage (note tag, ids, view mode, workspace id and name) | Script executed | Not executed; page loads normally |

## Regression checks on the patched file

| Check | Result |
| --- | --- |
| Page loads with no script errors | Pass |
| Universal search for "hormuz" | 6 results across object types; Enter selects the area on the globe |
| Add a monitoring rule ("any vessel comes within 150 km of port") | Rule added (5 rules); alerts rose from 18 to 30 within 4 seconds (the number varies with the simulated clock; 26 on an earlier run) |
| Timeline: step back five hours, return to live | Mode shows REPLAY −5.0 h, then LIVE |
| Sortable table (vessel tracker) | Ascending and descending order differ |
| Create mission | Board shows 6 missions |
| Add a note, reload | Note still present; three localStorage keys written |
| Custom workspace create, reload | Present in the workspace list |
| Panels populated | 380 vessel rows, 36 sensor views, 968 observations, 19 navigation entries |

## Interaction checks (after relabelling)

| Check | Result |
| --- | --- |
| Globe: mouse drag | View changes |
| Globe: scroll-wheel zoom | View changes |
| Globe: click to select | An object is selected and shown in the inspector |
| Camera viewer | Feed renders; "next" changes the feed and its details; "Sensors" filter shows 4 views; object counts and log update |
| Thermal lab | Renders; changing ship class and palette changes the image and the note |
| Workspaces | All five preset workspaces still hide and show modules after the heading renames |
| Keyboard | `?` opens the shortcut list, `M` cycles map mode, `Space` plays the timeline, `L` returns to live |
| Labels | New banner, header pill, renamed model table and observation panel present; no invented model names remain in the page text |
| Script errors during all of the above | None |

## Not tested

Other browsers, touch devices, screen readers, long-running sessions, and the remaining keyboard shortcuts. The camera, radar and thermal views were checked for rendering and controls only; they are visual demonstrations with nothing to verify behind them.
