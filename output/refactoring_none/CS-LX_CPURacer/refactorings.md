# Refactoring of the architectural smells of CS-LX/CPURacer

I added one class, `CPURacer.Overlay.OverlayPresenter`. It owns both overlay surfaces (`OverlayWindow` for Child mode and `NativeExternalOverlay` for External mode) and sends each presentation call to the surface of the active follow mode. Before, `App` held both windows and repeated every overlay operation twice, picking the window with `_followMode == TrackFollowMode.External` (taken from `TrackNativeApi.cs` in the Taskmgr component). It did this inside the same methods that drive `RaceSim` and `TaskmgrWatcher`. The Child capture loop, the capture status and failure counters, and the error handling for the External frame tick moved into the presenter as well. Now `App` uses one Overlay class and no longer handles window choice or capture state. The build succeeds and every test that passed before still passes. I can't run Designite here, so whether both smells are fully gone is not confirmed: `App` still calls the presenter, `RaceSim` and `TaskmgrWatcher` in several of the same methods, because it wires them together. No new component and no new dependency edge between components was added.

## 1. Scattered Functionality in CPURacer.App (CPURacer.App): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: CPURacer.Game' CPURacer.Overlay

**Refactorings:** Extract Class; Move Method; Consolidate Duplicate Logic

- Created `CPURacer.Overlay.OverlayPresenter` (in src/CPURacer.Overlay/OverlayPresenter.cs). It owns `OverlayWindow` and `NativeExternalOverlay` and passes on their `HeightFieldUpdated` events as one event.
- Moved the per-mode car-pose code out of `App.OnRaceHostTick`, `App.UpdateIdleBanners`, `App.ToggleRace` and `App.StopTracking` into `OverlayPresenter.SetCarPose`, `ShowRacingCar` and `ClearCarPoses`.
- Replaced the five copies of the per-mode `CurrentHeightField` lookup (in `UpdateIdleBanners`, `ToggleRace`, `TryHotkeyStartRace`, `StartRaceCore`, `RestartRace`) with `OverlayPresenter.CurrentHeightField`.
- Moved the code that set both surfaces (`ShowDebugChrome`, `ShowFitPolyline`, `CenterPrompt`, `PlayerBanner`) and the External-only `RenderNow` into the presenter.
- Moved the manual-overlay toggle and the shutdown code (unsubscribe, `Close`, `Dispose`) into `OverlayPresenter.ToggleManualOverlay` and `Dispose`.
- `App` now has one field `_overlays` of type `OverlayPresenter` in place of `_overlay` and `_nativeOverlay`.

**Rationale:** Designite flagged that `RaceSim` and both overlay classes are handled together in `App`. The cause was that `App` drove the race and also managed two overlay windows itself, choosing between them in every method that showed race state. That choice now lives in `OverlayPresenter`, inside the Overlay component, so `App` only hands over race state (`CarState`, prompts) through one Overlay class. Component dependencies are unchanged: App -> Overlay, App -> Game and Overlay -> Game (`CarState`) were all there before, and no new edge or cycle was added. Behaviour is kept: the presenter makes the same calls on the same surfaces in the same order and keeps the same null checks. Its mode is updated in `SetFollowMode`, so it always matches `App._followMode`. Not confirmed: `App` still has to read `RaceSim` and push the result to the presenter in some methods (the frame loop, start/restart). Designite may still count these as shared use if its threshold is low.

## 2. Scattered Functionality in CPURacer.App (CPURacer.App): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: CPURacer.Taskmgr' CPURacer.Overlay

**Refactorings:** Extract Class; Move Method; Consolidate Duplicate Logic

- Moved the per-mode ROI code out of `App.OnRoiChanged` and `App.StartTracking` into `OverlayPresenter.ApplyRoi`.
- Moved the hand-over between surfaces on a follow-mode change out of `App.SetFollowMode` into `OverlayPresenter.SwitchMode(externalMode, handOver, roi)`. `App` passes only the mode as a bool, so the Overlay component does not need `TrackFollowMode`.
- Moved the Child capture loop out of `App.CaptureTickChild` into `OverlayPresenter.TickChildCapture`. Its fields `_captureFailStreak` and `_capStatus` became `ChildCaptureStatus` plus a private counter.
- Moved the error handling around the External frame tick out of `App.TickExternalFrameSafe` (field `_externalFrameFailStreak`) into `OverlayPresenter.TickExternalFrame`.
- Added `ResetCaptureStatus` and `ClearSurfaces`, used by `App.StartTracking` and `App.StopTracking`.
- Moved the status queries into the presenter: `IsCaptureFailing` (the `cap=fail` / `cap=ext-fail` prefix test), `IsShowing(roi)` and `DiagnosticStatus`. `UpdateIdleBanners` and `UpdateTrayTip` use them.

**Rationale:** Designite flagged that `TaskmgrWatcher`, `TrackFollowMode` (declared in `TrackNativeApi.cs`) and both overlay windows are handled together in `App`. The cause was that `App` used the Taskmgr follow mode to pick an overlay window by hand in every ROI, capture and status method, and kept the capture state of the overlay pipeline itself. That routing and the capture state now belong to `OverlayPresenter`. `App` only tells it the mode once and gives it the watcher's ROI. The presenter takes the mode as a bool and keeps using `ChartRoi` as before, so the Overlay component gets no new dependency on Taskmgr, and the dependency graph is unchanged. Behaviour is kept: the capture code, status strings, failure thresholds and logging were moved without change, and the switch between surfaces runs only while tracking, as before. Not confirmed: `App` still connects the watcher to the presenter (the `RoiChanged` handler, start/stop tracking, tray status), so Designite may still count some shared use.

## New smells

