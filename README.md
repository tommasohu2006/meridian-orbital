# Meridian Orbital

> **An independent educational and experimental simulation prototype, not an operational intelligence service.**
> Every vessel, aircraft, satellite, detection, alert, location label and metric in this project is synthetic. Meridian Orbital is a fictional product name. No real-world tracking, surveillance or targeting data is used or produced.

Meridian Orbital is an independent, AI-assisted educational prototype: a browser-based simulation of a geospatial operations console. It explores geospatial visualization, complex systems, structured information and human decision-support interfaces. It draws an interactive globe, populates it with a fictional world of moving objects, and lets a user set monitoring rules, review alerts, replay events on a timeline, compare regions and record notes.

I built it to learn how operational software turns many moving objects into something a person can reason about and act on.

## Problem statement

Operational decision-support tools have to do four things at once: show where things are, structure them as records a person can query, flag the events that matter, and keep a human in charge of the judgement. I wanted to understand how those four pieces fit together by building a small, self-contained version of each, using invented data so that the focus stayed on system structure.

## What is implemented

| Area | Status | Notes |
| --- | --- | --- |
| Interactive globe (drag, zoom, fly-to, follow, five map modes) | Functional | Custom orthographic projection on Canvas 2D |
| Universal search across all object types (`⌘K` or `/`) | Functional | |
| Timeline with play, step, replay and projection | Functional, simulated data | Moving objects rewind; stored events do not |
| Monitoring rules and alert inbox | Functional, simulated data | Rules evaluated every 3 seconds |
| Observation log from simulated sensors | Functional, simulated data | Geometric footprint tests |
| Missions and collection requests | Functional, simulated data | Request status advances on a timer |
| Region comparison (now vs −6 / −24 / −72 h) | Functional, simulated data | |
| Object records, connections, compare tray | Functional, simulated data | |
| Analyst notes, saved views, workspaces | Functional | Stored in browser localStorage |
| Sortable tables, keyboard shortcuts | Functional | |
| Camera, radar, sonar, RF and thermal views | Visual demonstration only | Procedural animations; no sensor or model behind them |
| "Simulated sensor observation" cards and the "Illustrative Model Concepts" table | Visual demonstration only | Hard-coded placeholder values, labelled as such in the interface; **no AI model runs** |
| Risk scores, freight rates, port waits, charts | Visual demonstration only | Seeded random numbers |
| Real external data, backend, accounts, tests, packaging | Not implemented | |

## Architecture

```
┌──────────────────┐ ┌──────────────────────┐ ┌──────────────────────┐
│ Fixed seed data  │ │ Seeded random        │ │ Clock and timeline   │
│ ports, areas,    │ │ generator: vessels,  │ │ playhead sets        │
│ lanes, coasts    │ │ flights, satellites  │ │ simulation time      │
└────────┬─────────┘ └──────────┬───────────┘ └──────────┬───────────┘
         └──────────────────────┼────────────────────────┘
                                ▼
        ┌───────────────────────────────────────────────────┐
        │ Simulation step: position = f(simulation time)    │
        └───────┬──────────────────┬──────────────────┬─────┘
                ▼                  ▼                  ▼
        ┌──────────────┐  ┌────────────────┐  ┌────────────────────┐
        │ Rules engine │  │ Sensor sweep   │  │ Object model       │
        │ → alerts     │  │ → observations │  │ title, position,   │
        │              │  │                │  │ links, search      │
        └──────┬───────┘  └───────┬────────┘  └─────────┬──────────┘
               ▼                  ▼                     ▼
        ┌──────────────┐  ┌────────────────┐  ┌────────────────────┐
        │ Canvas 2D    │  │ SVG and HTML   │  │ localStorage       │
        │ globe, feeds │  │ charts, tables │  │ notes, views,      │
        │              │  │                │  │ layout             │
        └──────────────┘  └────────────────┘  └────────────────────┘
```

Everything runs inside one browser tab. There is no server and no network call in the application code.

## Technology stack

- HTML, CSS and plain JavaScript (ES2015+) in a single file of about 2,700 lines
- Canvas 2D for the globe and animated views; inline SVG for charts
- Browser localStorage for persistence
- Google Fonts (Barlow, Barlow Condensed, IBM Plex Mono) as the only external resource
- No frameworks, libraries, build tools or backend

## Simulation methodology

- **Deterministic world.** A seeded pseudo-random generator creates the same vessels, flights and satellites on every load. A few display values (observation confidence, visual noise) use unseeded randomness.
- **Time-driven movement.** Each object's position is computed directly from simulation time: vessels along great-circle shipping lanes, patrol circles or fishing grounds; aircraft between city pairs; satellites on simplified circular orbits; trains along rail corridors. Objects do not interact.
- **Timeline.** The playhead maps to simulation time at a fixed ratio, which allows replay and forward projection.
- **Rules.** A rule is a subject (vessel type, aircraft, earthquake), a condition (enters area, enters chokepoint, inside storm cone, near port, magnitude threshold) and an optional target. Matches raise one alert per object and re-arm when the object leaves.
- **Observations.** For each simulated sensor, objects inside its footprint or range (tested with a dot product on the unit sphere) produce an observation record. Twenty-four hours are back-filled at load.
- **What is not modelled.** Real orbital mechanics, weather, collisions, communications, sensor physics, detection algorithms.

## Data model

All data lives in in-memory JavaScript arrays created at load.

| Object | Approximate count | Source |
| --- | --- | --- |
| Vessels | 380 rows in the tracker at load | Generated along 47 lanes, patrols and fishing areas |
| Aircraft | 140 | Generated between city pairs |
| Satellites | 36 + 196 swarm | Named list plus generated |
| Drones | 10 | Hand-written |
| Ports / areas of interest | 67 / 31 | Hand-written |
| Camera and sensor views | 36 | Hand-written, procedurally drawn |
| Accident cases, earthquakes, fire hotspots, storms | 29 / 14 / 127 / 4 | Hand-written or generated; fictional |
| Rules, alerts, missions, observations, notes | created at run time | |

Persisted in localStorage: `meridian.notes.v1`, `meridian.views.v1`, `meridian.layout.v1`. Everything else resets on reload.

## Screenshots

Captured from the final `index.html` (escaping patch and relabelling applied) at 1440 × 900. Everything shown is simulated.

| | |
| --- | --- |
| ![Universal search across object types](docs/search.png) | ![Monitoring rules and alert inbox](docs/rules.png) |
| Universal search | Monitoring rules and alerts |
| ![Timeline in replay mode](docs/timeline.png) | ![Region comparison](docs/region.png) |
| Timeline replay | Region comparison |

![Globe with a selected area and its connections](docs/globe.png)

Observation cards and scores visible in the interface are illustrative display values and are labelled "Simulated" on screen. No model runs. Place names are real geography used as a backdrop; all activity shown at them is fictional.

## Running it

1. Clone this repository.
2. Open `index.html` in a current version of Chrome, Edge, Firefox or Safari.

No installation, build step or internet connection is required (fonts fall back to system fonts offline). A desktop window of 1,400 px or wider is recommended.

## How this version was produced

`index.html` is the original prototype with two scripted changes, both in `tools/`:

1. `apply_input_escaping.py` — escapes user-entered text (see `SECURITY.md`).
2. `apply_relabel.py` — text and colour changes only, so the interface states that it is a simulation: a plain "Experimental Simulation · All data synthetic" banner, "Simulated" labels on headline figures and observation cards, the model table renamed "Illustrative Model Concepts — No Models Executed" with invented model names removed, and a fuller footer disclaimer.

## Testing

See `TESTING.md` for the checks run on this version and their results.

## Known limitations

- All data is synthetic; nothing reflects the real world.
- No AI, machine-learning or computer-vision model is used. Detection boxes are drawn from the simulation's own objects, and all confidence and precision figures are illustrative.
- Replay is partial: alerts, accident stages, the collection queue and mission status do not rewind.
- Rules, alerts, missions and logged cases are not saved between sessions.
- User-entered text is escaped at the point of entry and when reloaded from browser storage (see `SECURITY.md`). Code from the first half of the file that does not take typed input was reviewed but not rewritten.
- The layout is not responsive and overlaps below roughly 1,000 px.
- Single file, single scope, no modules, tests or type checking; several core functions are wrapped repeatedly by later code.
- Tables are rebuilt on timers and proximity checks compare all pairs, so it would not scale to large data.
- Not tested across browsers; accessibility has not been audited.

## My contribution and the role of AI

This project was built with AI coding assistants. I defined what to build, directed the iterations, tested the result as a user and decided what stayed. The assistants wrote most of the code. The status table and limitations in this README come from a full audit of the source that I worked through afterwards.

No real-world tracking, surveillance, targeting or AI inference is implemented anywhere in this project.

## Lessons learned

_Edit these so they are in your own words._

- Computing state from time, instead of updating it step by step, made replay almost free — and made interaction between objects impossible. Early structural choices decide what is easy later.
- Giving every object the same small interface (title, position, related objects) did more for the product than any single screen.
- A convincing interface is not evidence of a working system. Separating "functional", "simulated" and "visual only" was the most useful exercise of the project.
- Adding features in layers kept things working but made the code hard to change.

## Future opportunities

- Move to a Git repository and split the file into modules with tests for the projection, interpolation, rule matching and footprint functions.
- Put the data generators behind an interface and trial one open, non-sensitive public dataset (for example earthquake or satellite-orbit data).
- Make replay complete by storing events against simulation time.
- Replace text-built HTML with DOM-based rendering so escaping is not needed at all.

## Disclaimer

Meridian Orbital is a personal learning project. It is not affiliated with, endorsed by or connected to any company, government or product. It must not be used for real-world monitoring, surveillance or targeting.
