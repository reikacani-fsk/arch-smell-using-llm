# Refactoring of the architectural smells of CS-LX/CPURacer

Both Scattered Functionality smells came from the 1100-line `App` class. It drove `RaceSim`, `TaskmgrWatcher` and two overlay windows by hand in the same methods, and picked the window by follow mode in every call. I made two changes:
1. `CPURacer.Overlay.OverlayPresenter` now owns the chart tracker (`TaskmgrWatcher`) and both drawing surfaces. It handles ROI forwarding, follow-mode switching, start/stop tracking, the Child capture loop and the capture status, and routes each call to the active surface.
2. A new internal class, `CPURacer.App.RaceSession`, owns `RaceSim` and the race lifecycle: the "race wanted" flag, terrain rules, frame clock, edge-detected race keys and the game-over prompt.

`App` now only wires the presenter and the session to the tray menu and timers. No method in the App component uses Game or Taskmgr classes together with Overlay classes, apart from the global keyboard-hook `GameInput.Install/Uninstall` calls in `OnStartup`/`OnExit`. The build succeeds and all tests that passed before still pass. Designite has not checked this version yet. Expected component-level effects: one new visible dependency, Overlay -> Taskmgr (`TaskmgrWatcher`, `TrackFollowMode`); it was already in the code through `ChartRoi` and the project reference. It points from the less stable Overlay (I≈0.8) to the more stable Taskmgr (I≈0.33) and creates no cycle. I expect no new smells.

## 1. Scattered Functionality in CPURacer.App (CPURacer.App): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: CPURacer.Game' CPURacer.Overlay

**Refactorings:** Extract Class; Move Method; Consolidate Duplicate Logic

- Created `CPURacer.App.RaceSession` (src/CPURacer.App/RaceSession.cs). It owns the `RaceSim` instance and the race state that was in `App`: `_raceWanted` (now `IsWanted`), `_lastRaceTime`, `_spaceWasDown` and `_rollWasDown`.
- Moved `App.FormatGameOverPrompt` to `RaceSession.FormatGameOverPrompt`.
- Moved the terrain rules of `App.OnHeightFieldUpdated`, `StartRaceCore` and `RestartRace` to `RaceSession.AcceptTerrain`, `Start(HeightField?)` and `Restart(HeightField?)`.
- Moved the frame clock, the Space/R edge detection and the throttle/brake physics step out of `App.OnRaceHostTick` into `RaceSession.NextFrameDelta`, `PollRestartPressed`, `PollFlipRecover` and `Step`. The prediction feed moved to `RaceSession.SetPredictedUpdate(TimeSpan?)`.
- Replaced the repeated state checks in `App` with `RaceSession.IsActive`, `IsIdle`, `IsGameOver` and `StateLabel` (e.g. `_raceWanted || _race.IsRunning` and the dead/race/wait/idle label).
- Created `CPURacer.Overlay.OverlayPresenter`. It owns `OverlayWindow` and `NativeExternalOverlay` and routes car pose, prompts, banners, terrain lookup, debug/fit flags, rendering and the manual overlay to the active surface. This replaced the duplicated per-mode `if/else` blocks and the five copies of the per-mode `CurrentHeightField` lookup in `App`.
- Removed the copy of the race-item text in `App.ApplyTrayStrings`: `SyncRaceMenu` already sets it. Extracted `App.SetFitPolyline` (to match `SetDebugChrome`) and `App.SyncOverlayMenu`, which `ApplyTrayStrings` and `ToggleOverlayManual` now share.

**Rationale:** Designite flagged that `RaceSim` and the overlay classes realize one concern inside `App`. The reason was that `App` mixed race state with the drawing of each window in the same methods. The race lifecycle is now in `RaceSession`, which is in the App component and uses only Game, plus `HeightField` from Capture and the static string helpers from Localization. The drawing is behind `OverlayPresenter`. `App` passes values between them (`_session.Start(_overlays?.CurrentHeightField)`, `_overlays?.ShowRacingCar(_session.GetCarState())`), so no App-component method uses Game classes and Overlay classes together any more. The only exception is the global `GameInput.Install/Uninstall` calls in `OnStartup`/`OnExit`. Component dependencies are unchanged: App -> Game, App -> Overlay and Overlay -> Game existed before. Behaviour is kept. The moved code runs in the same order with the same conditions: dt is computed before the restart check, the flip check runs before `wasRunning` is read, and the restart guard is unchanged. The Space edge state is updated before the action, which is equivalent because the start/restart actions never read that state.

## 2. Scattered Functionality in CPURacer.App (CPURacer.App): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: CPURacer.Taskmgr' CPURacer.Overlay

**Refactorings:** Move Class; Move Method; Extract Class; Consolidate Duplicate Logic

- Moved ownership of `TaskmgrWatcher` from `App` into `OverlayPresenter`, which creates and disposes it. Added `IsTracking`, `UsingNativeTracker`, `CurrentRoi`, `FollowMode` and a `RoiChanged` event. The handler moves to the UI thread, applies the ROI to the active surface and then raises `RoiChanged`; this replaces the `RoiChanged` lambda and `OnRoiChanged` in `App`.
- Moved the tracking start/stop sequences out of `App.StartTracking` and `App.StopTracking` into `OverlayPresenter.StartTracking` and `StopTracking`: set follow mode, start/stop the watcher, reset the capture status, apply or clear the ROI, clear car poses and terrain.
- Moved the follow-mode hand-over between surfaces out of `App.SetFollowMode` into `OverlayPresenter.SetFollowMode(TrackFollowMode)`.
- Moved the Child capture loop out of `App.CaptureTickChild` into `OverlayPresenter.TickChildCapture`, and the External tick error handling into `OverlayPresenter.TickExternalFrame`. The fields `_captureFailStreak`, `_externalFrameFailStreak` and `_capStatus` became presenter state, exposed through `ChildCaptureStatus`, `IsCaptureFailing` and `DiagnosticStatus`.
- Extracted the `TrackNativeApi.IsAvailable()` warning from `App.StartTracking` into `App.WarnIfTrackNativeMissing`. `App` now subscribes `UpdateTrayTip` to `OverlayPresenter.RoiChanged` and no longer has a `TaskmgrWatcher` field.

**Rationale:** Designite flagged that `TaskmgrWatcher` / `TrackNativeApi` and the overlay windows realize one concern inside `App`. The reason was that `App` itself connected the chart tracker to the overlay surfaces: it forwarded ROIs, started and stopped tracking, switched the follow mode and ran the capture pipeline. Following the Taskmgr chart and drawing on it is one responsibility, and it now lives in `OverlayPresenter`. `App` uses Taskmgr only through the `TrackFollowMode` enum for its menu and the separate `WarnIfTrackNativeMissing` helper, so no App method uses Taskmgr classes together with Overlay classes. Dependency change: Overlay -> Taskmgr (`TaskmgrWatcher`, `TrackFollowMode`) becomes visible. It was already in the code through `ChartRoi` and the project reference. It points from the unstable Overlay (I≈0.8) to the stable Taskmgr (I≈0.33) and adds no cycle, because Taskmgr depends only on Native. Inside the presenter, the watcher code and the capture code are in different methods. Behaviour is kept: the same thread hand-off (through the overlay window's dispatcher, which is the app dispatcher), the same order of ROI application before the tray-tip update, and the same tracker-first shutdown order in `Dispose`. A disposed guard keeps a late queued ROI from reaching closed surfaces, as the old null check did.

## New smells

