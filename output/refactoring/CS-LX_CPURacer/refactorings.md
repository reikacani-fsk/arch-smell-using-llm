# Refactoring of the architectural smells of CS-LX/CPURacer

The App class managed two overlay surfaces itself: the WPF child `OverlayWindow` and `NativeExternalOverlay`. In many methods it picked one of them by follow mode, with the same `_followMode == External ? native : window` logic repeated each time. As a result, App methods that drive the race (Game) or the Taskmgr watcher also called overlay methods directly, and pairs of methods called exactly {Game, Overlay} or {Taskmgr, Overlay}. I moved this routing into a new class, `CPURacer.App.OverlayHost`, which owns both surfaces and has one method per overlay operation. App now calls these methods instead of the overlays. No component dependency was added or removed (App still uses Overlay, Game, Capture and Taskmgr). The build succeeds and all tests pass.

## 1. Scattered Functionality in CPURacer.App (CPURacer.App): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: CPURacer.Game' CPURacer.Overlay

**Refactorings:** Extract Class; Consolidate Duplicate Logic

- Created `CPURacer.App.OverlayHost` (internal, IDisposable). It creates and owns `OverlayWindow` and `NativeExternalOverlay`, holds the follow `Mode` and forwards both `HeightFieldUpdated` events through a single event of its own.
- Moved the repeated by-mode overlay routing from `App` into `OverlayHost` methods: `SetCarPose`, `ShowRunningCar`, `ClearCarPoses`, `CurrentHeightField`, `SetCenterPrompt`, `ClearPlayerBanners`, `RenderNow`, `ShowDebugChrome`/`ShowFitPolyline` (each sets both surfaces).
- Replaced the fields `App._overlay` and `App._nativeOverlay` with `App._overlays` (an `OverlayHost`). `OnRaceHostTick`, `ToggleRace`, `UpdateIdleBanners`, `StartRaceCore`, `RestartRace`, `TryHotkeyStartRace`, `SetDebugChrome` and `RenderExternalNow` now call `OverlayHost` instead of the Overlay types.
- Moved the disposal of both overlays (unsubscribe, `Close`, `Dispose`) from `App.OnExit` to `OverlayHost.Dispose`. Removed `using CPURacer.Overlay` from App.xaml.cs.

**Rationale:** The cause was that App's race-control methods (`OnRaceHostTick`, `ToggleRace`) called RaceSim (Game) and also called overlay methods directly. The overlay part was the same choose-by-mode logic, copied in every method. That logic now lives once in `OverlayHost`, and each of its methods calls only Overlay. `OnRaceHostTick` and `ToggleRace` now call only Game (plus their own component), so no two App methods call the set {Game, Overlay} any more. I re-checked every App method: the remaining call sets with two or more components are {Game, Taskmgr} (StopTracking), {Localization, Game, Taskmgr} (OnStartup) and {Game, Capture, Taskmgr} (OnExit), and each occurs only once. No component dependency changed: App still depends on Overlay, now only through `OverlayHost`. The App component has 2 types, which is far below the God Component, Feature Concentration and Ambiguous Interface thresholds. Behaviour is kept: every `OverlayHost` method does the same operations in the same order on the surface that App used to pick by `_followMode`. `OverlayHost.Mode` is kept equal to `_followMode`: App passes it to the constructor and sets it again in `SetFollowMode`.

## 2. Scattered Functionality in CPURacer.App (CPURacer.App): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: CPURacer.Taskmgr' CPURacer.Overlay

**Refactorings:** Extract Class; Consolidate Duplicate Logic

- Added `OverlayHost.ApplyRoi` (applies the ROI to the overlay of the current mode) and `OverlayHost.SwitchToActive` (clears car pose and ROI on the inactive overlay, then applies the ROI to the active one).
- `App.SetFollowMode` now sets `_overlays.Mode` and calls `_overlays.SwitchToActive(_watcher.CurrentRoi)` instead of calling the Overlay types directly.
- `App.StartTracking` and `App.OnRoiChanged` call `_overlays.ApplyRoi`. `App.StopTracking` calls `_overlays.ClearCarPoses()` and `_overlays.ResetChart()`, which does SetHeightField(null) and ClearRoi on both surfaces.
- Child-mode capture (`CaptureTickChild`) and the External frame feed (`TickExternalFrameSafe`) use `OverlayHost.SetChildHeightField`, `SetChildCaptureStatus` and `TickExternalFrame`. The manual placeholder (`ToggleOverlayManual`, tray text) uses `ManualPlaceholderVisible`, `ShowPlaceholder` and `HidePlaceholder`. The tray status uses `ExternalVisible` and `ExternalDiagnosticStatus`.

**Rationale:** `SetFollowMode` and `StartTracking` each called the TaskmgrWatcher/TrackNativeApi (Taskmgr) and also both overlay types directly, to apply or clear the chart ROI by follow mode. That overlay part is now done once in `OverlayHost`, so these two methods call only Taskmgr (plus their own component), and the set {Taskmgr, Overlay} is no longer called by any App method. `OverlayHost`'s methods call only Overlay, a single component, so they cannot form a scattered set. No new combination appears twice: StopTracking is the only {Game, Taskmgr} method, because OnExit also calls Capture and OnStartup also calls Localization. Component dependencies are unchanged (still 16 edges, average degree 3.20), and no cycle or unstable dependency was added. Behaviour is kept: ROI application, switching follow mode and resetting on stop do the same calls in the same order, and the null guards in App now check `_overlays` instead of the two overlay fields.

## New smells

