# Refactoring of the architectural smells of youke1686/FlyDisk

LogService moved from FlyDisk.Engine to FlyDisk.Models, where ServiceConstants (the only thing it uses) lives. Locale's logging was inverted through a `Locale.DiagnosticLog` hook that Program sets, so Localization depends on no other component. The Engine God Component (59 types) was split into three components with one-way dependencies: FlyDisk.Engine (core runtime: L1 cache, target, iSCSI initiator, remote peer, CacheStats), FlyDisk.Engine.Devices (OS and hardware access: physical disks, SMART, system memory, IBlockSource/BlockSourceInfo, DiskText) and FlyDisk.Engine.L2 (SSD cache, ledger format, ledger commit, verifier). DiskText moved from the UI root namespace to Devices, which removes the Engine→FlyDisk back-dependency. VolumeOccupancy moved into HandleScan, which now has two real entry points. CacheStats moved out of Models into the engine that produces it. All cycles are gone and every component depends only on more stable ones. The graph has 8 components and 19 dependencies (average degree 4.75, below the threshold of 5). The FlyDisk God Component and the Scattered Functionality smells remain because of documented trade-offs. Not re-checked with Designite; the counts are my own reading of the code.

## 1. Cyclic Dependency in FlyDisk (FlyDisk): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: FlyDisk' FlyDisk.Engine

**Refactorings:** Move Class

- Moved `FlyDisk.DiskText` to `FlyDisk.Engine.Devices.DiskText` (new file FlyDisk/Engine/Devices/DiskText.cs), next to `PhysicalDiskInfo`, which it formats.
- Moved the L2 verifier types in L2Verify.cs (`L2Verifier`, `L2VerifyPhase`, `L2VerifyProgress`, `L2VerifyResult`, `L2RepairResult`) to namespace `FlyDisk.Engine.L2` and replaced the `Engine.`-qualified names in `L2VerifyForm` with usings.
- Moved `LogService` to `FlyDisk.Models`, so root types no longer need Engine only for logging.

**Rationale:** The only Engine→FlyDisk dependency was L2Verifier using DiskText. DiskText now lives in Engine.Devices, so no Engine component names any root type and the cycle FlyDisk↔Engine is gone. FlyDisk still depends on the engine components, in one direction only. The disk descriptions produced are identical.

## 2. Cyclic Dependency in FlyDisk (FlyDisk): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: FlyDisk' FlyDisk.Localization' FlyDisk.Engine

**Refactorings:** Move Class; Invert Dependency

- Moved `LogService` from `FlyDisk.Engine` to `FlyDisk.Models` (FlyDisk/Models/LogService.cs).
- Added `Locale.DiagnosticLog` (an `Action<string>`), used in place of the direct `LogService.DebugFile` calls in `Locale.Load`. `Program.Main` sets `Locale.DiagnosticLog = LogService.DebugFile` before anything is localized.
- Moved `DiskText` to `FlyDisk.Engine.Devices` (breaks Engine→FlyDisk).

**Rationale:** The cycle was FlyDisk→Localization→Engine(LogService)→FlyDisk(DiskText). Localization now depends on nothing, and no engine component depends on the root, so the cycle is gone. The same log lines are written, because the hook is set first thing in Main.

## 3. God Component in FlyDisk (FlyDisk): not_fixed

**Designite:** The tool detected the smell in this component because the component contains high number of classes. Number of classes in the component are: 35

**Refactorings:** Move Class

- Moved `DiskText` out of the root namespace to `FlyDisk.Engine.Devices` (35 → 34 types).

**Rationale:** Left mostly unchanged as a trade-off. Every cohesive group of root UI types (Inspector windows, occupancy windows, L2 management windows) depends on 4–5 other components (Engine, Devices, Localization, Models, Theming). Extracting one as a new component adds a node with about 6 dependencies and pushes the average degree above 5, creating a Dense Structure smell. Occupancy and L2 management also use the root `Dialogs`, so extracting them would create a new cycle. Moving app-specific forms into Theming would only change counts. The root namespace is now 34 types (threshold 30).

## 4. Scattered Functionality in FlyDisk (FlyDisk): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Localization' FlyDisk.Models

**Refactorings:** none


**Rationale:** Left unchanged. The calling methods are UI methods that both localize text (Locale) and read or write config and state (Models). Localization is a cross-cutting concern used by every user-visible message, not a scattered feature. Removing the overlap would mean merging Localization with Models or hiding the calls, both forbidden. LogService calls now also count to Models, so some root methods fall into this same set; no new set appears from that change.

## 5. Scattered Functionality in FlyDisk (FlyDisk): renamed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Localization' FlyDisk.Engine' FlyDisk.Models

**Refactorings:** none


**Rationale:** Left unchanged. These are UI orchestration methods (Form1, L2Manage, …) that localize messages, use config and drive the engine. Each of the three components realizes a different concern; the methods just combine them. Splitting the engine also spreads some of these calls over Engine, Devices and L2, which is the unavoidable cost of removing the 59-type Engine God Component.

## 6. Scattered Functionality in FlyDisk (FlyDisk): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Localization' FlyDisk.Engine

**Refactorings:** none


**Rationale:** Left unchanged, for the same reason as 5. The UI methods that localize text and call engine operations combine two separate concerns; there is no duplicated concern to consolidate without hiding dependencies.

## 7. Scattered Functionality in FlyDisk (FlyDisk): renamed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Engine' FlyDisk.Models

**Refactorings:** none


**Rationale:** Left unchanged. The methods call engine operations and config/state services (Models), which are distinct concerns. Logging calls now count to Models rather than Engine; the concern itself is not duplicated.

## 8. Cyclic Dependency in FlyDisk.Engine (FlyDisk): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: FlyDisk.Engine' FlyDisk.Localization

**Refactorings:** Move Class; Invert Dependency

- Moved `LogService` to `FlyDisk.Models`.
- Replaced `Locale`'s direct logging with the `Locale.DiagnosticLog` hook, wired by `Program.Main`, and removed `using FlyDisk.Engine` from Locale.cs.

**Rationale:** Localization→Engine existed only because Locale called LogService. Localization now names no Engine type, so the Engine↔Localization cycle is removed. The engine components still use Locale, in one direction.

## 9. God Component in FlyDisk.Engine (FlyDisk): fixed

**Designite:** The tool detected the smell in this component because the component contains high number of classes. Number of classes in the component are: 59

**Refactorings:** Split Component; Move Class

- Created `FlyDisk.Engine.Devices` (14 types). Namespace changed in place for PhysicalDiskHandle.cs and SmartCounters.cs. Moved files: Engine/Devices/IBlockSource.cs, Engine/Devices/SystemMemory.cs, Engine/Devices/DiskText.cs.
- Created `FlyDisk.Engine.L2` (21 types). Namespace changed in place for SsdCacheService.cs, L2LedgerFormat.cs and the verifier part of L2Verify.cs. Moved file: Engine/L2/LedgerCommit.cs.
- Kept the core runtime in `FlyDisk.Engine` (23 types): CacheService and its nested types, CachedPhysicalDisk, TargetService and its result/exception types, IscsiInitiator, RemotePeer, RemoteProtocol, and CacheStats moved in from Models.
- Moved `LogService` to Models and `VolumeOccupancy` to HandleScan.
- Turned two `<see cref>` links into plain text (SsdCacheService→TargetService, PhysicalDiskHandle→SsdCacheService) so no reverse dependency is created.

**Rationale:** Dependencies now run one way: Engine → L2 → Devices, all three → Localization/Models. All three are under 30 types. Each is cohesive: Devices has two groups out of 14 types (LCC 0.14), the others at most two. Instability ordering holds: core about 0.63 > L2 about 0.59 > Devices about 0.1. Moving SystemMemory into Devices is what keeps the core above L2. Average degree is 19×2/8 = 4.75. Only namespaces and usings changed.

## 10. Scattered Functionality in FlyDisk.Engine (FlyDisk): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Localization' FlyDisk.Models

**Refactorings:** none


**Rationale:** Left unchanged. Engine methods produce localized error messages (Locale) and compute block geometry and logging (Models). These are distinct services, not one scattered concern. Removing the overlap would require hiding one of the calls.

## 11. Unstable Dependency in FlyDisk.Engine (FlyDisk): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): FlyDisk

**Refactorings:** Move Class

- Moved `DiskText` from `FlyDisk` to `FlyDisk.Engine.Devices`; `L2Verifier` (now in `FlyDisk.Engine.L2`) uses it from there.

**Rationale:** The engine no longer depends on the unstable root component (I 0.98). DiskText's new home Devices is among the most stable engine components, below the L2 component that uses it, so no new unstable dependency is created.

## 12. Ambiguous Interface in FlyDisk.Engine.HandleScan (FlyDisk): fixed

**Designite:** The tool detected the smell in this component because the component provides only a single' general entry-point via the following class: HandleInfoRetriever

**Refactorings:** Move Class

- Moved `VolumeOccupancy` (with its nested `SafeFindVolumeHandle`) from `FlyDisk.Engine` to `FlyDisk.Engine.HandleScan` (FlyDisk/Engine/HandleScan/VolumeOccupancy.cs).

**Rationale:** VolumeOccupancy maps a disk number to its volume prefixes and runs the handle scan; it is the occupancy entry point. With it, HandleScan offers two public operations (`VolumeOccupancy.Scan` for a disk, `HandleInfoRetriever.FindOccupants` for given prefixes) instead of one, and the Engine→HandleScan dependency disappears. HandleScan (I 0.4) depends only on the more stable Localization and Models. Behaviour is unchanged.

## 13. Unstable Dependency in FlyDisk.Localization (FlyDisk): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): FlyDisk.Engine

**Refactorings:** Move Class; Invert Dependency

- Moved `LogService` to `FlyDisk.Models`.
- Added the `Locale.DiagnosticLog` hook, set by `Program.Main`, in place of the direct LogService calls.

**Rationale:** Localization no longer depends on any component (Ce 0, I 0), so it cannot depend on a less stable one. Log output is unchanged.

## 14. Feature Concentration in FlyDisk.Models (FlyDisk): fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [L2DiskSnapshot' AppState' L2DiskConfig' DiskConfig' StateService' BlockGeometry' ServiceConstants' ConfigService]' [CacheStats]. LCC (Lack of Component Cohesion) = 0'22

**Refactorings:** Move Class

- Moved `CacheStats` (and the `ReadOutcomeWindow` record) from `FlyDisk.Models` to `FlyDisk.Engine` (FlyDisk/Engine/CacheStats.cs); it is the snapshot that the engine produces.
- Added `LogService` to Models; it uses `ServiceConstants`.

**Rationale:** CacheStats was the isolated second group. Models now forms one group (AppState, L2DiskSnapshot, DiskConfig, L2DiskConfig, BlockGeometry, ServiceConstants, ConfigService, StateService, LogService), so LCC is 0. Models still depends on nothing (I 0).

## 15. Cyclic Dependency in FlyDisk.Theming (FlyDisk): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: FlyDisk.Theming' FlyDisk.Engine' FlyDisk

**Refactorings:** Move Class

- Moved `LogService` to `FlyDisk.Models` and removed `using FlyDisk.Engine` from ShortcutIcon.cs.
- Moved `DiskText` to `FlyDisk.Engine.Devices` so no engine component depends on the root.

**Rationale:** Theming→Engine existed only through ShortcutIcon's logging, and Engine→FlyDisk only through DiskText. Both edges are gone, so the Theming→Engine→FlyDisk→Theming cycle is removed. Theming now depends only on Models.

## 16. Unstable Dependency in FlyDisk.Theming (FlyDisk): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): FlyDisk.Engine

**Refactorings:** Move Class

- Moved `LogService` from `FlyDisk.Engine` to `FlyDisk.Models`.

**Rationale:** ShortcutIcon now depends only on Models (I 0) for LogService and ServiceConstants. Theming (I about 0.125) no longer depends on a less stable component.

## New smells

- Scattered Functionality in FlyDisk (FlyDisk): The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Localization' FlyDisk.Engine.Devices' FlyDisk.Engine.L2' FlyDisk.Models
- Scattered Functionality in FlyDisk (FlyDisk): The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Localization' FlyDisk.Engine.Devices' FlyDisk.Engine
- Scattered Functionality in FlyDisk (FlyDisk): The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Engine.Devices' FlyDisk.Localization
- Scattered Functionality in FlyDisk (FlyDisk): The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Models' FlyDisk.Engine.L2' FlyDisk.Localization
- Scattered Functionality in FlyDisk (FlyDisk): The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Engine.Devices' FlyDisk.Models' FlyDisk.Engine.L2
- Scattered Functionality in FlyDisk (FlyDisk): The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Engine.L2' FlyDisk.Localization
- Scattered Functionality in FlyDisk.Engine (FlyDisk): The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Engine.Devices' FlyDisk.Models
- Scattered Functionality in FlyDisk.Engine (FlyDisk): The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Localization' FlyDisk.Engine.Devices' FlyDisk.Models
- Scattered Functionality in FlyDisk.Engine (FlyDisk): The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Localization' FlyDisk.Engine.Devices
- Scattered Functionality in FlyDisk.Engine.Devices (FlyDisk): The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Localization' FlyDisk.Models
- Scattered Functionality in FlyDisk.Engine.L2 (FlyDisk): The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Models' FlyDisk.Localization
