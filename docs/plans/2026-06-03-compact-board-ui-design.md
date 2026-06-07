# Compact Board UI Design

## Problem

The ELF 2 board reports an `800x800` Qt screen. The current app starts at `1280x720` and locks the minimum size to `1120x680`, so the window is clipped on the board display.

## Design

- Detect the primary screen size at startup.
- Use the existing desktop layout on large screens.
- On screens narrower than `1000px`, enable compact mode:
  - remove the desktop minimum width;
  - start maximized/full-board sized;
  - reduce sidebar and titlebar dimensions;
  - render the realtime metric cards as `2x2`;
  - stack the realtime right-side cards under the main wave/runtime area;
  - use compact grids on history/device pages;
  - wrap pages in scroll areas as a safety net for `800x800`.

## Revision: Board Realtime Page

The board demo should prioritize the realtime monitoring page. For compact mode:

- Keep the left navigation at desktop width so it stays legible.
- Use a clinical-monitor layout instead of the desktop dashboard.
- Show three top metrics: heart rate, breath rate, and bed/sleep state.
- Give the dual waveform panel the main vertical space.
- Replace separate alarm/advice/link side cards with one bottom status bar:
  - alarm state;
  - motion/link summary;
  - frame, parse error, and CRC counters.
- Do not add scroll behavior for this preview iteration.

## Revision: History and Device Pages

The remaining board pages should follow the same monitor-style composition.

History compact page:

- Top row: average heart rate, average breath rate, bed time, abnormal events.
- Middle left: 7-day heart/breath trend.
- Middle right: sleep timeline and motion fluctuation.
- Bottom status bar: total events, breath anomaly, motion anomaly, data validity.
- Remove the extra lower metric cards and long advice block.

Device compact page:

- Top row: radar link, serial status, parser status, API service.
- Middle left: grouped serial field overview. Groups are human, vital signs, sleep, and system.
- Middle right: last frame HEX, runtime status, and board parameters using `/dev/ttyS9`, `115200`, and API port `8000`.
- Bottom status bar: frame rate, CRC errors, parse errors, serial, and API.
- Remove unrelated video/RTSP/MQTT emphasis from the compact board page.

## Revision: Fixed Screen Discipline

For the 1024x600 board screen, compact pages use one consistent frame:

- left navigation: 142px, unchanged;
- titlebar: 54px;
- page margin: 12px;
- section gap: 12px;
- top summary/status row: 104px;
- bottom status bar: 78px;
- middle content consumes remaining height;
- no scroll areas in compact mode;
- serial fields are grouped and capped to avoid dense three-column tables;
- HEX is shown separately and limited to a short visual block.

## Validation

- `python -m py_compile main.py`
- Remote board import check for `HealthMonitorWindow`
- Manual run on board with `./run_board.sh`
