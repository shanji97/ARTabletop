# ARPool / Harmonies architecture

## Scope

Harmonies is the active thesis direction. Formal approval of the revised topic requires supervisor and STUDIS evidence. The eight-ball training application and proposal are archived material for possible standalone work in a few years. Their code remains available as a reference and a source of reusable utilities for Harmonies.

Harmonies feasibility covers one personal board on an ordinary tabletop, base-game land biomes and opaque tokens. Measure registration, occupancy, visible top colour and stack height. Compare single-frame estimates with temporal reconstruction of layers, then add a minimal Quest overlay once physical capture and registration can be evaluated. Use a practical capture position. Expansions, scoring, card recognition, translucent tokens, a generic game framework and multiplayer require a separate scope decision.

## Data flow and ownership

The legacy PC/Python pipeline owns capture, detection, calibration and reconstructed physical state. Unity on Quest consumes that state for registration, overlays and logging.

| Stage | Existing pool implementation | Harmonies spike boundary |
| --- | --- | --- |
| Capture and detection | `CameraAnalysis/detection.py`, `object_detector.py` | Separate capture from per-frame observations. |
| Calibration and mapping | `environment_input.py`, `calibration.py`, `aruco.py`, `qr.py` | Map pixels to board-local cells and metric board coordinates before Unity-world registration. |
| State and transport | `formatters.py` serializes updates, `connection.py` sends them over TCP | Keep temporal state and transport separate. Start from local PC/Python state ownership and local USB/TCP or LAN. Evaluate Quest-native CV or a protocol change explicitly. |
| Receive and visualize | `UsbSocketReceiver.cs` receives updates. `TableFrameReprojectionUtility.cs` and `TableManualAligmentController.cs` are reuse candidates. | Quest aligns and renders overlays and can log interactions and registration. Keep pool snapshots and `TableService.cs` outside the Harmonies state model. |
| Evidence | `stats_logger.py` and experiment outputs | Keep simulator and physical results separate. Use TTS Lua state only for simulator setup and ground truth. |

- Record frames, transform direction, units, axis order, handedness and calibration ID across boundaries. Calibrate simulator units before physical conversion.
- Distinguish observed, temporally inferred, rule-constrained and unknown layers. Fully occluded colour has no direct observation in one RGB frame. Mark observations stale after tracking or transport loss.
- For new snapshots, document schema version, sequence, capture timestamp, board and calibration IDs, coordinate frame, cell state and evidence. Define handling of stale, malformed and reordered snapshots. Preserve existing sender/receiver compatibility.
- Compare methods on the same documented sequences and keep tuning and evaluation separate. Record source, frame or sequence IDs, camera and board configuration, ground-truth provenance, code revision and reproduction command. Report unknown rate with accuracy. Choose relevant metrics from occupancy, top colour, height, complete layers, occlusion recovery, latency and metric registration error.

## Repository paths

| Path | Purpose |
| --- | --- |
| `PoolSimulatorComponents/PTS_2/` | Unity project. Verify the editor in `ProjectSettings/ProjectVersion.txt` and dependencies in `Packages/manifest.json` and `Packages/packages-lock.json`. |
| `archive/eight-ball/` | Frozen legacy baseline, restoration check, dependency inventory and archived sender demo. Active mixed Python/Unity code is retained pending shared model review and Unity validation. |
| `PoolSimulatorComponents/CameraAnalysis/` | Pool CV, calibration, networking and logging. |
| `PoolSimulatorComponents/Configuration/` | Local device, network and environment configuration. Keep private values out of reports and patches. |
| `PoolSimulatorComponents/Scripts/` | Windows helpers, including `adb_usb_forward.bat`. |
| `experiments/harmonies-feasibility/` | Harmonies workspace with data, annotations and results. Check ignored media and select the Python 3.14 venv explicitly. |
| `PoolSimulatorComponents/experimental/Harmonies feasibilty/` | Second local experiment location. Search both before starting a new implementation. |
| `Dispozicija/vloga_za_prijavo_teme_mag_SLO_v2.tex` | Proposal source. Check draft scope and preserve the template. |
| `Thesis/thesis_template.tex` | Thesis source. Follow existing bibliography and FRI template conventions. |
| `.github/workflows/` | CI configuration. Verify actual remote runs before claiming CI passed or gates a merge. |

Consult `THESIS_PROJECT_HANDOFF_2026-11-14.md` or `Magistrska_Handoff_2026-11-14.md` for dated history and TTS setup when relevant. Distinguish user choices, reported results, mentor advice, formal approval, inspected code and reproduced results. Keep private correspondence and milestone dates out of standing instructions. Use primary literature for scientific claims and current official FRI sources for procedures.
