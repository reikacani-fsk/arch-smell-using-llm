# How the architectural smells of CS-LX/CPURacer emerged

## 1. Scattered Functionality in CPURacer.App (CPURacer.App)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: CPURacer.Game' CPURacer.Overlay

**Classes:** CPURacer.Game.RaceSim; CPURacer.Overlay.NativeExternalOverlay; CPURacer.Overlay.OverlayWindow

**Emerged in:** 4332fa7f66

**How:** In 4332fa7f66 ("add coin mode toggle"), the FigglePrompt.FormatExpand call in OnRaceHostTick moved into the new helper FormatGameOverPrompt. After that, OnRaceHostTick calls only RaceSim (Game) and OverlayWindow/NativeExternalOverlay (Overlay) methods. ToggleRace already called exactly that set, so two App methods again share the same {Game, Overlay} set. The smell first appeared in b91d559a6f. It went away in 48e40ad67f, when OnRaceHostTick also started calling Localization, and came back in 4332fa7f66.

**Timeline:**

- `b52e269772`: Adds NativeExternalOverlay next to OverlayWindow, and App now drives both overlay classes.
- `b91d559a6f`: First emergence. App gets a RaceSim plus the new methods ToggleRace (_race.Stop/SetTerrain/Start and SetCarPose on both overlays) and OnRaceHostTick (RaceSim stepping and SetCarPose). GameInput is only read through properties, so both methods call exactly {Game, Overlay}.
- `23047d2a43`: Player-first shell. OnRaceHostTick gains idle handling and PlayerBanner updates, and ToggleRace hands off to StartRaceCore. Both methods still call exactly {Game, Overlay}.
- `48e40ad67f`: Smell removed. OnRaceHostTick now calls FigglePrompt.FormatExpand (Localization) for the game-over prompt, so its set becomes {Game, Overlay, Localization} and only ToggleRace is left with {Game, Overlay}.
- `4332fa7f66`: Smell comes back. The game-over prompt formatting moves into FormatGameOverPrompt, so OnRaceHostTick again calls only Game and Overlay methods (RaceSim.SetPredictedUpdate/ClearPrediction/TryFlipRecover/Step/GetCarState and SetCarPose/RenderNow), matching ToggleRace.

## 2. Scattered Functionality in CPURacer.App (CPURacer.App)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: CPURacer.Taskmgr' CPURacer.Overlay

**Classes:** CPURacer.Taskmgr.TaskmgrWatcher; CPURacer.Overlay.OverlayWindow; CPURacer.Overlay.NativeExternalOverlay; CPURacer.Taskmgr.TrackNativeApi

**Emerged in:** 23047d2a43

**How:** In 23047d2a43, ToggleTracking was split into StartTracking and StopTracking. StartTracking calls only TrackNativeApi.IsAvailable and TaskmgrWatcher.SetFollowMode/Start (Taskmgr) plus ApplyRoi on the overlays (Overlay), which is the same set SetFollowMode already called. The smell had existed before (e3b4c54954 to ed6c98d221) and was removed in b91d559a6f, so 23047d2a43 is where it came back.

**Timeline:**

- `0bd31c2eab`: Adds TaskmgrWatcher and OverlayWindow to App. Only ToggleTracking calls both Taskmgr and Overlay (watcher Start/Stop, overlay ApplyRoi).
- `7f22584dd0`: ToggleTracking also calls TrackNativeApi.IsAvailable. Still only one method with this set.
- `e3b4c54954`: First emergence. The new SetFollowMode calls _watcher.SetFollowMode and _overlay.ApplyRoi, the same {Taskmgr, Overlay} set as ToggleTracking.
- `b52e269772`: Adds NativeExternalOverlay. SetFollowMode, ToggleTracking and OnExit (watcher and native overlay Dispose) now call ApplyRoi/ClearRoi/Dispose on both overlay classes as well as Taskmgr.
- `b91d559a6f`: Smell removed. ToggleTracking and OnExit now also call RaceSim.Stop (Game), so SetFollowMode is the only method left with exactly {Taskmgr, Overlay}.
- `23047d2a43`: Smell comes back. ToggleTracking is split, and the new StartTracking calls only TrackNativeApi/TaskmgrWatcher and overlay ApplyRoi, the same set as SetFollowMode. The race-related calls went to StopTracking.
