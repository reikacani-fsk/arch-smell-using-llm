# How the architectural smells of youke1686/FlyDisk emerged

## 1. Cyclic Dependency in FlyDisk (FlyDisk)

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: FlyDisk' FlyDisk.Engine

**Classes:** FlyDisk.Dialogs; FlyDisk.DiskText; FlyDisk.Form1; FlyDisk.OccupancyQuery; FlyDisk.Engine.CachedPhysicalDisk; FlyDisk.Engine.CacheService; FlyDisk.Engine.VolumeOccupancy; FlyDisk.Engine.L2Verifier

**Emerged in:** 0dcc0bb9a0

**How:** Commit 0dcc0bb9a0 added the FlyDisk.DiskText helper and changed L2Verifier's error messages (FlyDisk.Engine part of L2Verify.cs) to call DiskText.Full(info). This created the first Engine → FlyDisk dependency, which closed a cycle with the FlyDisk → Engine dependency that had existed since the first commit.

**Timeline:**

- `c441619206`: Initial import. The UI (Form1, L2VerifyForm, Settings, ...) depends heavily on FlyDisk.Engine (TargetService, PhysicalDiskHandle, L2Verifier). Engine does not use any FlyDisk-namespace type, so there is no cycle yet.
- `09d9da64a6`: Adds Dialogs and Occupancy.cs (OccupancyQuery), which use Engine, and Engine.VolumeOccupancy. These are later participants of the cycle.
- `0dcc0bb9a0`: Adds DiskText.cs in namespace FlyDisk. L2Verifier (namespace FlyDisk.Engine) now calls DiskText.Full in four exception messages. The Engine → FlyDisk edge closes the cycle.

## 2. Cyclic Dependency in FlyDisk (FlyDisk)

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: FlyDisk' FlyDisk.Localization' FlyDisk.Engine

**Classes:** FlyDisk.Dialogs; FlyDisk.DiskText; FlyDisk.Form1; FlyDisk.OccupancyQuery; FlyDisk.Localization.Locale; FlyDisk.Engine.CachedPhysicalDisk; FlyDisk.Engine.CacheService; FlyDisk.Engine.VolumeOccupancy; FlyDisk.Engine.L2Verifier

**Emerged in:** 0dcc0bb9a0

**How:** FlyDisk → Localization (Locale.T everywhere) and Localization → Engine (Locale calls LogService.DebugFile) both existed from the first commit. The cycle closed in 0dcc0bb9a0, when L2Verifier in FlyDisk.Engine started calling FlyDisk.DiskText.Full.

**Timeline:**

- `c441619206`: Initial import. The UI uses Locale. Locale.cs has 'using FlyDisk.Engine' and calls LogService.DebugFile when language resources fail to load. Engine does not depend on FlyDisk yet.
- `09d9da64a6`: Adds Dialogs, OccupancyQuery and Engine.VolumeOccupancy, which uses Locale. These are later participants.
- `0dcc0bb9a0`: Adds DiskText and makes L2Verifier (Engine) call DiskText.Full. The Engine → FlyDisk edge completes FlyDisk → Localization → Engine → FlyDisk.

## 3. God Component in FlyDisk (FlyDisk)

**Designite:** The tool detected the smell in this component because the component contains high number of classes. Number of classes in the component are: 35

**Classes:** FlyDisk.Dialogs; FlyDisk.ChoiceForm; FlyDisk.DiskText; FlyDisk.Form1; FlyDisk.Session; FlyDisk.StartFailKind; FlyDisk.VolumeBudget; FlyDisk.EmbeddedFont; FlyDisk.HelpDocument; FlyDisk.Inspector; FlyDisk.SpeedState; FlyDisk.DiskItem; FlyDisk.StatText; FlyDisk.BriefView; FlyDisk.SpeedTile; FlyDisk.L2Manage; FlyDisk.L2ManageForm; FlyDisk.Row; FlyDisk.DiskChoice; FlyDisk.RowView; FlyDisk.L2VerifyForm; FlyDisk.OccupancyGateResult; FlyDisk.OccupancyQuery; FlyDisk.OccupancyProgressForm; FlyDisk.OccupancyResultForm; FlyDisk.PickerForm; FlyDisk.Entry; FlyDisk.PARAFORMAT2; FlyDisk.Program; FlyDisk.RemoteForm; FlyDisk.RiskBypassForm; FlyDisk.Settings; FlyDisk.UpdateService; FlyDisk.WarningForm; FlyDisk.ApplicationConfiguration

**Emerged in:** 09d9da64a6

**How:** The 'Integrate the Handle2 project and add a force-stop feature' commit added Dialogs.cs (Dialogs, ChoiceForm) and Occupancy.cs (OccupancyQuery, OccupancyProgressForm, OccupancyResultForm). These five types took the FlyDisk namespace from about 27 types (26 plus ApplicationConfiguration) at the parent to 32, past the 30-type threshold.

**Timeline:**

- `c441619206`: Initial import with about 14 UI types in FlyDisk (Form1, EmbeddedFont, HelpDocument, Inspector, StatText, BriefView, SpeedTile, L2VerifyForm, Program, RemoteForm, SelectDiskForm/Entry, Settings, ApplicationConfiguration).
- `3f14eb311d`: Adds UpdateService.
- `17a0006766`: Adds L2Manage.cs (L2Manage, L2ManageForm, ...) and PickerForm.cs.
- `6a02353c90`: Adds WarningForm. By 321a7c56a9 the component has 26 types plus ApplicationConfiguration, still below 30.
- `09d9da64a6`: Adds Dialogs/ChoiceForm and OccupancyQuery/OccupancyProgressForm/OccupancyResultForm, crossing 30 types.
- `0dcc0bb9a0`: Adds DiskText.
- `ff9c57ff61`: Adds OccupancyGateResult (Occupancy.cs) and RiskBypassForm, reaching 35 types.

## 4. Scattered Functionality in FlyDisk (FlyDisk)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Localization' FlyDisk.Models

**Classes:** FlyDisk.Localization.Locale; FlyDisk.Models.ConfigService; FlyDisk.Localization.LocalizationManager; FlyDisk.Models.DiskConfig; FlyDisk.Models.L2DiskConfig; FlyDisk.Models.StateService

**Emerged in:** c441619206

**How:** The smell was already present in the initial import. Form1.SwitchLanguage calls Locale.SetLanguage, ConfigService.Save and LocalizationManager.ApplyAll, and the settings menu handler calls ConfigService.Save and Locale.T. So at least two FlyDisk methods call exactly the Localization and Models components.

**Timeline:**

- `c441619206`: Initial import: SwitchLanguage and 设置ToolStripMenuItem_Click in Form1 each call only Localization and Models methods.
- `ff9c57ff61`: Adds StateService (Models), which is now called together with ConfigService and Locale in Form1/Program methods, widening the scattered concern.

## 5. Scattered Functionality in FlyDisk (FlyDisk)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Localization' FlyDisk.Engine' FlyDisk.Models

**Classes:** FlyDisk.Localization.Locale; FlyDisk.Engine.PhysicalDiskHandle; FlyDisk.Engine.SsdCacheService; FlyDisk.Engine.L2Verifier; FlyDisk.Models.DiskConfig; FlyDisk.Models.StateService; FlyDisk.Models.L2DiskConfig; FlyDisk.Models.BlockGeometry; FlyDisk.Engine.LogService; FlyDisk.Models.ServiceConstants

**Emerged in:** 17a0006766

**How:** 17a0006766 added ServiceConstants.FormatBytes (Models) and used it in the new Form1.ConfirmCapacityChange, which also calls SsdCacheService (Engine) and Locale. That made a second FlyDisk method, next to StartTarget, that calls exactly Localization, Engine and Models. At the parent, Models only offered ConfigService.Load/Save, and only StartTarget used all three components.

**Timeline:**

- `c441619206`: Form1.StartTarget calls PhysicalDiskHandle, Locale.T and ConfigService.Save. It is the only method calling this exact set.
- `17a0006766`: Adds ServiceConstants.FormatBytes. ConfirmCapacityChange calls SsdCacheService.*, FormatBytes and Locale.T, giving the second qualifying method.
- `989fe301ff`: Adds BlockGeometry. Form1 start-up checks (e.g. ValidateL2SpaceForStartCore) combine BlockGeometry, SsdCacheService and Locale.
- `ff9c57ff61`: Adds StateService, which is called from further Form1 methods together with Engine and Locale calls.

## 6. Scattered Functionality in FlyDisk (FlyDisk)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Localization' FlyDisk.Engine

**Classes:** FlyDisk.Localization.Locale; FlyDisk.Engine.PhysicalDiskHandle; FlyDisk.Engine.TargetService; FlyDisk.Engine.RemotePeer; FlyDisk.Engine.SsdCacheService; FlyDisk.Engine.BlockSourceInfo; FlyDisk.Engine.LogService; FlyDisk.Engine.SystemMemory; FlyDisk.Engine.L2Verifier

**Emerged in:** c441619206

**How:** The smell was already present in the initial import. Form1 menu handlers such as 重新联机源盘ToolStripMenuItem_Click (PhysicalDiskHandle.Enumerate, TargetService.TryReonlineDisk, Locale.T) and 校验L2ToolStripMenuItem_Click (PhysicalDiskHandle, L2Verifier, Locale.T) call only Engine and Localization methods.

**Timeline:**

- `c441619206`: Initial import: several Form1 methods call exactly Engine and Localization methods.

## 7. Scattered Functionality in FlyDisk (FlyDisk)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Engine' FlyDisk.Models

**Classes:** FlyDisk.Engine.PhysicalDiskHandle; FlyDisk.Models.L2DiskConfig; FlyDisk.Engine.BlockSourceInfo; FlyDisk.Engine.SsdCacheService; FlyDisk.Models.ConfigService; FlyDisk.Engine.LogService; FlyDisk.Models.StateService; FlyDisk.Engine.SystemMemory; FlyDisk.Models.BlockGeometry

**Emerged in:** ff9c57ff61

**How:** ff9c57ff61 introduced StateService and the Form1.SaveConfigAndStateQuietly helper, which calls ConfigService.Save, StateService.CaptureSnapshots/Save and LogService.DebugFile. Together with L2ManageForm.ApplyAutoSectors, which calls SystemMemory.TryRead and BlockGeometry.SuggestSectors, this gave two FlyDisk methods calling exactly Engine and Models. At the parent, ApplyAutoSectors was the only such method.

**Timeline:**

- `989fe301ff`: Adds Models.BlockGeometry. L2ManageForm.ApplyAutoSectors calls Engine.SystemMemory.TryRead and BlockGeometry.SuggestSectors: the first method with this exact call set.
- `ff9c57ff61`: Adds StateService and SaveConfigAndStateQuietly (ConfigService + StateService + LogService), the second qualifying method.

## 8. Cyclic Dependency in FlyDisk.Engine (FlyDisk)

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: FlyDisk.Engine' FlyDisk.Localization

**Classes:** FlyDisk.Engine.CachedPhysicalDisk; FlyDisk.Engine.CacheService; FlyDisk.Engine.VolumeOccupancy; FlyDisk.Engine.L2Verifier; FlyDisk.Localization.Locale

**Emerged in:** c441619206

**How:** The cycle was already present in the initial import. Engine classes (CachedPhysicalDisk, PhysicalDiskHandle, RemotePeer, SsdCacheService, TargetService, ...) call Locale.T for user-visible messages, and Localization.Locale calls Engine.LogService.DebugFile.

**Timeline:**

- `c441619206`: Initial import: Engine → Localization (Locale.T) and Localization → Engine (Locale uses LogService).
- `09d9da64a6`: Adds Engine.VolumeOccupancy, which also uses Locale.T, adding another participant.

## 9. God Component in FlyDisk.Engine (FlyDisk)

**Designite:** The tool detected the smell in this component because the component contains high number of classes. Number of classes in the component are: 59

**Classes:** FlyDisk.Engine.CachedPhysicalDisk; FlyDisk.Engine.CacheService; FlyDisk.Engine.Slab; FlyDisk.Engine.SlotRef; FlyDisk.Engine.CacheNode; FlyDisk.Engine.IBlockSource; FlyDisk.Engine.BlockSourceInfo; FlyDisk.Engine.IscsiInitiator; FlyDisk.Engine.ISCSI_TARGET_PORTALW; FlyDisk.Engine.ISCSI_LOGIN_OPTIONS; FlyDisk.Engine.ISCSI_UNIQUE_SESSION_ID; FlyDisk.Engine.ISCSI_SESSION_INFOW; FlyDisk.Engine.L2LedgerState; FlyDisk.Engine.L2LedgerStatus; FlyDisk.Engine.L2SourceFlags; FlyDisk.Engine.L2SourceState; FlyDisk.Engine.L2IndexHeader; FlyDisk.Engine.L2ContainerHeader; FlyDisk.Engine.L2LedgerFormat; FlyDisk.Engine.L2LedgerProbe; FlyDisk.Engine.LedgerCommit; FlyDisk.Engine.LogService; FlyDisk.Engine.PhysicalDiskInfo; FlyDisk.Engine.PhysicalDiskHandle; FlyDisk.Engine.DEVICE_SEEK_PENALTY_DESCRIPTOR; FlyDisk.Engine.STORAGE_HOTPLUG_INFO; FlyDisk.Engine.RemoteDiskInfo; FlyDisk.Engine.RemoteLinkException; FlyDisk.Engine.RemoteDeviceChangedException; FlyDisk.Engine.RemotePeer; FlyDisk.Engine.RemoteProtocol; FlyDisk.Engine.RemoteChannel; FlyDisk.Engine.SmartCounterSnapshot; FlyDisk.Engine.SmartCounterReader; FlyDisk.Engine.ATA_PASS_THROUGH_EX; FlyDisk.Engine.SCSI_PASS_THROUGH_DIRECT; FlyDisk.Engine.SsdCacheService; FlyDisk.Engine.HashingStream; FlyDisk.Engine.LUID; FlyDisk.Engine.LUID_AND_ATTRIBUTES; FlyDisk.Engine.TOKEN_PRIVILEGES; FlyDisk.Engine.L2LedgerUnusableException; FlyDisk.Engine.L2CacheInfo; FlyDisk.Engine.MemoryStatus; FlyDisk.Engine.SystemMemory; FlyDisk.Engine.MEMORYSTATUSEX; FlyDisk.Engine.TargetService; FlyDisk.Engine.IscsiCloneCheckException; FlyDisk.Engine.IscsiAutoLoginException; FlyDisk.Engine.EngineOutcome; FlyDisk.Engine.EngineResult; FlyDisk.Engine.StopFailureKind; FlyDisk.Engine.VolumeOccupancy; FlyDisk.Engine.SafeFindVolumeHandle; FlyDisk.Engine.L2VerifyPhase; FlyDisk.Engine.L2VerifyProgress; FlyDisk.Engine.L2VerifyResult; FlyDisk.Engine.L2RepairResult; FlyDisk.Engine.L2Verifier

**Emerged in:** c441619206

**How:** The smell was already present in the initial import. The FlyDisk.Engine namespace, together with the L2Verifier types in L2Verify.cs and the nested interop structs, already held about 33 distinct types, above the 30-type threshold. Later commits only added more types.

**Timeline:**

- `c441619206`: Initial import: CacheService, CachedPhysicalDisk, IscsiInitiator plus four ISCSI structs, PhysicalDiskHandle, RemotePeer, RemoteProtocol, SsdCacheService, SystemMemory, TargetService and the L2Verify* types, about 33 types.
- `09d9da64a6`: Adds VolumeOccupancy (with SafeFindVolumeHandle) and LedgerCommit to the Engine namespace.
- `ff9c57ff61`: Adds L2LedgerFormat.cs and SmartCounters.cs (ledger headers, SMART reader, ATA/SCSI pass-through structs), bringing the count to 59.

## 10. Scattered Functionality in FlyDisk.Engine (FlyDisk)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Localization' FlyDisk.Models

**Classes:** FlyDisk.Localization.Locale; FlyDisk.Models.BlockGeometry

**Emerged in:** 989fe301ff

**How:** 989fe301ff introduced Models.BlockGeometry, and Engine methods started calling its static methods together with Locale.T: TargetService.Validate (BlockGeometry.ForDisk), TargetService.RunWithSource (BlockGeometry.Minimal) and L2Verifier. Before this, no Engine method called any Models method, so the {Localization, Models} call set did not exist.

**Timeline:**

- `c441619206`: Engine methods call Locale.T but no Models methods.
- `989fe301ff`: Adds BlockGeometry. Validate and RunWithSource in TargetService, and L2Verifier, each call BlockGeometry methods plus Locale.T.

## 11. Unstable Dependency in FlyDisk.Engine (FlyDisk)

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): FlyDisk

**Classes:** FlyDisk.Engine.DiskText

**Emerged in:** 0dcc0bb9a0

**How:** 0dcc0bb9a0 made L2Verifier (FlyDisk.Engine) call FlyDisk.DiskText.Full, the first dependency from Engine on the FlyDisk UI namespace. FlyDisk is far less stable: almost all of its types depend outward and only DiskText is used from outside.

**Timeline:**

- `0dcc0bb9a0`: Adds DiskText in namespace FlyDisk and uses it in L2Verifier's messages.

## 12. Ambiguous Interface in FlyDisk.Engine.HandleScan (FlyDisk)

**Designite:** The tool detected the smell in this component because the component provides only a single' general entry-point via the following class: HandleInfoRetriever

**Classes:** FlyDisk.Engine.HandleScan.HandleInfoRetriever

**Emerged in:** 09d9da64a6

**How:** The Handle2 integration commit added the FlyDisk.Engine.HandleScan namespace (HandleInfoRetriever, OccupantInfo, OccupancyScanResult, NtDll with its structs and enums, ProcessUtils, WinApi). Of its many types, only one method, HandleInfoRetriever.FindOccupants, is declared public. The files have not changed since.

**Timeline:**

- `09d9da64a6`: Adds HandleScan/HandleInfoRetriever.cs, NtDll.cs, ProcessUtils.cs and WinApi.cs, with FindOccupants as the only public method.

## 13. Unstable Dependency in FlyDisk.Localization (FlyDisk)

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): FlyDisk.Engine

**Classes:** FlyDisk.Localization.LogService

**Emerged in:** c441619206

**How:** The smell was already present in the initial import. Localization.Locale calls Engine.LogService. Localization is used by almost every class and depends only on LogService, so it is very stable, while Engine depends on Localization and Models and is less stable.

**Timeline:**

- `c441619206`: Initial import: Locale.cs has 'using FlyDisk.Engine' and calls LogService.DebugFile. Locale.cs has not changed since.

## 14. Feature Concentration in FlyDisk.Models (FlyDisk)

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [L2DiskSnapshot' AppState' L2DiskConfig' DiskConfig' StateService' BlockGeometry' ServiceConstants' ConfigService]' [CacheStats]. LCC (Lack of Component Cohesion) = 0'22

**Classes:** FlyDisk.Models.L2DiskSnapshot; FlyDisk.Models.AppState; FlyDisk.Models.BlockGeometry; FlyDisk.Models.CacheStats; FlyDisk.Models.ConfigService; FlyDisk.Models.L2DiskConfig; FlyDisk.Models.DiskConfig; FlyDisk.Models.ServiceConstants; FlyDisk.Models.StateService

**Emerged in:** 989fe301ff

**How:** 989fe301ff added BlockGeometry, which took FlyDisk.Models from 5 types to 6 and so over the more-than-5 threshold. CacheStats is used by no other Models type and uses none, so it stays a separate group (LCC = 2/6 ≥ 0.2).

**Timeline:**

- `c441619206`: Initial import: CacheStats, ConfigService, DiskConfig, ServiceConstants (4 types).
- `007bebebed`: Adds L2DiskConfig (5 types, still not above 5).
- `989fe301ff`: Adds BlockGeometry, which is connected to ServiceConstants/DiskConfig/L2DiskConfig while CacheStats stays isolated. The smell emerges.
- `ff9c57ff61`: Adds AppState, L2DiskSnapshot and StateService (9 types, LCC 0.22).

## 15. Cyclic Dependency in FlyDisk.Theming (FlyDisk)

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: FlyDisk.Theming' FlyDisk.Engine' FlyDisk

**Classes:** FlyDisk.Theming.ShortcutIcon; FlyDisk.Engine.CachedPhysicalDisk; FlyDisk.Engine.CacheService; FlyDisk.Engine.VolumeOccupancy; FlyDisk.Engine.L2Verifier; FlyDisk.Dialogs; FlyDisk.DiskText; FlyDisk.Form1; FlyDisk.OccupancyQuery

**Emerged in:** 0dcc0bb9a0

**How:** Theming → Engine (ShortcutIcon calls LogService) and FlyDisk → Theming (forms derive from ThemedForm and use ThemeManager) existed from the start. The cycle closed in 0dcc0bb9a0, when L2Verifier in Engine began calling FlyDisk.DiskText.

**Timeline:**

- `c441619206`: Initial import: ShortcutIcon uses LogService. The UI uses ThemedForm/ThemeManager and Engine.
- `09d9da64a6`: Adds Dialogs/OccupancyQuery (Theming- and Engine-using UI) and VolumeOccupancy, later participants.
- `0dcc0bb9a0`: The Engine → FlyDisk edge (L2Verifier → DiskText) completes Theming → Engine → FlyDisk → Theming.

## 16. Unstable Dependency in FlyDisk.Theming (FlyDisk)

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): FlyDisk.Engine

**Classes:** FlyDisk.Theming.LogService

**Emerged in:** c441619206

**How:** The smell was already present in the initial import. Theming.ShortcutIcon calls Engine.LogService.DebugFile. Theming is used by nearly every form and depends outward only through ShortcutIcon, so it is more stable than Engine. ShortcutIcon's dependencies never changed.

**Timeline:**

- `c441619206`: Initial import: ShortcutIcon ('using FlyDisk.Engine') logs through LogService.
