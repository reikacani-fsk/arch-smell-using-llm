# How the architectural smells of CS-LX/CPURacer emerged

## 1. Scattered Functionality in CPURacer.App (CPURacer.App)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: CPURacer.Game' CPURacer.Overlay

**Classes:** CPURacer.Game.RaceSim; CPURacer.Overlay.NativeExternalOverlay; CPURacer.Overlay.OverlayWindow

**Emerged in:** b91d559a6f

**How:** In the M3 commit, RaceSim went from an empty stub to the Box2D racer that reads HeightField and produces CarState. In the same commit App started to own a RaceSim (`_race`) and to drive it in the same methods that feed both overlays (OnHeightFieldUpdated, OnRaceHostTick, ToggleTracking, which pass the car pose and terrain to OverlayWindow and NativeExternalOverlay), so the racing/render concern is now split across CPURacer.Game and CPURacer.Overlay. In the parent, RaceSim was referenced nowhere and App did not use it.

**Timeline:**

- `265b14f2a2`: M0 skeleton adds RaceSim as an empty stub and the WPF OverlayWindow; App uses only OverlayWindow and TaskmgrWatcher.
- `b52e269772`: Adds NativeExternalOverlay (Win32 + Direct2D External overlay), which App uses next to OverlayWindow. RaceSim is still an unused stub.
- `b91d559a6f`: Smell emerges: RaceSim becomes the real physics racer (HeightField in, CarState out). App gets the `_race` field and couples it with both overlays (SetTerrain/Step/GetCarState, then SetCarPose and ClearRoi on OverlayWindow and NativeExternalOverlay). Both overlay classes gain car-pose drawing.
- `23047d2a43`: M4 player shell reworks App and adds more race/overlay coupling (e.g. StartTracking/StopTracking reset `_race` and both overlays' car poses). RaceSim and both overlays change.
- `f8881d4d0b`: Coin system and throttle decay are added to RaceSim/CarState and drawn by both overlays, which widens the shared concern.
- `4332fa7f66`: Coin mode toggle runs through RaceSim, App and both overlays.

## 2. Scattered Functionality in CPURacer.App (CPURacer.App)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: CPURacer.Taskmgr' CPURacer.Overlay

**Classes:** CPURacer.Taskmgr.TaskmgrWatcher; CPURacer.Overlay.OverlayWindow; CPURacer.Overlay.NativeExternalOverlay; CPURacer.Taskmgr.TrackNativeApi

**Emerged in:** b52e269772

**How:** This commit added NativeExternalOverlay. App's ToggleTracking now calls TrackNativeApi.IsAvailable, TaskmgrWatcher.SetFollowMode/Start/Stop and ApplyRoi/ClearRoi on both OverlayWindow and the new NativeExternalOverlay, so Taskmgr tracking and overlay placement are spread over CPURacer.Taskmgr and CPURacer.Overlay with exactly the four reported classes. NativeExternalOverlay itself also uses ChartRoi and NativeMethods. Caveat: App already mixed TaskmgrWatcher/TrackNativeApi with OverlayWindow before this commit (from 7f22584dd0). If Designite tracks this smell only by its pair of components, it may have been reported earlier; the participant set given here first exists at b52e269772.

**Timeline:**

- `265b14f2a2`: M0 skeleton adds TaskmgrWatcher and OverlayWindow. App creates both and disposes them together.
- `0bd31c2eab`: M1 ROI tracking: TaskmgrWatcher emits ChartRoi and App passes it to OverlayWindow.ApplyRoi.
- `7f22584dd0`: Adds TrackNativeApi (native tracker P/Invoke). App's ToggleTracking now checks TrackNativeApi.IsAvailable next to the watcher and OverlayWindow calls.
- `e3b4c54954`: Dual follow modes: TrackFollowMode (in TrackNativeApi.cs) is used by TaskmgrWatcher, OverlayWindow and App.
- `b52e269772`: Smell emerges: adds NativeExternalOverlay (uses ChartRoi, NativeMethods and the Taskmgr namespace). App's ToggleTracking/SetFollowMode now drive TrackNativeApi, TaskmgrWatcher, OverlayWindow and NativeExternalOverlay together.
- `ed6c98d221`: Stabilizes the native External overlay; NativeExternalOverlay, TaskmgrWatcher and App change together around Z-order/foreground handling.
- `23047d2a43`: M4 shell splits tracking into StartTracking/StopTracking. StartTracking uses exactly TrackNativeApi, TaskmgrWatcher, OverlayWindow and NativeExternalOverlay, and tracking now starts automatically.
