<smells>
<smell id="1">
Smell: Scattered Functionality
Project: CPURacer.App
Component: CPURacer.App
Designite's finding: The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: CPURacer.Game' CPURacer.Overlay
Participating classes: CPURacer.Game.RaceSim; CPURacer.Overlay.NativeExternalOverlay; CPURacer.Overlay.OverlayWindow
Files: src/CPURacer.Game/RaceSim.cs, src/CPURacer.Overlay/NativeExternalOverlay.cs, src/CPURacer.Overlay/OverlayWindow.cs
</smell>
<smell id="2">
Smell: Scattered Functionality
Project: CPURacer.App
Component: CPURacer.App
Designite's finding: The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: CPURacer.Taskmgr' CPURacer.Overlay
Participating classes: CPURacer.Taskmgr.TaskmgrWatcher; CPURacer.Overlay.OverlayWindow; CPURacer.Overlay.NativeExternalOverlay; CPURacer.Taskmgr.TrackNativeApi
Files: src/CPURacer.Overlay/NativeExternalOverlay.cs, src/CPURacer.Overlay/OverlayWindow.cs, src/CPURacer.Taskmgr/TaskmgrWatcher.cs, src/CPURacer.Taskmgr/TrackNativeApi.cs
</smell>
</smells>
<dependency_graph>
CPURacer.App (project CPURacer.App): Ca 0, Ce 14, I 1.00
  -> CPURacer.Capture: App use HeightField, HeightFieldExtractor, ScreenRoiCapture, TaskmgrWindowCapture
  -> CPURacer.Game: App use GameInput, RaceSim
  -> CPURacer.Localization: App use FigglePrompt, Locale, Strings
  -> CPURacer.Overlay: App use NativeExternalOverlay, OverlayWindow
  -> CPURacer.Taskmgr: App use TaskmgrWatcher, TrackFollowMode, TrackNativeApi
CPURacer.Capture (project CPURacer.Capture): Ca 5, Ce 1, I 0.17
  -> CPURacer.Native: TaskmgrWindowCapture, WgcWindowSession use NativeMethods
CPURacer.Game (project CPURacer.Game): Ca 3, Ce 5, I 0.62
  -> CPURacer.Capture: RaceSim use DiagLog, HeightField
  -> CPURacer.Localization: RaceSim use Locale, Strings
  -> CPURacer.Native: RaceSim use CoordMapper
CPURacer.Localization (project CPURacer.Localization): Ca 3, Ce 0, I 0.00
System.Text.RegularExpressions.Generated (project CPURacer.Localization): Ca 0, Ce 0, I 0.00
CPURacer.Native (project CPURacer.Native): Ca 8, Ce 0, I 0.00
CPURacer.Overlay (project CPURacer.Overlay): Ca 1, Ce 6, I 0.86
  -> CPURacer.Capture: NativeExternalOverlay, OverlayWindow use HeightField, HeightFieldExtractor, IFrameCapture
  -> CPURacer.Game: NativeExternalOverlay, OverlayWindow use CarState
  -> CPURacer.Native: NativeExternalOverlay, OverlayWindow use NativeMethods, RECT
CPURacer.Taskmgr (project CPURacer.Taskmgr): Ca 1, Ce 2, I 0.67
  -> CPURacer.Native: TaskmgrWatcher use NativeMethods, RECT
CPURacer.Tests (project CPURacer.Tests): Ca 0, Ce 5, I 1.00
  -> CPURacer.Capture: HeightFieldExtractorTests use HeightFieldExtractor
  -> CPURacer.Localization: LocalizationTests use FigglePrompt, Strings
  -> CPURacer.Native: CoordMapperTests, NativeSmokeTests use CoordMapper, NativeMethods
default (project CPURacer.Tests): Ca 0, Ce 0, I 0.00
10 namespaces, 16 dependencies: average degree 3.20
</dependency_graph>
The solution is src/CPURacer.sln. It has test projects, and all tests pass.
Refactor the code so that the smells above are removed.
