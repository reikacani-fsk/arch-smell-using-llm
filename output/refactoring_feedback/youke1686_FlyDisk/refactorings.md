# Refactoring of the architectural smells of youke1686/FlyDisk

Final version, with no code changes since the last submission (8 smells, down from 16; the build succeeds and there are no tests). `LogService` moved from Engine to Models. Localization (`Locale`, `LocalizationManager`, `ILocalizable`) was merged into Models, the stable foundation component (config, state, constants, diagnostic log, localized text). The 59-type Engine was split into four layers with no cycles: `Engine` (target, L1 cache, iSCSI initiator, memory, `CacheStats` from Models), `Engine.L2` (SSD cache, ledger, verifier), `Engine.Disks` (local and remote disks, SMART, `IBlockSource`, `DiskText`) and `Engine.HandleScan` (now with its client `VolumeOccupancy`). The UI root is down to 27 types: `DiskText` went to Disks, `EmbeddedFont` to Theming, and the inspector window to the new `FlyDisk.Inspection`. `CacheService` no longer repeats L2's failure logging. All cycles, unstable dependencies, god components, the ambiguous interface and the feature concentration are gone, and the graph has an average degree below 5. Eight scattered-functionality instances remain. Six are in the UI root, which combines Models with Disks, L2, Engine and Theming. One is in `FlyDisk.Engine` ({Disks, Models}: `TargetService`/`CachedPhysicalDisk` drive the disk layer and log or localize around it). One is in `FlyDisk.Engine.L2` ({Disks, Models}: `L2Verifier.OpenLedger`/`ValidateTargetDisk` open the disk and report localized errors). Each is that component's coordination job. Removing them would need pass-through facades, method splits made only for the metric, or merges that would bring back the god components or the cycles.

## 1. Cyclic Dependency in FlyDisk (FlyDisk): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: FlyDisk' FlyDisk.Engine

**Refactorings:** Move Class

- Moved `FlyDisk.DiskText` to `FlyDisk.Engine.Disks.DiskText` (Engine/Disks/DiskText.cs), next to `PhysicalDiskInfo`, which it formats.
- Moved `L2Verifier` and its result types to namespace `FlyDisk.Engine.L2`. They use `DiskText` from the Disks layer.
- Updated `using` directives in Form1, L2Manage, L2Verify, Occupancy, PickerForm, Inspector and Settings.

**Rationale:** The only Engine → FlyDisk dependency was `L2Verifier` calling `DiskText.Full`. `DiskText` now lives next to `PhysicalDiskInfo` in a lower layer, so no Engine namespace names a UI type and the dependency only runs UI → Engine. `DiskText` is unchanged.

## 2. Cyclic Dependency in FlyDisk (FlyDisk): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: FlyDisk' FlyDisk.Localization' FlyDisk.Engine

**Refactorings:** Move Class; Merge Components

- Moved `DiskText` into `FlyDisk.Engine.Disks` (breaks Engine → FlyDisk).
- Moved `LogService` from `FlyDisk.Engine` to `FlyDisk.Models` (Models/LogService.cs).
- Merged `FlyDisk.Localization` into `FlyDisk.Models`: `Locale`, `LocalizationManager` and `ILocalizable` are declared in namespace `FlyDisk.Models` (files and JSON dictionaries stay in Localization/). `Locale` calls `LogService.DebugFile` directly, as before.

**Rationale:** Localization is no longer a separate component. `Locale` and `LogService` are both in Models, which depends on nothing, and Engine does not depend on the UI. None of the three edges of the original cycle remain. `Locale` behaves exactly as before.

## 3. God Component in FlyDisk (FlyDisk): fixed

**Designite:** The tool detected the smell in this component because the component contains high number of classes. Number of classes in the component are: 35

**Refactorings:** Move Class; Extract Component

- Moved `DiskText` to `FlyDisk.Engine.Disks`.
- Moved `EmbeddedFont` from Form1.cs to `FlyDisk.Theming.EmbeddedFont` (Theming/EmbeddedFont.cs), next to `AppIcon`, which also loads an embedded resource. Its `cref` to `Form1` became `<c>Form1</c>`.
- Extracted the inspector window into the new component `FlyDisk.Inspection` (namespace change in Inspector.cs and Inspector.Designer.cs): `Inspector`, `SpeedState`, `DiskItem`, `StatText`, `BriefView`, `SpeedTile`. `Form1` gets `using FlyDisk.Inspection;`.

**Rationale:** `FlyDisk` goes from 35 to 27 types. `Inspection` is one cohesive window that depends on Engine, Disks, Models and Theming and names no root type, so there is no cycle. Its instability (about 0.9) is above that of everything it uses. `Form1` only constructs it, so the root's call sets do not change.

## 4. Scattered Functionality in FlyDisk (FlyDisk): renamed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Localization' FlyDisk.Models

**Refactorings:** Merge Components; Move Class

- Merged `FlyDisk.Localization` (`Locale`, `LocalizationManager`, `ILocalizable`) into `FlyDisk.Models` and replaced `using FlyDisk.Localization;` with `using FlyDisk.Models;` in all users.
- Moved `LogService` into `FlyDisk.Models`.

**Rationale:** Designite found that Localization and Models realise one concern: the app's foundation services, which every layer uses together. They are now one stable, cohesive component (Ce 0, instability 0, one dependency group), so this concern is no longer spread over two components. A {Theming, Models} combination remains in the UI root (theme switching plus saving config), which is the UI's job.

## 5. Scattered Functionality in FlyDisk (FlyDisk): renamed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Localization' FlyDisk.Engine' FlyDisk.Models

**Refactorings:** Merge Components; Move Class

- Merged Localization into Models and moved `LogService` to Models.
- Split the Engine into `Engine`, `Engine.Disks`, `Engine.L2` and `Engine.HandleScan`.

**Rationale:** The original set {Localization, Engine, Models} no longer exists. The UI root's coordination of the L2 cache with config, localization and logging remains as a {Models, Engine.L2} combination. Coordinating engine layers with the foundation is the composition root's job, and a pass-through facade would only hide it.

## 6. Scattered Functionality in FlyDisk (FlyDisk): renamed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Localization' FlyDisk.Engine

**Refactorings:** Merge Components; Move Class; Consolidate Duplicate Logic

- Merged Localization into Models.
- Moved `LogService` to Models, the disk and remote types to `Engine.Disks`, and the L2 types to `Engine.L2`.
- Removed the duplicate try/catch + `LogService.DebugFile` around `_ssd.CommitLedger(...)` and `_ssd.Release()` in `CacheService.CommitLedger` / `CacheService.Release`. `SsdCacheService.CommitLedger`/`Release` already catch and log every failure, so error handling now exists only in L2.

**Rationale:** The set {Localization, Engine} is gone, and the {Engine.L2, Models} instance in `FlyDisk.Engine` is removed because the cache no longer repeats L2's failure logging. The removed handlers could never fire, because the L2 methods never throw. The UI root keeps a {Models, Disks, Engine} combination: `Form1` starts and stops targets and describes disks in localized text, which is its job.

## 7. Scattered Functionality in FlyDisk (FlyDisk): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Engine' FlyDisk.Models

**Refactorings:** Move Class

- Moved `LogService` from Engine to Models, and the disk/L2 types to `Engine.Disks` / `Engine.L2`.

**Rationale:** The participating Engine types now sit in separate layers. The UI root still coordinates engine operations with config and localization (an {Engine, Models} combination). That is its role as composition root.

## 8. Cyclic Dependency in FlyDisk.Engine (FlyDisk): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: FlyDisk.Engine' FlyDisk.Localization

**Refactorings:** Move Class; Merge Components

- Moved `LogService` from `FlyDisk.Engine` to `FlyDisk.Models`.
- Merged `FlyDisk.Localization` into `FlyDisk.Models`.

**Rationale:** `Locale` calls `LogService` inside the same component, and Models depends on no component. The Engine ↔ Localization cycle is gone.

## 9. God Component in FlyDisk.Engine (FlyDisk): fixed

**Designite:** The tool detected the smell in this component because the component contains high number of classes. Number of classes in the component are: 59

**Refactorings:** Split Component; Merge Components; Move Class

- Changed the namespace of `PhysicalDiskInfo`/`PhysicalDiskHandle`, `SmartCounterSnapshot`/`SmartCounterReader`, `RemoteDiskInfo`/`RemotePeer`/`RemoteChannel`/`RemoteProtocol` and the remote exceptions to `FlyDisk.Engine.Disks`. Moved `IBlockSource`/`BlockSourceInfo` and `DiskText` to Engine/Disks/ (17 types).
- Changed the namespace of the ledger format types, `SsdCacheService`, `L2LedgerUnusableException`, `L2CacheInfo` and `L2Verifier` (+ result types) to `FlyDisk.Engine.L2`. Moved `LedgerCommit` to Engine/L2/ (22 types).
- Merged `VolumeOccupancy` into `FlyDisk.Engine.HandleScan` (17 types).
- Kept `TargetService`, `CacheService`, `CachedPhysicalDisk`, `IscsiInitiator`, `SystemMemory` and the engine result types in `FlyDisk.Engine`, plus `CacheStats` from Models (20 types).
- Changed upward `cref`s (`PhysicalDiskHandle` → `SsdCacheService`, `L2LedgerUnusableException` → `TargetService`) into `<c>` text.

**Rationale:** No component reaches 30 types. The layers form a cycle-free hierarchy: Engine → {L2, Disks}, L2 → Disks, and all of them → Models. Each layer is cohesive. Instabilities (by my type counts): Engine about 0.63 ≥ L2 about 0.59 ≥ Disks about 0.1 ≥ Models 0. The remaining {Disks, Models} combination in `FlyDisk.Engine` (`TargetService`/`CachedPhysicalDisk` driving the disk layer while logging and localizing) is the engine's orchestration role.

## 10. Scattered Functionality in FlyDisk.Engine (FlyDisk): renamed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Localization' FlyDisk.Models

**Refactorings:** Merge Components; Move Class

- Merged Localization into Models.
- Moved `LogService` into Models.

**Rationale:** The Engine methods that combined `Locale` with `BlockGeometry` and logging now call one foundation component, so {Localization, Models} is no longer scattered. A {Disks, Models} combination remains in `Engine.L2`: `L2Verifier.OpenLedger`/`ValidateTargetDisk` open the source disk and report localized errors. That is the verifier's core job, and splitting the methods only for the metric would not improve the design.

## 11. Unstable Dependency in FlyDisk.Engine (FlyDisk): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): FlyDisk

**Refactorings:** Move Class

- Moved `DiskText` from `FlyDisk` to `FlyDisk.Engine.Disks`.

**Rationale:** No Engine component depends on the UI namespace (instability about 1.0) any more. `L2Verifier` uses `DiskText` from `Engine.Disks`, which is more stable (instability about 0.1).

## 12. Ambiguous Interface in FlyDisk.Engine.HandleScan (FlyDisk): fixed

**Designite:** The tool detected the smell in this component because the component provides only a single' general entry-point via the following class: HandleInfoRetriever

**Refactorings:** Merge Components

- Moved `VolumeOccupancy` (+ nested `SafeFindVolumeHandle`), the only client of `HandleInfoRetriever`, into `FlyDisk.Engine.HandleScan` (Engine/HandleScan/VolumeOccupancy.cs). Updated Occupancy.cs.

**Rationale:** The component now exposes `VolumeOccupancy.Scan` as well as `HandleInfoRetriever.FindOccupants`: two public methods, so no single generic entry point. It depends only on Models, and only the UI depends on it.

## 13. Unstable Dependency in FlyDisk.Localization (FlyDisk): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): FlyDisk.Engine

**Refactorings:** Merge Components; Move Class

- Moved `LogService` to `FlyDisk.Models`.
- Merged `FlyDisk.Localization` into `FlyDisk.Models`.

**Rationale:** The former Localization types are in the most stable component (instability 0), which depends on nothing.

## 14. Feature Concentration in FlyDisk.Models (FlyDisk): fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [L2DiskSnapshot' AppState' L2DiskConfig' DiskConfig' StateService' BlockGeometry' ServiceConstants' ConfigService]' [CacheStats]. LCC (Lack of Component Cohesion) = 0'22

**Refactorings:** Move Class

- Moved `CacheStats` (and the `ReadOutcomeWindow` record) from `FlyDisk.Models` to `FlyDisk.Engine` (Engine/CacheStats.cs), next to its producers `CacheService.FillSnapshot` and `TargetService.CreateSnapshot`.
- Moved `LogService`, `Locale`, `LocalizationManager` and `ILocalizable` into Models; they are connected through `LogService` → `ServiceConstants` and `Locale` → `LogService`.

**Rationale:** `CacheStats` was the isolated group in Models. Models now has 12 types in one connected group (cohesion value 0) and still depends on nothing.

## 15. Cyclic Dependency in FlyDisk.Theming (FlyDisk): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: FlyDisk.Theming' FlyDisk.Engine' FlyDisk

**Refactorings:** Move Class

- Moved `LogService` from Engine to Models; `ShortcutIcon` uses `FlyDisk.Models.LogService`.
- Moved `DiskText` into `FlyDisk.Engine.Disks` (breaks Engine → FlyDisk).

**Rationale:** Theming depends only on Models, and Engine no longer depends on the UI. The cycle Theming → Engine → FlyDisk → Theming has no edges left.

## 16. Unstable Dependency in FlyDisk.Theming (FlyDisk): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): FlyDisk.Engine

**Refactorings:** Move Class

- Moved `LogService` to `FlyDisk.Models`; `ShortcutIcon` keeps calling it unchanged.

**Rationale:** Theming (instability about 0.12) now depends only on Models (instability 0), which is more stable.

## New smells

- Scattered Functionality in FlyDisk (FlyDisk): The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Models' FlyDisk.Engine.Disks' FlyDisk.Engine.L2
- Scattered Functionality in FlyDisk (FlyDisk): The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Engine.Disks' FlyDisk.Models
- Scattered Functionality in FlyDisk.Engine (FlyDisk): The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Engine.Disks' FlyDisk.Models
