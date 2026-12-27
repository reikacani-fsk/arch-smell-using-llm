# Refactoring of the architectural smells of CS-LX/CPURacer

Both smells came from one cause. `App` in the CPURacer.App component repeated the logic that picks the overlay for the current follow mode (`OverlayWindow` or `NativeExternalOverlay`) and sends it the car pose or chart ROI. That logic sat inside methods that also drive the race (`RaceSim`) or the watcher (`TaskmgrWatcher`/`TrackNativeApi`). I consolidated it into four private `App` methods that only talk to the overlays: `SetActiveCarPose`, `ClearCarPoses`, `ApplyRoiToActiveOverlay` and `SwitchActiveOverlay`. The race and watcher methods now call those methods, so the overlay concern lives in one place. No component, type or dependency between components was added or removed. The build succeeds and all tests pass.

## 1. Scattered Functionality in CPURacer.App (CPURacer.App): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: CPURacer.Game' CPURacer.Overlay

**Refactorings:** Consolidate Duplicate Logic; Extract Class

- Added the private method `App.SetActiveCarPose(CarState?, bool clearPlayerBanner = false)`. It sends the pose to the native overlay in External mode and to the WPF overlay in Child mode, and can clear the player banner first.
- Added the private method `App.ClearCarPoses()`, which sets the car pose of both overlays to null.
- In `App.OnRaceHostTick`, replaced the two copies of the follow-mode branch (dead car, and running car with banner reset) with calls to `SetActiveCarPose`.
- In `App.ToggleRace` and `App.StopTracking`, replaced the two `SetCarPose(null)` calls with `ClearCarPoses()`.
- In `App.UpdateIdleBanners`, replaced its follow-mode branch with `SetActiveCarPose(null)`.

**Rationale:** Before, `OnRaceHostTick` and `ToggleRace` each called methods of both CPURacer.Game (`RaceSim`) and CPURacer.Overlay (the two overlays), so 'pick the active overlay and set the pose' was mixed into the race logic. Now that logic is in its own methods, which call only CPURacer.Overlay. `OnRaceHostTick` and `ToggleRace` call only CPURacer.Game (calls to their own component do not count). No method in CPURacer.App now calls exactly {Game, Overlay}: `StopTracking` calls {Game, Taskmgr, Overlay} and `OnExit` calls {Game, Capture, Taskmgr, Overlay}, and each of those sets has only one method. No dependency between components changed: App already used `CarState` from Game and the overlays. Behaviour is the same: the moved code is identical and runs in the same order under the same follow-mode conditions.

## 2. Scattered Functionality in CPURacer.App (CPURacer.App): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: CPURacer.Taskmgr' CPURacer.Overlay

**Refactorings:** Consolidate Duplicate Logic; Extract Class

- Added the private method `App.ApplyRoiToActiveOverlay(ChartRoi?)`, which sends the ROI to the overlay of the current follow mode.
- Added the private method `App.SwitchActiveOverlay(ChartRoi?)`. It clears the pose and ROI of the overlay that is no longer active and applies the ROI to the active one.
- In `App.StartTracking` and `App.OnRoiChanged`, replaced the follow-mode branches with `ApplyRoiToActiveOverlay`.
- In `App.SetFollowMode`, replaced the overlay hand-over branch with `SwitchActiveOverlay(_watcher.CurrentRoi)`.

**Rationale:** Before, `StartTracking` and `SetFollowMode` each called methods of both CPURacer.Taskmgr (`TrackNativeApi.IsAvailable`, `TaskmgrWatcher.SetFollowMode/Start`) and CPURacer.Overlay (`ApplyRoi`/`ClearRoi`/`SetCarPose`), so the routing of ROIs to the overlays was spread over the watcher methods. The routing now lives in methods that call only CPURacer.Overlay, and `StartTracking`/`SetFollowMode` call only CPURacer.Taskmgr. No method in CPURacer.App now calls exactly {Taskmgr, Overlay}. No dependency between components changed. Behaviour is the same: `SetFollowMode` sets `_followMode` before the hand-over, so `SwitchActiveOverlay` takes the same branch as the old check on `mode`. In `StartTracking` both overlays are already checked for null, so the null-conditional calls behave like the old direct calls.

## New smells

