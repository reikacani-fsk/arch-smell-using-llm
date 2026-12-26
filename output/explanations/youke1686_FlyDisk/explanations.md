# How the architectural smells of youke1686/FlyDisk emerged

## 1. Cyclic Dependency in FlyDisk (FlyDisk)

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: FlyDisk' FlyDisk.Engine

**Classes:** FlyDisk.Dialogs; FlyDisk.DiskText; FlyDisk.Form1; FlyDisk.OccupancyQuery; FlyDisk.Engine.CachedPhysicalDisk; FlyDisk.Engine.CacheService; FlyDisk.Engine.VolumeOccupancy; FlyDisk.Engine.L2Verifier

_No explanation: nothing submitted after 60 steps_

## 2. Cyclic Dependency in FlyDisk (FlyDisk)

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: FlyDisk' FlyDisk.Localization' FlyDisk.Engine

**Classes:** FlyDisk.Dialogs; FlyDisk.DiskText; FlyDisk.Form1; FlyDisk.OccupancyQuery; FlyDisk.Localization.Locale; FlyDisk.Engine.CachedPhysicalDisk; FlyDisk.Engine.CacheService; FlyDisk.Engine.VolumeOccupancy; FlyDisk.Engine.L2Verifier

_No explanation: nothing submitted after 60 steps_

## 3. God Component in FlyDisk (FlyDisk)

**Designite:** The tool detected the smell in this component because the component contains high number of classes. Number of classes in the component are: 35

**Classes:** FlyDisk.Dialogs; FlyDisk.ChoiceForm; FlyDisk.DiskText; FlyDisk.Form1; FlyDisk.Session; FlyDisk.StartFailKind; FlyDisk.VolumeBudget; FlyDisk.EmbeddedFont; FlyDisk.HelpDocument; FlyDisk.Inspector; FlyDisk.SpeedState; FlyDisk.DiskItem; FlyDisk.StatText; FlyDisk.BriefView; FlyDisk.SpeedTile; FlyDisk.L2Manage; FlyDisk.L2ManageForm; FlyDisk.Row; FlyDisk.DiskChoice; FlyDisk.RowView; FlyDisk.L2VerifyForm; FlyDisk.OccupancyGateResult; FlyDisk.OccupancyQuery; FlyDisk.OccupancyProgressForm; FlyDisk.OccupancyResultForm; FlyDisk.PickerForm; FlyDisk.Entry; FlyDisk.PARAFORMAT2; FlyDisk.Program; FlyDisk.RemoteForm; FlyDisk.RiskBypassForm; FlyDisk.Settings; FlyDisk.UpdateService; FlyDisk.WarningForm; FlyDisk.ApplicationConfiguration

_No explanation: nothing submitted after 60 steps_

## 4. Scattered Functionality in FlyDisk (FlyDisk)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Localization' FlyDisk.Models

**Classes:** FlyDisk.Localization.Locale; FlyDisk.Models.ConfigService; FlyDisk.Localization.LocalizationManager; FlyDisk.Models.DiskConfig; FlyDisk.Models.L2DiskConfig; FlyDisk.Models.StateService

_No explanation: nothing submitted after 60 steps_

## 5. Scattered Functionality in FlyDisk (FlyDisk)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Localization' FlyDisk.Engine' FlyDisk.Models

**Classes:** FlyDisk.Localization.Locale; FlyDisk.Engine.PhysicalDiskHandle; FlyDisk.Engine.SsdCacheService; FlyDisk.Engine.L2Verifier; FlyDisk.Models.DiskConfig; FlyDisk.Models.StateService; FlyDisk.Models.L2DiskConfig; FlyDisk.Models.BlockGeometry; FlyDisk.Engine.LogService; FlyDisk.Models.ServiceConstants

_No explanation: nothing submitted after 60 steps_

## 6. Scattered Functionality in FlyDisk (FlyDisk)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Localization' FlyDisk.Engine

**Classes:** FlyDisk.Localization.Locale; FlyDisk.Engine.PhysicalDiskHandle; FlyDisk.Engine.TargetService; FlyDisk.Engine.RemotePeer; FlyDisk.Engine.SsdCacheService; FlyDisk.Engine.BlockSourceInfo; FlyDisk.Engine.LogService; FlyDisk.Engine.SystemMemory; FlyDisk.Engine.L2Verifier

_No explanation: nothing submitted after 60 steps_

## 7. Scattered Functionality in FlyDisk (FlyDisk)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Engine' FlyDisk.Models

**Classes:** FlyDisk.Engine.PhysicalDiskHandle; FlyDisk.Models.L2DiskConfig; FlyDisk.Engine.BlockSourceInfo; FlyDisk.Engine.SsdCacheService; FlyDisk.Models.ConfigService; FlyDisk.Engine.LogService; FlyDisk.Models.StateService; FlyDisk.Engine.SystemMemory; FlyDisk.Models.BlockGeometry

_No explanation: nothing submitted after 60 steps_

## 8. Cyclic Dependency in FlyDisk.Engine (FlyDisk)

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: FlyDisk.Engine' FlyDisk.Localization

**Classes:** FlyDisk.Engine.CachedPhysicalDisk; FlyDisk.Engine.CacheService; FlyDisk.Engine.VolumeOccupancy; FlyDisk.Engine.L2Verifier; FlyDisk.Localization.Locale

_No explanation: nothing submitted after 60 steps_

## 9. God Component in FlyDisk.Engine (FlyDisk)

**Designite:** The tool detected the smell in this component because the component contains high number of classes. Number of classes in the component are: 59

**Classes:** FlyDisk.Engine.CachedPhysicalDisk; FlyDisk.Engine.CacheService; FlyDisk.Engine.Slab; FlyDisk.Engine.SlotRef; FlyDisk.Engine.CacheNode; FlyDisk.Engine.IBlockSource; FlyDisk.Engine.BlockSourceInfo; FlyDisk.Engine.IscsiInitiator; FlyDisk.Engine.ISCSI_TARGET_PORTALW; FlyDisk.Engine.ISCSI_LOGIN_OPTIONS; FlyDisk.Engine.ISCSI_UNIQUE_SESSION_ID; FlyDisk.Engine.ISCSI_SESSION_INFOW; FlyDisk.Engine.L2LedgerState; FlyDisk.Engine.L2LedgerStatus; FlyDisk.Engine.L2SourceFlags; FlyDisk.Engine.L2SourceState; FlyDisk.Engine.L2IndexHeader; FlyDisk.Engine.L2ContainerHeader; FlyDisk.Engine.L2LedgerFormat; FlyDisk.Engine.L2LedgerProbe; FlyDisk.Engine.LedgerCommit; FlyDisk.Engine.LogService; FlyDisk.Engine.PhysicalDiskInfo; FlyDisk.Engine.PhysicalDiskHandle; FlyDisk.Engine.DEVICE_SEEK_PENALTY_DESCRIPTOR; FlyDisk.Engine.STORAGE_HOTPLUG_INFO; FlyDisk.Engine.RemoteDiskInfo; FlyDisk.Engine.RemoteLinkException; FlyDisk.Engine.RemoteDeviceChangedException; FlyDisk.Engine.RemotePeer; FlyDisk.Engine.RemoteProtocol; FlyDisk.Engine.RemoteChannel; FlyDisk.Engine.SmartCounterSnapshot; FlyDisk.Engine.SmartCounterReader; FlyDisk.Engine.ATA_PASS_THROUGH_EX; FlyDisk.Engine.SCSI_PASS_THROUGH_DIRECT; FlyDisk.Engine.SsdCacheService; FlyDisk.Engine.HashingStream; FlyDisk.Engine.LUID; FlyDisk.Engine.LUID_AND_ATTRIBUTES; FlyDisk.Engine.TOKEN_PRIVILEGES; FlyDisk.Engine.L2LedgerUnusableException; FlyDisk.Engine.L2CacheInfo; FlyDisk.Engine.MemoryStatus; FlyDisk.Engine.SystemMemory; FlyDisk.Engine.MEMORYSTATUSEX; FlyDisk.Engine.TargetService; FlyDisk.Engine.IscsiCloneCheckException; FlyDisk.Engine.IscsiAutoLoginException; FlyDisk.Engine.EngineOutcome; FlyDisk.Engine.EngineResult; FlyDisk.Engine.StopFailureKind; FlyDisk.Engine.VolumeOccupancy; FlyDisk.Engine.SafeFindVolumeHandle; FlyDisk.Engine.L2VerifyPhase; FlyDisk.Engine.L2VerifyProgress; FlyDisk.Engine.L2VerifyResult; FlyDisk.Engine.L2RepairResult; FlyDisk.Engine.L2Verifier

_No explanation: nothing submitted after 60 steps_

## 10. Scattered Functionality in FlyDisk.Engine (FlyDisk)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Localization' FlyDisk.Models

**Classes:** FlyDisk.Localization.Locale; FlyDisk.Models.BlockGeometry

_No explanation: nothing submitted after 60 steps_

## 11. Unstable Dependency in FlyDisk.Engine (FlyDisk)

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): FlyDisk

**Classes:** FlyDisk.Engine.DiskText

_No explanation: nothing submitted after 60 steps_

## 12. Ambiguous Interface in FlyDisk.Engine.HandleScan (FlyDisk)

**Designite:** The tool detected the smell in this component because the component provides only a single' general entry-point via the following class: HandleInfoRetriever

**Classes:** FlyDisk.Engine.HandleScan.HandleInfoRetriever

_No explanation: nothing submitted after 60 steps_

## 13. Unstable Dependency in FlyDisk.Localization (FlyDisk)

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): FlyDisk.Engine

**Classes:** FlyDisk.Localization.LogService

_No explanation: nothing submitted after 60 steps_

## 14. Feature Concentration in FlyDisk.Models (FlyDisk)

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [L2DiskSnapshot' AppState' L2DiskConfig' DiskConfig' StateService' BlockGeometry' ServiceConstants' ConfigService]' [CacheStats]. LCC (Lack of Component Cohesion) = 0'22

**Classes:** FlyDisk.Models.L2DiskSnapshot; FlyDisk.Models.AppState; FlyDisk.Models.BlockGeometry; FlyDisk.Models.CacheStats; FlyDisk.Models.ConfigService; FlyDisk.Models.L2DiskConfig; FlyDisk.Models.DiskConfig; FlyDisk.Models.ServiceConstants; FlyDisk.Models.StateService

_No explanation: nothing submitted after 60 steps_

## 15. Cyclic Dependency in FlyDisk.Theming (FlyDisk)

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: FlyDisk.Theming' FlyDisk.Engine' FlyDisk

**Classes:** FlyDisk.Theming.ShortcutIcon; FlyDisk.Engine.CachedPhysicalDisk; FlyDisk.Engine.CacheService; FlyDisk.Engine.VolumeOccupancy; FlyDisk.Engine.L2Verifier; FlyDisk.Dialogs; FlyDisk.DiskText; FlyDisk.Form1; FlyDisk.OccupancyQuery

_No explanation: nothing submitted after 60 steps_

## 16. Unstable Dependency in FlyDisk.Theming (FlyDisk)

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): FlyDisk.Engine

**Classes:** FlyDisk.Theming.LogService

_No explanation: nothing submitted after 60 steps_
