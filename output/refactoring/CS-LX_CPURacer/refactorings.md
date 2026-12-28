# Refactoring of the architectural smells of CS-LX/CPURacer

The App class decided in many places which overlay (WPF Child `OverlayWindow` or native `NativeExternalOverlay`) to drive for the current follow mode. As a result, its methods called the Overlay component alongside Game (e.g. OnRaceHostTick, ToggleRace) or alongside Taskmgr (e.g. SetFollowMode, StartTracking). I extracted that logic into a new class `OverlayRouter` in the same `CPURacer.App` component. It owns both overlays and routes every presentation request (car pose, prompts, banners, ROI, terrain, render, placeholder, disposal) to the overlay of the active mode. App now calls only the router, which is in its own component, so no App method calls Overlay together with Game or Taskmgr any more, and each router method calls only Overlay. No dependencies between components were added or removed. The build succeeds and all tests still pass.

## 1. Scattered Functionality in CPURacer.App (CPURacer.App): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: CPURacer.Game' CPURacer.Overlay

**Refactorings:** Extract Class; Consolidate Duplicate Logic

- Created `CPURacer.App.OverlayRouter` (src/CPURacer.App/OverlayRouter.cs). It owns `OverlayWindow` and `NativeExternalOverlay`, subscribes and unsubscribes the HeightFieldUpdated callback, and holds the follow mode in its `Mode` property.
- Moved the duplicated `if External ... native ... else ... child` routing out of App into router methods: SetActiveCarPose, ShowActiveCar, CurrentHeightField, RenderActiveNow, SetCenterPrompt, ClearPlayerBanners, ClearCarPoses.
- `App.OnRaceHostTick` now calls `_overlays.SetActiveCarPose`, `_overlays.ShowActiveCar` and `_overlays.RenderActiveNow` instead of OverlayWindow/NativeExternalOverlay methods.
- `App.ToggleRace` now calls `_overlays.ClearCarPoses()`, and its terrain lookup uses `_overlays.CurrentHeightField`.
- Replaced the `_overlay` and `_nativeOverlay` fields in App with one `OverlayRouter? _overlays` field and removed `using CPURacer.Overlay` from App.xaml.cs.

**Rationale:** The smell came from App methods (OnRaceHostTick, ToggleRace) that each called both RaceSim (Game) and the overlay classes (Overlay), because App itself chose which overlay to use. That choice now lives in OverlayRouter, inside the CPURacer.App component, so these App methods call only Game plus their own component (CPURacer.App), which does not count. Every OverlayRouter method calls only Overlay. No method of CPURacer.App calls exactly {Game, Overlay} any more. The component dependency App -> Overlay remains (now created only by OverlayRouter), and no new dependency or component was added, so instability, cycles and density are unchanged. Behaviour is kept: the router performs the same calls in the same order with the same mode-based selection, and App keeps the router's Mode in sync in SetFollowMode.

## 2. Scattered Functionality in CPURacer.App (CPURacer.App): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: CPURacer.Taskmgr' CPURacer.Overlay

**Refactorings:** Extract Class; Consolidate Duplicate Logic

- Added router methods ApplyActiveRoi, SwitchActiveOverlay (retires the inactive overlay and places the active one), ClearTracking, SetChildHeightField, SetChildCaptureStatus, TickExternalFrame, Show/HideChildPlaceholder and Dispose, which wrap the per-overlay calls.
- `App.SetFollowMode` now sets `_overlays.Mode` and calls `_overlays.SwitchActiveOverlay(_watcher.CurrentRoi)` instead of SetCarPose, ClearRoi and ApplyRoi on each overlay.
- `App.StartTracking` now calls `_overlays.ApplyActiveRoi(...)`, `App.StopTracking` calls `_overlays.ClearCarPoses()` and `_overlays.ClearTracking()`, `App.OnRoiChanged` calls `_overlays.ApplyActiveRoi(roi)`, and `App.OnExit` calls `_overlays.Dispose()`.

**Rationale:** The smell came from App methods (SetFollowMode, StartTracking) that each called TaskmgrWatcher/TrackNativeApi (Taskmgr) and the overlay classes (Overlay). Those overlay calls now go to OverlayRouter in the same component, so these methods call only Taskmgr among other components. StopTracking calls {Game, Taskmgr} and OnExit calls {Game, Capture, Taskmgr}; each of these sets is used by a single method only, so no scattered set remains. OverlayRouter methods call only Overlay. No component dependency changed (App already depended on Capture, Game, Overlay and Taskmgr), so no new cycle, unstable dependency or extra density appears. Behaviour, ordering and null-safety of the overlay calls are kept.

## New smells

