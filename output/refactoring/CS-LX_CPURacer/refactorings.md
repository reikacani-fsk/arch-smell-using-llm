# Refactoring of the architectural smells of CS-LX/CPURacer

The App class handled both overlays (OverlayWindow and NativeExternalOverlay) itself and chose one by follow mode in many places. So some of its methods called overlay methods alongside game (RaceSim) or Task Manager (TaskmgrWatcher/TrackNativeApi) methods. I extracted this overlay routing into a new class, CPURacer.App.OverlayRouter. It owns both overlays and does all routing by follow mode: car pose, ROI, prompts, debug/fit flags, the External frame step, rendering, child capture status, the manual placeholder and disposal. App now holds one OverlayRouter field and calls it in place of the overlays, and it no longer uses CPURacer.Overlay directly. No dependency between namespaces was added or removed, and build and tests pass.

## 1. Scattered Functionality in CPURacer.App (CPURacer.App): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: CPURacer.Game' CPURacer.Overlay

**Refactorings:** Extract Class

- Created internal class `CPURacer.App.OverlayRouter` (src/CPURacer.App/OverlayRouter.cs). It owns `OverlayWindow` and `NativeExternalOverlay`, forwards their `HeightFieldUpdated` events and routes updates by `TrackFollowMode`.
- Replaced the `_overlay`/`_nativeOverlay` fields of `App` with one `OverlayRouter? _overlays` field, created in `OnStartup` with the follow mode and the debug/fit flags.
- In `App.OnRaceHostTick`, replaced the per-mode `SetCarPose`/`PlayerBanner` branches with `_overlays.SetCarPose(deadCar)` and `_overlays.ShowRacingCar(car)`, and `RenderExternalNow` with `_overlays.RenderExternalNow()`.
- In `App.ToggleRace`, replaced the two `SetCarPose(null)` calls with `_overlays.ClearCarPoses()` and the per-mode height-field selection with `_overlays.CurrentHeightField`. Did the same in `TryHotkeyStartRace`, `StartRaceCore`, `RestartRace` and `UpdateIdleBanners`.
- Moved prompts/banners, debug chrome, fit polyline, child capture status and disposal into router methods. Removed `using CPURacer.Overlay` from App.xaml.cs.

**Rationale:** The smell came from App methods (`OnRaceHostTick`, `ToggleRace`) that each drove the race simulation (Game) and also routed car poses to one of two overlays (Overlay). The overlay-routing concern was spread over App methods that also do game work. Now it lives in one class, OverlayRouter, whose methods call only the Overlay component. Calls from App to the router stay inside the component and do not count, so `OnRaceHostTick` and `ToggleRace` now call only Game. No App method has the set {Game, Overlay} any more, and no other two methods share a set of two or more components (StopTracking {Game,Taskmgr}, OnStartup {Localization,Game,Taskmgr}, OnExit {Game,Capture,Taskmgr}). App already depended on Overlay, Game, Capture and Taskmgr, so no dependency between components was added or removed. Behaviour is kept: the router runs exactly the same overlay calls in the same order with the same mode checks.

## 2. Scattered Functionality in CPURacer.App (CPURacer.App): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: CPURacer.Taskmgr' CPURacer.Overlay

**Refactorings:** Extract Class

- Added `OverlayRouter.SwitchMode(mode, tracking, roi)`, which updates the router's mode and, while tracking, clears the inactive overlay (car pose and ROI) and applies the ROI to the active one. `App.SetFollowMode` now calls it in place of the inline per-mode branches.
- Added `OverlayRouter.ApplyRoi(roi)`, which routes by mode. `App.StartTracking` and `App.OnRoiChanged` use it in place of the `_nativeOverlay.ApplyRoi`/`_overlay.ApplyRoi` branches.
- `App.StopTracking` now uses `_overlays.ClearCarPoses()` and `_overlays.ResetTracking()` (child height field reset plus ClearRoi on both overlays). `UpdateTrayTip` uses the router's `ExternalVisible`/`ExternalDiagnosticStatus`. `ToggleOverlayManual` uses `ToggleManualOverlay`.

**Rationale:** `SetFollowMode` and `StartTracking` each called TaskmgrWatcher/TrackNativeApi (Taskmgr) and also routed ROI and car-pose calls to the overlays (Overlay). That spread the overlay-routing concern over the Taskmgr and Overlay components. That routing is now done by OverlayRouter in the App component, and its methods call only Overlay. So `SetFollowMode` and `StartTracking` call only Taskmgr, and no pair of App methods calls exactly {Taskmgr, Overlay}. The router reuses the dependencies App already had (Overlay, Game, Capture, Taskmgr; ChartRoi is a record and creates none), so no new dependency, cycle or density change appears. Behaviour is kept: same calls, same order, same follow-mode routing. The router's mode is set at creation and updated in SetFollowMode, together with App's `_followMode`.

## New smells

