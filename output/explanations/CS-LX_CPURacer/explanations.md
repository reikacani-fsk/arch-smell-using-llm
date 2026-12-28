# How the architectural smells of CS-LX/CPURacer emerged

## 1. Scattered Functionality in CPURacer.App (CPURacer.App)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: CPURacer.Game' CPURacer.Overlay

**Classes:** CPURacer.Game.RaceSim; CPURacer.Overlay.NativeExternalOverlay; CPURacer.Overlay.OverlayWindow

**Emerged in:** 4332fa7f66

**How:** In 4332fa7f66 the Figgle game-over prompt was moved out of OnRaceHostTick into the new string method FormatGameOverPrompt. After that, OnRaceHostTick calls only RaceSim methods (Game) and SetCarPose (Overlay), the same exact set as ToggleRace (_race.Stop plus SetCarPose on both overlays). So there were two methods with the set {Game, Overlay} again.

**Timeline:**

- `b52e269772`: Added NativeExternalOverlay to the Overlay component next to OverlayWindow, so App now drives two overlay classes.
- `b91d559a6f`: First appearance. The M3 racer added OnRaceHostTick (RaceSim SetInput/Step/GetCarState plus SetCarPose on the overlays) and ToggleRace (_race.Stop/SetTerrain/Start plus SetCarPose). Both call exactly {Game, Overlay}.
- `23047d2a43`: Expanded OnRaceHostTick (idle path, banners) and ToggleRace (start logic moved to StartRaceCore). Both still call only Game and Overlay methods.
- `48e40ad67f`: Smell removed. Localization made OnRaceHostTick call FigglePrompt.FormatExpand (Localization) directly, so only ToggleRace was left with exactly {Game, Overlay}.
- `4332fa7f66`: Smell returned. The coin-mode toggle extracted FormatGameOverPrompt(), which removed the direct FigglePrompt call from OnRaceHostTick. That method again calls exactly {Game, Overlay}, like ToggleRace.

## 2. Scattered Functionality in CPURacer.App (CPURacer.App)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: CPURacer.Taskmgr' CPURacer.Overlay

**Classes:** CPURacer.Taskmgr.TaskmgrWatcher; CPURacer.Overlay.OverlayWindow; CPURacer.Overlay.NativeExternalOverlay; CPURacer.Taskmgr.TrackNativeApi

**Emerged in:** 23047d2a43

**How:** 23047d2a43 split ToggleTracking into StartTracking and StopTracking. StartTracking calls TrackNativeApi.IsAvailable, _watcher.SetFollowMode/Start (Taskmgr) and ApplyRoi (Overlay) but no RaceSim method, so it calls exactly {Taskmgr, Overlay}, the same set as SetFollowMode. The smell had been absent in the parent because ToggleTracking also called _race.Stop (Game).

**Timeline:**

- `0bd31c2eab`: Added App.ToggleTracking, which calls TaskmgrWatcher methods (Start/Stop/FindLargestChartRoi) and OverlayWindow.ApplyRoi. At this point it was the only method calling both components.
- `7f22584dd0`: ToggleTracking also calls TrackNativeApi.IsAvailable() (Taskmgr).
- `e3b4c54954`: First appearance. Dual follow modes added SetFollowMode, which calls _watcher.SetFollowMode (Taskmgr) and _overlay.ApplyRoi (Overlay). Together with ToggleTracking, two methods now call exactly {Taskmgr, Overlay}.
- `b52e269772`: Added NativeExternalOverlay. SetFollowMode and ToggleTracking now also call ApplyRoi/ClearRoi on it.
- `b91d559a6f`: Smell removed. The M3 racer added _race.Stop() (Game) to ToggleTracking, so only SetFollowMode was left with exactly {Taskmgr, Overlay}.
- `23047d2a43`: Smell returned. ToggleTracking was split into StartTracking and StopTracking. StartTracking (TrackNativeApi.IsAvailable, _watcher.SetFollowMode/Start, ApplyRoi) has no Game calls, so it and SetFollowMode both call exactly {Taskmgr, Overlay}.
