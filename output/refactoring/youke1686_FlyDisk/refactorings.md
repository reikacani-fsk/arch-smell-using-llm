# Refactoring of the architectural smells of youke1686/FlyDisk

The cycles came from two places. `L2Verifier` (Engine) used the UI helper `DiskText`, and `Locale` and `ShortcutIcon` used `LogService` (Engine). I moved `LogService` into `FlyDisk.Models`, next to `ServiceConstants.DataDirectory`, which is the only thing it needs. I moved `DiskText` next to `PhysicalDiskInfo` in the new `FlyDisk.Engine.Disks`. `Locale` now reports resource-loading problems through a `DiagnosticLog` hook that `Program.Main` connects to `LogService` before any text is looked up. The 59-type Engine is split into four layers with no cycles: `FlyDisk.Engine` (target service, L1 cache, iSCSI initiator, memory, plus `CacheStats` moved in from Models), `FlyDisk.Engine.L2` (SSD cache, ledger, verifier), `FlyDisk.Engine.Disks` (physical and remote disks, SMART, `IBlockSource`, `DiskText`) and `FlyDisk.Engine.HandleScan`, which now also holds its only client `VolumeOccupancy`. The UI root is down to 29 types: the shared prompt windows (`Dialogs`, `WarningForm`, `RiskBypassForm`) went to the new `FlyDisk.Prompts`, and `EmbeddedFont` went to Theming next to `AppIcon`. By my count the graph is now 9 namespaces and 22 dependencies (average degree 4.89), with no cycles and no dependency on a less stable component. Doc-comment `cref`s that would have pointed upward were turned into `<c>` text. To keep the diff small, the large files (`PhysicalDiskHandle.cs`, `SmartCounters.cs`, `RemotePeer.cs`, `RemoteProtocol.cs`, `L2LedgerFormat.cs`, `SsdCacheService.cs`, `L2Verify.cs`) only had their namespace declarations changed and stay in their old folders.

## 1. Cyclic Dependency in FlyDisk (FlyDisk): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: FlyDisk' FlyDisk.Engine

**Refactorings:** Move Class

- Moved `FlyDisk.DiskText` to `FlyDisk.Engine.Disks.DiskText` (Engine/Disks/DiskText.cs), next to `PhysicalDiskInfo`, which it describes.
- Moved `L2Verifier` and its result types to namespace `FlyDisk.Engine.L2`. They now use `DiskText` from the Disks layer instead of the UI namespace.
- Updated `using` directives in the UI files (Form1, L2Manage, L2Verify, Occupancy, PickerForm, Inspector, Settings).

**Rationale:** The only dependency from Engine to the UI namespace was `L2Verifier` calling `DiskText.Full`. `DiskText` only formats `PhysicalDiskInfo` with `Locale`, so it belongs next to `PhysicalDiskInfo`. Now nothing in any Engine namespace names a `FlyDisk` type, and the dependency only runs UI → Engine. `DiskText` itself is unchanged, so the text it produces is the same.

## 2. Cyclic Dependency in FlyDisk (FlyDisk): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: FlyDisk' FlyDisk.Localization' FlyDisk.Engine

**Refactorings:** Move Class; Invert Dependency

- Moved `DiskText` into `FlyDisk.Engine.Disks` (breaks Engine → FlyDisk).
- Moved `LogService` from `FlyDisk.Engine` to `FlyDisk.Models` (Models/LogService.cs) (breaks Localization → Engine).
- Added `Locale.DiagnosticLog` (an `Action<string>` hook) and wired it in `Program.Main` with `Locale.DiagnosticLog = LogService.DebugFile;` before the first text lookup. `Locale` no longer names any other component.

**Rationale:** All three edges of the cycle FlyDisk → Localization → Engine → FlyDisk are gone. Engine no longer uses UI types, and Localization now depends on no component at all. Missing or broken language resources are still written to the same diagnostic log, because the hook is connected before `Locale` is first used.

## 3. God Component in FlyDisk (FlyDisk): fixed

**Designite:** The tool detected the smell in this component because the component contains high number of classes. Number of classes in the component are: 35

**Refactorings:** Move Class; Extract Component

- Moved `DiskText` to `FlyDisk.Engine.Disks`.
- Moved `EmbeddedFont` from Form1.cs to `FlyDisk.Theming.EmbeddedFont` (Theming/EmbeddedFont.cs), next to `AppIcon`, which also loads an embedded resource. Its `cref` to `Form1` became `<c>Form1</c>`.
- Extracted the new component `FlyDisk.Prompts` (folder Prompts/) with `Dialogs` (+ nested `ChoiceForm`), `WarningForm` and `RiskBypassForm`. These are the themed prompt and confirmation windows that every form uses. The `cref` to `DiskText` in `Dialogs` became `<c>DiskText</c>`.
- Added `using FlyDisk.Prompts;` to Form1, L2Manage, Occupancy, Program, RemoteForm and Settings.

**Rationale:** `FlyDisk` goes from 35 to 29 types. `Prompts` depends only on Theming and Localization, and no type in it names a `FlyDisk` type, so there is no cycle. Its instability (about 0.3) is above Theming's (about 0.12). It has 4 types, so the feature-concentration rule does not apply. Adding `EmbeddedFont` keeps Theming's cohesion below the threshold (2 groups / 15 types).

## 4. Scattered Functionality in FlyDisk (FlyDisk): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Localization' FlyDisk.Models

**Refactorings:** none

- No dedicated change. The methods that format localized messages and read or write configuration (`Locale` + `ConfigService`/`StateService`/`DiskConfig`) stay where they are.

**Rationale:** Left unchanged. These UI methods combine two cross-cutting services: localized text and configuration/persistence. Moving `LogService` into Models adds UI methods that call `Locale` and `LogService` to this same {Localization, Models} set. Removing the smell would mean wrapping localization or logging behind a facade in one of the two components, or merging them, which would hide the dependency or make one component incohesive.

## 5. Scattered Functionality in FlyDisk (FlyDisk): renamed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Localization' FlyDisk.Engine' FlyDisk.Models

**Refactorings:** Move Class

- `LogService` now lives in Models and the Engine is split into `Engine`, `Engine.Disks`, `Engine.L2` and `Engine.HandleScan`, so the UI methods that called {Localization, Engine, Models} now call different, finer component sets.

**Rationale:** The exact set {Localization, Engine, Models} no longer occurs in the same form, because the called Engine types are now spread over separate layers. Coordinating Locale, configuration and the engine is the job of the UI composition layer, so methods that combine them remain. Scattered-functionality instances over the new sets are possible (I didn't check them all).

## 6. Scattered Functionality in FlyDisk (FlyDisk): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Localization' FlyDisk.Engine

**Refactorings:** Move Class

- Moved `LogService` (one of the main 'Engine' types these UI methods called) to Models.
- Moved `PhysicalDiskHandle`, `RemotePeer` and `IBlockSource`/`BlockSourceInfo` to `FlyDisk.Engine.Disks`, and `SsdCacheService`/`L2Verifier` to `FlyDisk.Engine.L2`.

**Rationale:** The calls that made up the {Localization, Engine} set now go to different components (Models, Engine.Disks, Engine.L2), so this exact set is gone. Formatting localized messages around engine calls is a legitimate UI responsibility, so other call sets that combine Localization with an engine layer can remain.

## 7. Scattered Functionality in FlyDisk (FlyDisk): renamed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Engine' FlyDisk.Models

**Refactorings:** Move Class

- `LogService` moved from Engine to Models, and the disk/L2 types moved to `Engine.Disks` / `Engine.L2`.

**Rationale:** The participating Engine types (`PhysicalDiskHandle`, `SsdCacheService`, `LogService`, `SystemMemory`, `BlockSourceInfo`) are now in three different components, so the old {Engine, Models} set is no longer one coherent call set. UI methods that combine configuration with engine calls remain, because that is their job.

## 8. Cyclic Dependency in FlyDisk.Engine (FlyDisk): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: FlyDisk.Engine' FlyDisk.Localization

**Refactorings:** Move Class; Invert Dependency

- Moved `LogService` from `FlyDisk.Engine` to `FlyDisk.Models`.
- Replaced the `LogService` calls in `Locale.Load` with the `Locale.DiagnosticLog` hook, wired in `Program.Main`.

**Rationale:** Localization no longer depends on Engine, or on anything else, so the Engine ↔ Localization cycle is gone. The Engine layers still use `Locale`, so the dependency points only from Engine to Localization.

## 9. God Component in FlyDisk.Engine (FlyDisk): fixed

**Designite:** The tool detected the smell in this component because the component contains high number of classes. Number of classes in the component are: 59

**Refactorings:** Split Component; Merge Components; Move Class

- Changed the namespace of `PhysicalDiskInfo`/`PhysicalDiskHandle`, `SmartCounterSnapshot`/`SmartCounterReader`, `RemoteDiskInfo`/`RemotePeer`/`RemoteChannel`/`RemoteProtocol` and the remote exceptions to `FlyDisk.Engine.Disks`. Moved `IBlockSource`/`BlockSourceInfo` and `DiskText` into Engine/Disks/ (17 types: local and remote block sources).
- Changed the namespace of the ledger format types, `SsdCacheService`, `L2LedgerUnusableException`, `L2CacheInfo` and `L2Verifier` (+ its result types) to `FlyDisk.Engine.L2`. Moved `LedgerCommit` to Engine/L2/ (22 types).
- Merged `VolumeOccupancy` into `FlyDisk.Engine.HandleScan` (Engine/HandleScan/VolumeOccupancy.cs, 17 types).
- Kept `TargetService`, `CacheService`, `CachedPhysicalDisk`, `IscsiInitiator`, `SystemMemory`, the engine result types and `CacheStats` (moved in from Models) in `FlyDisk.Engine` (20 types).
- Moved `LogService` to Models.
- Changed `cref`s that would have pointed upward (`PhysicalDiskHandle` → `SsdCacheService`, `L2LedgerUnusableException` → `TargetService`) into `<c>` text.

**Rationale:** No component has 30 types any more. The layers form a cycle-free hierarchy: Engine → {L2, Disks}, L2 → Disks, and all of them → {Localization, Models}. Each layer is one cohesive group. Instabilities (by my type counts): Engine about 0.63 ≥ L2 about 0.59 ≥ Disks about 0.1 ≥ Localization and Models at 0, so there is no unstable dependency. The graph has 9 namespaces and 22 dependencies, average degree 4.89, so no dense structure.

## 10. Scattered Functionality in FlyDisk.Engine (FlyDisk): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Localization' FlyDisk.Models

**Refactorings:** none

- No dedicated change.

**Rationale:** Left unchanged. Engine methods build localized error messages (`Locale`) from configuration and geometry (`BlockGeometry`, `DiskConfig`), and with `LogService` now in Models their diagnostic logging also counts towards Models. The same pattern now probably also appears in `Engine.Disks` and `Engine.L2` (localized messages plus diagnostic logging), which were part of `Engine` before. Localization and Models are the two most stable leaf components. Removing the pattern would mean hiding one of them behind a facade inside the engine, which would copy or hide the dependency rather than remove it. I accepted this trade because moving `LogService` out of Engine is what breaks the cycles and the unstable dependencies.

## 11. Unstable Dependency in FlyDisk.Engine (FlyDisk): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): FlyDisk

**Refactorings:** Move Class

- Moved `DiskText` from `FlyDisk` to `FlyDisk.Engine.Disks`.

**Rationale:** No Engine component depends on the UI namespace (instability about 1.0) any more. `L2Verifier` now uses `DiskText` from `Engine.Disks` (instability about 0.1), which is more stable than `Engine.L2`.

## 12. Ambiguous Interface in FlyDisk.Engine.HandleScan (FlyDisk): fixed

**Designite:** The tool detected the smell in this component because the component provides only a single' general entry-point via the following class: HandleInfoRetriever

**Refactorings:** Merge Components

- Moved `VolumeOccupancy` (+ nested `SafeFindVolumeHandle`) from `FlyDisk.Engine` into `FlyDisk.Engine.HandleScan` (Engine/HandleScan/VolumeOccupancy.cs). It was the only client of `HandleInfoRetriever`.
- Updated Occupancy.cs to use `FlyDisk.Engine.HandleScan`.

**Rationale:** HandleScan was an implementation detail of the occupancy scan, cut off from its only client. Merged with that client, the component's interface is now `VolumeOccupancy.Scan` as well as `HandleInfoRetriever.FindOccupants`: two public methods, so no single generic entry point. It depends only on Localization and Models (instability about 0.4), and only the UI depends on it.

## 13. Unstable Dependency in FlyDisk.Localization (FlyDisk): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): FlyDisk.Engine

**Refactorings:** Move Class; Invert Dependency

- Moved `LogService` to `FlyDisk.Models`.
- Replaced `Locale`'s direct logging with the `Locale.DiagnosticLog` hook, wired in `Program.Main`.

**Rationale:** Localization now depends on no component, so it cannot depend on a less stable one. The same messages still reach the diagnostic log.

## 14. Feature Concentration in FlyDisk.Models (FlyDisk): fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [L2DiskSnapshot' AppState' L2DiskConfig' DiskConfig' StateService' BlockGeometry' ServiceConstants' ConfigService]' [CacheStats]. LCC (Lack of Component Cohesion) = 0'22

**Refactorings:** Move Class

- Moved `CacheStats` (and the `ReadOutcomeWindow` record) from `FlyDisk.Models` to `FlyDisk.Engine` (Engine/CacheStats.cs). `CacheService.FillSnapshot` and `TargetService.CreateSnapshot` produce it.
- Moved `LogService` into Models; it uses `ServiceConstants`.

**Rationale:** `CacheStats` was the isolated group in Models; no Models type used it. It is the engine's snapshot type and now sits with its producers. Models now has 9 types in one connected group, so its cohesion value is 0. Models still depends on nothing (instability 0).

## 15. Cyclic Dependency in FlyDisk.Theming (FlyDisk): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: FlyDisk.Theming' FlyDisk.Engine' FlyDisk

**Refactorings:** Move Class

- Moved `LogService` from Engine to Models, so `ShortcutIcon` now uses `FlyDisk.Models.LogService`.
- Moved `DiskText` into `FlyDisk.Engine.Disks` (breaks Engine → FlyDisk).

**Rationale:** Theming now depends only on Models, and Engine no longer depends on the UI namespace. The cycle Theming → Engine → FlyDisk → Theming has no edges left.

## 16. Unstable Dependency in FlyDisk.Theming (FlyDisk): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): FlyDisk.Engine

**Refactorings:** Move Class

- Moved `LogService` to `FlyDisk.Models`; `ShortcutIcon` keeps calling it unchanged.

**Rationale:** Theming (instability about 0.12) now depends only on Models (instability 0), which is more stable. The dependency on Engine is gone.

## New smells

- Scattered Functionality in FlyDisk.Engine (FlyDisk): The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Engine.Disks' FlyDisk.Models
- Scattered Functionality in FlyDisk.Engine (FlyDisk): The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Localization' FlyDisk.Engine.Disks' FlyDisk.Models
- Scattered Functionality in FlyDisk.Engine.Disks (FlyDisk): The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Localization' FlyDisk.Models
- Scattered Functionality in FlyDisk.Engine.L2 (FlyDisk): The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Models' FlyDisk.Localization
- Scattered Functionality in FlyDisk (FlyDisk): The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Prompts' FlyDisk.Localization' FlyDisk.Engine.Disks' FlyDisk.Engine.L2' FlyDisk.Models
- Scattered Functionality in FlyDisk (FlyDisk): The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Prompts' FlyDisk.Localization' FlyDisk.Engine.Disks' FlyDisk.Engine
- Scattered Functionality in FlyDisk (FlyDisk): The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Engine.Disks' FlyDisk.Prompts' FlyDisk.Localization
- Scattered Functionality in FlyDisk (FlyDisk): The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Prompts' FlyDisk.Localization
- Scattered Functionality in FlyDisk (FlyDisk): The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Engine.Disks' FlyDisk.Localization
- Scattered Functionality in FlyDisk (FlyDisk): The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Engine.Disks' FlyDisk.Prompts' FlyDisk.Localization' FlyDisk.Models
- Scattered Functionality in FlyDisk (FlyDisk): The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Models' FlyDisk.Engine.L2' FlyDisk.Localization' FlyDisk.Prompts
- Scattered Functionality in FlyDisk (FlyDisk): The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Engine.L2' FlyDisk.Prompts' FlyDisk.Localization
- Scattered Functionality in FlyDisk (FlyDisk): The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Localization' FlyDisk.Engine.L2
