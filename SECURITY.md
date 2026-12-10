# Security notes

Meridian Orbital is a static page with no server, accounts or shared data. The only untrusted input is text the user types into their own browser.

## Fixed before public release

The original prototype inserted typed text into the page as HTML. `tools/apply_input_escaping.py` applies these changes to `index.html`:

| Input | Fix |
| --- | --- |
| Mission name and objective | Escaped when read from the form |
| Accident summary and unit | Escaped when read from the form |
| Analyst notes | Escaped when created |
| Saved view name | Escaped when read from the form |
| Custom workspace name | Escaped when read from the form; shown unescaped only inside the text field when editing |
| Search-palette "nothing matches" message | Query escaped before display |
| Notes, saved views and custom workspaces reloaded from localStorage | Re-escaped and validated on load (tag names, ids, numeric view fields) |

Escaping converts `& < > " '` to HTML entities.

## Known residual behaviour

- Text is stored escaped, so labels drawn on the canvas (mission label on the globe, timeline hover) and toast messages may show entities such as `&amp;` for those characters.
- The page builds most of its interface with `innerHTML`. Escaping at the boundary is a containment fix, not a redesign.
- There is no Content-Security-Policy, because the application is a single inline script.
