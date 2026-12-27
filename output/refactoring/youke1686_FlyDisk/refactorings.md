# Refactoring of the architectural smells of youke1686/FlyDisk

Moved the diagnostic logger LogService into FlyDisk.Models (the bottom layer, I=0) so Localization and Theming no longer depend on the engine. Split the 59-type FlyDisk.Engine into three components, with all dependencies pointing downward: FlyDisk.Engine.Devices (local and remote block devices, SMART counters, DiskText, VolumeOccupancy), FlyDisk.Engine.L2 (SSD cache, ledger format, L2Verifier) and FlyDisk.Engine (cache service, target service, iSCSI, SystemMemory, CacheStats moved in from Models). Slimmed the FlyDisk UI component to 29 types: EmbeddedFont moved to Theming, and Dialogs/WarningForm/RiskBypassForm moved to a new FlyDisk.CommonDialogs component. Moved the Win32 volume lookup out of VolumeOccupancy into a new HandleScan class, VolumeLocator, so HandleScan has two explicit public operations. Replaced five <see cref> links that pointed up the layers with <c> text. By hand count the graph has 9 components and 22 dependencies (average degree 4.89, under 5), with no cycles and no dependency on a less stable component; the solution builds.

## 1. Cyclic Dependency in FlyDisk (FlyDisk): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: FlyDisk' FlyDisk.Engine

**Refactorings:** Move Class; Split Component

- Moved FlyDisk.DiskText to the new FlyDisk.Engine.Devices.DiskText (file Engine/Devices/DiskText.cs), next to PhysicalDiskInfo, which it formats
- Moved L2Verifier and its result types from namespace FlyDisk.Engine to FlyDisk.Engine.L2; they use DiskText from Devices and no longer name any FlyDisk type
- Updated the qualified Engine.* names in L2VerifyForm and added using directives in Form1, Inspector, L2Manage, Occupancy, PickerForm and Settings

**Rationale:** The cycle FlyDisk <-> FlyDisk.Engine was closed only by L2Verifier using FlyDisk.DiskText. DiskText only needs Locale and PhysicalDiskInfo, so it belongs with the disk types. No engine-side type names a FlyDisk type any more, so the edge from the engine back to FlyDisk is gone. Behaviour is the same: only namespaces moved.

## 2. Cyclic Dependency in FlyDisk (FlyDisk): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: FlyDisk' FlyDisk.Localization' FlyDisk.Engine

**Refactorings:** Move Class

- Moved FlyDisk.Engine.LogService to FlyDisk.Models.LogService (file Models/LogService.cs); it only depends on ServiceConstants
- In Locale.cs, replaced using FlyDisk.Engine with using FlyDisk.Models
- Moved DiskText to FlyDisk.Engine.Devices (see smell 1)

**Rationale:** The cycle FlyDisk -> Localization -> Engine -> FlyDisk had two closing edges: Locale -> LogService and L2Verifier -> DiskText. Localization now depends only on Models, which depends on nothing, and no engine component depends on FlyDisk. Both edges are gone. Logging behaviour is unchanged: same class, same file path.

## 3. God Component in FlyDisk (FlyDisk): fixed

**Designite:** The tool detected the smell in this component because the component contains high number of classes. Number of classes in the component are: 35

**Refactorings:** Extract Component; Move Class

- Created FlyDisk.CommonDialogs and moved Dialogs (with its nested ChoiceForm), WarningForm and RiskBypassForm there (folder CommonDialogs/); its only dependencies are Localization and Theming
- Changed the <see cref="DiskText"/> in Dialogs.DiskLine's doc comment to <c>DiskText</c>, so the dialog shell does not depend on the engine
- Moved EmbeddedFont from Form1.cs to Theming/EmbeddedFont.cs; like AppIcon it is an embedded visual resource and needs only LogService from Models
- Moved DiskText to FlyDisk.Engine.Devices (see smell 1)

**Rationale:** By hand count, FlyDisk goes from 35 to 29 types, below the threshold of 30. CommonDialogs is the app's shared dialog shell; with 4 types it is too small for the Feature Concentration and Ambiguous Interface rules. It adds 3 dependencies (FlyDisk -> CommonDialogs, CommonDialogs -> Localization, CommonDialogs -> Theming); the dense-structure budget stays at 22 edges / 9 components = 4.89. Callers only gained using directives.

## 4. Scattered Functionality in FlyDisk (FlyDisk): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Localization' FlyDisk.Models

**Refactorings:** none

- No change aimed at this smell. Moving LogService into Models adds Models to the call sets of UI methods that also call Locale.T

**Rationale:** Localization (Locale.T) is a cross-cutting concern: almost every UI method that builds a message calls it, and many also load or save configuration. Removing the pattern would mean wrapping Locale.T behind a façade in every component, or renaming types to dodge the rule, which would hide the dependency without changing the design. The smell is left, and the {Localization, Models} pattern may now match more methods.

## 5. Scattered Functionality in FlyDisk (FlyDisk): renamed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Localization' FlyDisk.Engine' FlyDisk.Models

**Refactorings:** none

- No change aimed at this smell. After the engine split, the engine calls in these UI methods are spread over Engine, Engine.Devices and Engine.L2

**Rationale:** Same cause as smell 4: methods that localize a message, log, and call an engine service. That is a combination of cross-cutting concerns, not a misplaced responsibility. Splitting the god component changes which component names appear in these call sets but cannot remove the pattern without hiding dependencies. Left unchanged, and the split may create similar instances under the new component names.

## 6. Scattered Functionality in FlyDisk (FlyDisk): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Localization' FlyDisk.Engine

**Refactorings:** none

- No change aimed at this smell

**Rationale:** See smells 4 and 5. UI methods that show a localized message and call one engine operation are normal for this UI layer. There is no behaviour-preserving way to remove the pattern without hiding Locale.T behind a renamed helper or duplicating code. Left unchanged.

## 7. Scattered Functionality in FlyDisk (FlyDisk): renamed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Engine' FlyDisk.Models

**Refactorings:** none

- No change aimed at this smell. LogService and the engine services remain separate concerns, both called from UI methods

**Rationale:** Methods that call an engine service and then persist configuration or log are coordinating two concerns, which is the UI controller's job. Left unchanged; the engine split may spread this pattern over Engine/Devices/L2 combinations.

## 8. Cyclic Dependency in FlyDisk.Engine (FlyDisk): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: FlyDisk.Engine' FlyDisk.Localization

**Refactorings:** Move Class

- Moved LogService from FlyDisk.Engine to FlyDisk.Models; Locale now imports FlyDisk.Models

**Rationale:** Engine -> Localization is natural (localized error messages), but Localization -> Engine existed only because Locale wrote two diagnostic lines through LogService. With LogService in Models, Localization depends only on Models, which depends on nothing, so the cycle is gone.

## 9. God Component in FlyDisk.Engine (FlyDisk): fixed

**Designite:** The tool detected the smell in this component because the component contains high number of classes. Number of classes in the component are: 59

**Refactorings:** Split Component; Move Class

- Created FlyDisk.Engine.Devices: IBlockSource/BlockSourceInfo (moved to Engine/Devices/IBlockSource.cs), PhysicalDiskInfo/PhysicalDiskHandle, SmartCounterSnapshot/SmartCounterReader, RemoteDiskInfo/RemotePeer/RemoteProtocol/RemoteChannel and the remote exceptions, DiskText, VolumeOccupancy (18 types). PhysicalDiskHandle.cs, SmartCounters.cs, RemotePeer.cs and RemoteProtocol.cs got only the namespace change and stay in Engine/
- Created FlyDisk.Engine.L2: SsdCacheService and its nested types, L2LedgerUnusableException, L2CacheInfo, the ledger format types, LedgerCommit (moved to Engine/L2/LedgerCommit.cs), L2Verifier and its result types (21 types). SsdCacheService.cs and L2LedgerFormat.cs got only the namespace change and stay in Engine/
- FlyDisk.Engine keeps CacheService, CachedPhysicalDisk, SystemMemory, TargetService and its result types, and IscsiInitiator, and gains CacheStats (20 types)
- Moved LogService to Models and moved VolumeOccupancy's Win32 volume lookup to HandleScan.VolumeLocator
- Replaced cross-layer crefs with <c> text: PhysicalDiskHandle -> SsdCacheService and L2LedgerUnusableException -> TargetService

**Rationale:** Each new component has one responsibility: block devices, the SSD cache and its ledger, or orchestration and the L1 cache. Dependencies point one way (Engine -> L2 -> Devices -> HandleScan / Localization / Models), with no cycles. By hand count: Engine I ~ 15/24 = 0.63, L2 I ~ 10/17 = 0.59, Devices I ~ 0.2, so no component depends on a less stable one; Engine is only slightly above L2, so if Designite counts a few more or fewer types this could be reported as a new unstable dependency. Each component is a single dependency-connected group, except Devices: VolumeOccupancy forms its own group, so 2 groups / 18 types = 0.11, below 0.2. Some large files kept their folder to avoid rewriting thousands of lines; only the namespace declarations changed.

## 10. Scattered Functionality in FlyDisk.Engine (FlyDisk): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Localization' FlyDisk.Models

**Refactorings:** none

- No change aimed at this smell. Moving LogService into Models means engine methods that log and localize now call both Localization and Models

**Rationale:** Engine methods that build localized error messages and use BlockGeometry or LogService are the core of the engine; Locale.T and the diagnostic log are cross-cutting. Removing the pattern would mean hiding one of these dependencies. Left unchanged; the instance may now cover more methods, and similar instances may appear in Engine.Devices and Engine.L2.

## 11. Unstable Dependency in FlyDisk.Engine (FlyDisk): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): FlyDisk

**Refactorings:** Move Class

- Moved DiskText to FlyDisk.Engine.Devices, so L2Verifier (now in Engine.L2) uses it from a stable component

**Rationale:** The engine-side dependency on FlyDisk (I 0.98) was L2Verifier -> DiskText. No engine-side component depends on FlyDisk any more. DiskText's new component, Devices, has I ~ 0.2, lower than its dependents Engine.L2 (~0.59), Engine (~0.63) and FlyDisk.

## 12. Ambiguous Interface in FlyDisk.Engine.HandleScan (FlyDisk): fixed

**Designite:** The tool detected the smell in this component because the component provides only a single' general entry-point via the following class: HandleInfoRetriever

**Refactorings:** Extract Class; Move Method

- Extracted the Win32 volume lookup (FindFirstVolume/QueryDosDevice/IOCTL_VOLUME_GET_VOLUME_DISK_EXTENTS, the display-root lookup, SafeFindVolumeHandle and the VolumePrefix record) from VolumeOccupancy into the new class FlyDisk.Engine.HandleScan.VolumeLocator, with the public method GetVolumePrefixes(diskNumber, out int? enumerateError, out string trace)
- Reduced VolumeOccupancy (now in Engine.Devices) to the composition: locate volumes, log the trace and translate the failure into the same localized message, then call HandleInfoRetriever.FindOccupants

**Rationale:** HandleScan exposed a single public method, FindOccupants. It now has two explicit operations: map a disk to its volume device prefixes, and find the processes holding handles on those prefixes. The volume code is pure Win32 and works with the same \Device\HarddiskVolumeN names as the rest of HandleScan. HandleScan still has no outgoing dependencies: the localization and logging stay in VolumeOccupancy. Messages are the same; the Win32 error code is now read once instead of twice.

## 13. Unstable Dependency in FlyDisk.Localization (FlyDisk): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): FlyDisk.Engine

**Refactorings:** Move Class

- Moved LogService to FlyDisk.Models

**Rationale:** Localization (I 0.04) depended on Engine (I 0.35) only for LogService. It now depends only on Models (I 0), which is more stable.

## 14. Feature Concentration in FlyDisk.Models (FlyDisk): fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [L2DiskSnapshot' AppState' L2DiskConfig' DiskConfig' StateService' BlockGeometry' ServiceConstants' ConfigService]' [CacheStats]. LCC (Lack of Component Cohesion) = 0'22

**Refactorings:** Move Class

- Moved CacheStats (and its ReadOutcomeWindow record) from FlyDisk.Models to FlyDisk.Engine (file Engine/CacheStats.cs), where CacheService.FillSnapshot and TargetService.CreateSnapshot produce it
- Moved LogService into Models; it uses ServiceConstants, so it joins the existing group

**Rationale:** CacheStats was the only type in Models that no other Models type used or depended on: it is the engine's statistics snapshot, not configuration or state. In Engine it is connected to CacheService. Models now has 9 types in one group (LCC 0). UI callers already import FlyDisk.Engine.

## 15. Cyclic Dependency in FlyDisk.Theming (FlyDisk): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: FlyDisk.Theming' FlyDisk.Engine' FlyDisk

**Refactorings:** Move Class

- Moved LogService to FlyDisk.Models; ShortcutIcon no longer imports FlyDisk.Engine
- Moved DiskText to Engine.Devices (removes Engine -> FlyDisk)
- Moved EmbeddedFont into Theming with its <see cref="Form1"/> changed to <c>Form1</c>, so Theming does not depend on FlyDisk

**Rationale:** The cycle Theming -> Engine -> FlyDisk -> Theming was closed by ShortcutIcon -> LogService and L2Verifier -> DiskText. Both edges are gone. Theming now depends only on Models.

## 16. Unstable Dependency in FlyDisk.Theming (FlyDisk): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): FlyDisk.Engine

**Refactorings:** Move Class

- Moved LogService to FlyDisk.Models

**Rationale:** Theming (I 0.12) depended on Engine (I 0.35) only through ShortcutIcon's logging. It now depends only on Models (I 0).

## New smells

- Scattered Functionality in FlyDisk.Engine (FlyDisk): The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Engine.Devices' FlyDisk.Models
- Scattered Functionality in FlyDisk.Engine (FlyDisk): The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Localization' FlyDisk.Engine.Devices' FlyDisk.Models
- Scattered Functionality in FlyDisk.Engine.Devices (FlyDisk): The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Localization' FlyDisk.Models
- Scattered Functionality in FlyDisk.Engine.L2 (FlyDisk): The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Models' FlyDisk.Localization
- Scattered Functionality in FlyDisk (FlyDisk): The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.CommonDialogs' FlyDisk.Localization' FlyDisk.Engine.Devices' FlyDisk.Engine.L2' FlyDisk.Models
- Scattered Functionality in FlyDisk (FlyDisk): The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.CommonDialogs' FlyDisk.Localization' FlyDisk.Engine.Devices' FlyDisk.Engine
- Scattered Functionality in FlyDisk (FlyDisk): The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Engine.Devices' FlyDisk.CommonDialogs' FlyDisk.Localization
- Scattered Functionality in FlyDisk (FlyDisk): The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.CommonDialogs' FlyDisk.Localization
- Scattered Functionality in FlyDisk (FlyDisk): The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Engine.Devices' FlyDisk.Localization
- Scattered Functionality in FlyDisk (FlyDisk): The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Engine.Devices' FlyDisk.CommonDialogs' FlyDisk.Localization' FlyDisk.Models
- Scattered Functionality in FlyDisk (FlyDisk): The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Models' FlyDisk.Engine.L2' FlyDisk.Localization' FlyDisk.CommonDialogs
- Scattered Functionality in FlyDisk (FlyDisk): The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Engine.L2' FlyDisk.CommonDialogs' FlyDisk.Localization
- Scattered Functionality in FlyDisk (FlyDisk): The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Localization' FlyDisk.Engine.L2
