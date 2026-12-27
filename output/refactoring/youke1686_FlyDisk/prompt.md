<smells>
<smell id="1">
Smell: Cyclic Dependency
Project: FlyDisk
Component: FlyDisk
Designite's finding: The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: FlyDisk' FlyDisk.Engine
Participating classes: FlyDisk.Dialogs; FlyDisk.DiskText; FlyDisk.Form1; FlyDisk.OccupancyQuery; FlyDisk.Engine.CachedPhysicalDisk; FlyDisk.Engine.CacheService; FlyDisk.Engine.VolumeOccupancy; FlyDisk.Engine.L2Verifier
Files: FlyDisk/Dialogs.cs, FlyDisk/DiskText.cs, FlyDisk/Engine/CacheService.cs, FlyDisk/Engine/CachedPhysicalDisk.cs, FlyDisk/Engine/VolumeOccupancy.cs, FlyDisk/Form1.Designer.cs, FlyDisk/Form1.cs, FlyDisk/L2Verify.cs, FlyDisk/Occupancy.cs
</smell>
<smell id="2">
Smell: Cyclic Dependency
Project: FlyDisk
Component: FlyDisk
Designite's finding: The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: FlyDisk' FlyDisk.Localization' FlyDisk.Engine
Participating classes: FlyDisk.Dialogs; FlyDisk.DiskText; FlyDisk.Form1; FlyDisk.OccupancyQuery; FlyDisk.Localization.Locale; FlyDisk.Engine.CachedPhysicalDisk; FlyDisk.Engine.CacheService; FlyDisk.Engine.VolumeOccupancy; FlyDisk.Engine.L2Verifier
Files: FlyDisk/Dialogs.cs, FlyDisk/DiskText.cs, FlyDisk/Engine/CacheService.cs, FlyDisk/Engine/CachedPhysicalDisk.cs, FlyDisk/Engine/VolumeOccupancy.cs, FlyDisk/Form1.Designer.cs, FlyDisk/Form1.cs, FlyDisk/L2Verify.cs, FlyDisk/Localization/Locale.cs, FlyDisk/Occupancy.cs
</smell>
<smell id="3">
Smell: God Component
Project: FlyDisk
Component: FlyDisk
Designite's finding: The tool detected the smell in this component because the component contains high number of classes. Number of classes in the component are: 35
Participating classes: FlyDisk.Dialogs; FlyDisk.ChoiceForm; FlyDisk.DiskText; FlyDisk.Form1; FlyDisk.Session; FlyDisk.StartFailKind; FlyDisk.VolumeBudget; FlyDisk.EmbeddedFont; FlyDisk.HelpDocument; FlyDisk.Inspector; FlyDisk.SpeedState; FlyDisk.DiskItem; FlyDisk.StatText; FlyDisk.BriefView; FlyDisk.SpeedTile; FlyDisk.L2Manage; FlyDisk.L2ManageForm; FlyDisk.Row; FlyDisk.DiskChoice; FlyDisk.RowView; FlyDisk.L2VerifyForm; FlyDisk.OccupancyGateResult; FlyDisk.OccupancyQuery; FlyDisk.OccupancyProgressForm; FlyDisk.OccupancyResultForm; FlyDisk.PickerForm; FlyDisk.Entry; FlyDisk.PARAFORMAT2; FlyDisk.Program; FlyDisk.RemoteForm; FlyDisk.RiskBypassForm; FlyDisk.Settings; FlyDisk.UpdateService; FlyDisk.WarningForm; FlyDisk.ApplicationConfiguration
Files: FlyDisk/Dialogs.cs, FlyDisk/DiskText.cs, FlyDisk/Form1.Designer.cs, FlyDisk/Form1.cs, FlyDisk/HelpDocument.cs, FlyDisk/Inspector.Designer.cs, FlyDisk/Inspector.cs, FlyDisk/L2Manage.cs, FlyDisk/L2Verify.cs, FlyDisk/Occupancy.cs, FlyDisk/PickerForm.cs, FlyDisk/Program.cs, FlyDisk/RemoteForm.cs, FlyDisk/RiskBypassForm.cs, FlyDisk/Settings.Designer.cs, FlyDisk/Settings.cs, FlyDisk/UpdateService.cs, FlyDisk/WarningForm.cs
</smell>
<smell id="4">
Smell: Scattered Functionality
Project: FlyDisk
Component: FlyDisk
Designite's finding: The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Localization' FlyDisk.Models
Participating classes: FlyDisk.Localization.Locale; FlyDisk.Models.ConfigService; FlyDisk.Localization.LocalizationManager; FlyDisk.Models.DiskConfig; FlyDisk.Models.L2DiskConfig; FlyDisk.Models.StateService
Files: FlyDisk/Localization/Locale.cs, FlyDisk/Localization/LocalizationManager.cs, FlyDisk/Models/ConfigService.cs, FlyDisk/Models/DiskConfig.cs, FlyDisk/Models/StateService.cs
</smell>
<smell id="5">
Smell: Scattered Functionality
Project: FlyDisk
Component: FlyDisk
Designite's finding: The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Localization' FlyDisk.Engine' FlyDisk.Models
Participating classes: FlyDisk.Localization.Locale; FlyDisk.Engine.PhysicalDiskHandle; FlyDisk.Engine.SsdCacheService; FlyDisk.Engine.L2Verifier; FlyDisk.Models.DiskConfig; FlyDisk.Models.StateService; FlyDisk.Models.L2DiskConfig; FlyDisk.Models.BlockGeometry; FlyDisk.Engine.LogService; FlyDisk.Models.ServiceConstants
Files: FlyDisk/Engine/LogService.cs, FlyDisk/Engine/PhysicalDiskHandle.cs, FlyDisk/Engine/SsdCacheService.cs, FlyDisk/L2Verify.cs, FlyDisk/Localization/Locale.cs, FlyDisk/Models/BlockGeometry.cs, FlyDisk/Models/DiskConfig.cs, FlyDisk/Models/ServiceConstants.cs, FlyDisk/Models/StateService.cs
</smell>
<smell id="6">
Smell: Scattered Functionality
Project: FlyDisk
Component: FlyDisk
Designite's finding: The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Localization' FlyDisk.Engine
Participating classes: FlyDisk.Localization.Locale; FlyDisk.Engine.PhysicalDiskHandle; FlyDisk.Engine.TargetService; FlyDisk.Engine.RemotePeer; FlyDisk.Engine.SsdCacheService; FlyDisk.Engine.BlockSourceInfo; FlyDisk.Engine.LogService; FlyDisk.Engine.SystemMemory; FlyDisk.Engine.L2Verifier
Files: FlyDisk/Engine/IBlockSource.cs, FlyDisk/Engine/LogService.cs, FlyDisk/Engine/PhysicalDiskHandle.cs, FlyDisk/Engine/RemotePeer.cs, FlyDisk/Engine/SsdCacheService.cs, FlyDisk/Engine/SystemMemory.cs, FlyDisk/Engine/TargetService.cs, FlyDisk/L2Verify.cs, FlyDisk/Localization/Locale.cs
</smell>
<smell id="7">
Smell: Scattered Functionality
Project: FlyDisk
Component: FlyDisk
Designite's finding: The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Engine' FlyDisk.Models
Participating classes: FlyDisk.Engine.PhysicalDiskHandle; FlyDisk.Models.L2DiskConfig; FlyDisk.Engine.BlockSourceInfo; FlyDisk.Engine.SsdCacheService; FlyDisk.Models.ConfigService; FlyDisk.Engine.LogService; FlyDisk.Models.StateService; FlyDisk.Engine.SystemMemory; FlyDisk.Models.BlockGeometry
Files: FlyDisk/Engine/IBlockSource.cs, FlyDisk/Engine/LogService.cs, FlyDisk/Engine/PhysicalDiskHandle.cs, FlyDisk/Engine/SsdCacheService.cs, FlyDisk/Engine/SystemMemory.cs, FlyDisk/Models/BlockGeometry.cs, FlyDisk/Models/ConfigService.cs, FlyDisk/Models/DiskConfig.cs, FlyDisk/Models/StateService.cs
</smell>
<smell id="8">
Smell: Cyclic Dependency
Project: FlyDisk
Component: FlyDisk.Engine
Designite's finding: The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: FlyDisk.Engine' FlyDisk.Localization
Participating classes: FlyDisk.Engine.CachedPhysicalDisk; FlyDisk.Engine.CacheService; FlyDisk.Engine.VolumeOccupancy; FlyDisk.Engine.L2Verifier; FlyDisk.Localization.Locale
Files: FlyDisk/Engine/CacheService.cs, FlyDisk/Engine/CachedPhysicalDisk.cs, FlyDisk/Engine/VolumeOccupancy.cs, FlyDisk/L2Verify.cs, FlyDisk/Localization/Locale.cs
</smell>
<smell id="9">
Smell: God Component
Project: FlyDisk
Component: FlyDisk.Engine
Designite's finding: The tool detected the smell in this component because the component contains high number of classes. Number of classes in the component are: 59
Participating classes: FlyDisk.Engine.CachedPhysicalDisk; FlyDisk.Engine.CacheService; FlyDisk.Engine.Slab; FlyDisk.Engine.SlotRef; FlyDisk.Engine.CacheNode; FlyDisk.Engine.IBlockSource; FlyDisk.Engine.BlockSourceInfo; FlyDisk.Engine.IscsiInitiator; FlyDisk.Engine.ISCSI_TARGET_PORTALW; FlyDisk.Engine.ISCSI_LOGIN_OPTIONS; FlyDisk.Engine.ISCSI_UNIQUE_SESSION_ID; FlyDisk.Engine.ISCSI_SESSION_INFOW; FlyDisk.Engine.L2LedgerState; FlyDisk.Engine.L2LedgerStatus; FlyDisk.Engine.L2SourceFlags; FlyDisk.Engine.L2SourceState; FlyDisk.Engine.L2IndexHeader; FlyDisk.Engine.L2ContainerHeader; FlyDisk.Engine.L2LedgerFormat; FlyDisk.Engine.L2LedgerProbe; FlyDisk.Engine.LedgerCommit; FlyDisk.Engine.LogService; FlyDisk.Engine.PhysicalDiskInfo; FlyDisk.Engine.PhysicalDiskHandle; FlyDisk.Engine.DEVICE_SEEK_PENALTY_DESCRIPTOR; FlyDisk.Engine.STORAGE_HOTPLUG_INFO; FlyDisk.Engine.RemoteDiskInfo; FlyDisk.Engine.RemoteLinkException; FlyDisk.Engine.RemoteDeviceChangedException; FlyDisk.Engine.RemotePeer; FlyDisk.Engine.RemoteProtocol; FlyDisk.Engine.RemoteChannel; FlyDisk.Engine.SmartCounterSnapshot; FlyDisk.Engine.SmartCounterReader; FlyDisk.Engine.ATA_PASS_THROUGH_EX; FlyDisk.Engine.SCSI_PASS_THROUGH_DIRECT; FlyDisk.Engine.SsdCacheService; FlyDisk.Engine.HashingStream; FlyDisk.Engine.LUID; FlyDisk.Engine.LUID_AND_ATTRIBUTES; FlyDisk.Engine.TOKEN_PRIVILEGES; FlyDisk.Engine.L2LedgerUnusableException; FlyDisk.Engine.L2CacheInfo; FlyDisk.Engine.MemoryStatus; FlyDisk.Engine.SystemMemory; FlyDisk.Engine.MEMORYSTATUSEX; FlyDisk.Engine.TargetService; FlyDisk.Engine.IscsiCloneCheckException; FlyDisk.Engine.IscsiAutoLoginException; FlyDisk.Engine.EngineOutcome; FlyDisk.Engine.EngineResult; FlyDisk.Engine.StopFailureKind; FlyDisk.Engine.VolumeOccupancy; FlyDisk.Engine.SafeFindVolumeHandle; FlyDisk.Engine.L2VerifyPhase; FlyDisk.Engine.L2VerifyProgress; FlyDisk.Engine.L2VerifyResult; FlyDisk.Engine.L2RepairResult; FlyDisk.Engine.L2Verifier
Files: FlyDisk/Engine/CacheService.cs, FlyDisk/Engine/CachedPhysicalDisk.cs, FlyDisk/Engine/IBlockSource.cs, FlyDisk/Engine/IscsiInitiator.cs, FlyDisk/Engine/L2LedgerFormat.cs, FlyDisk/Engine/LedgerCommit.cs, FlyDisk/Engine/LogService.cs, FlyDisk/Engine/PhysicalDiskHandle.cs, FlyDisk/Engine/RemotePeer.cs, FlyDisk/Engine/RemoteProtocol.cs, FlyDisk/Engine/SmartCounters.cs, FlyDisk/Engine/SsdCacheService.cs, FlyDisk/Engine/SystemMemory.cs, FlyDisk/Engine/TargetService.cs, FlyDisk/Engine/VolumeOccupancy.cs, FlyDisk/L2Verify.cs
</smell>
<smell id="10">
Smell: Scattered Functionality
Project: FlyDisk
Component: FlyDisk.Engine
Designite's finding: The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: FlyDisk.Localization' FlyDisk.Models
Participating classes: FlyDisk.Localization.Locale; FlyDisk.Models.BlockGeometry
Files: FlyDisk/Localization/Locale.cs, FlyDisk/Models/BlockGeometry.cs
</smell>
<smell id="11">
Smell: Unstable Dependency
Project: FlyDisk
Component: FlyDisk.Engine
Designite's finding: The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): FlyDisk
Participating classes: FlyDisk.Engine.DiskText
Files: FlyDisk/DiskText.cs
</smell>
<smell id="12">
Smell: Ambiguous Interface
Project: FlyDisk
Component: FlyDisk.Engine.HandleScan
Designite's finding: The tool detected the smell in this component because the component provides only a single' general entry-point via the following class: HandleInfoRetriever
Participating classes: FlyDisk.Engine.HandleScan.HandleInfoRetriever
Files: FlyDisk/Engine/HandleScan/HandleInfoRetriever.cs
</smell>
<smell id="13">
Smell: Unstable Dependency
Project: FlyDisk
Component: FlyDisk.Localization
Designite's finding: The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): FlyDisk.Engine
Participating classes: FlyDisk.Localization.LogService
Files: FlyDisk/Engine/LogService.cs
</smell>
<smell id="14">
Smell: Feature Concentration
Project: FlyDisk
Component: FlyDisk.Models
Designite's finding: The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [L2DiskSnapshot' AppState' L2DiskConfig' DiskConfig' StateService' BlockGeometry' ServiceConstants' ConfigService]' [CacheStats]. LCC (Lack of Component Cohesion) = 0'22
Participating classes: FlyDisk.Models.L2DiskSnapshot; FlyDisk.Models.AppState; FlyDisk.Models.BlockGeometry; FlyDisk.Models.CacheStats; FlyDisk.Models.ConfigService; FlyDisk.Models.L2DiskConfig; FlyDisk.Models.DiskConfig; FlyDisk.Models.ServiceConstants; FlyDisk.Models.StateService
Files: FlyDisk/Models/AppState.cs, FlyDisk/Models/BlockGeometry.cs, FlyDisk/Models/CacheStats.cs, FlyDisk/Models/ConfigService.cs, FlyDisk/Models/DiskConfig.cs, FlyDisk/Models/ServiceConstants.cs, FlyDisk/Models/StateService.cs
</smell>
<smell id="15">
Smell: Cyclic Dependency
Project: FlyDisk
Component: FlyDisk.Theming
Designite's finding: The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: FlyDisk.Theming' FlyDisk.Engine' FlyDisk
Participating classes: FlyDisk.Theming.ShortcutIcon; FlyDisk.Engine.CachedPhysicalDisk; FlyDisk.Engine.CacheService; FlyDisk.Engine.VolumeOccupancy; FlyDisk.Engine.L2Verifier; FlyDisk.Dialogs; FlyDisk.DiskText; FlyDisk.Form1; FlyDisk.OccupancyQuery
Files: FlyDisk/Dialogs.cs, FlyDisk/DiskText.cs, FlyDisk/Engine/CacheService.cs, FlyDisk/Engine/CachedPhysicalDisk.cs, FlyDisk/Engine/VolumeOccupancy.cs, FlyDisk/Form1.Designer.cs, FlyDisk/Form1.cs, FlyDisk/L2Verify.cs, FlyDisk/Occupancy.cs, FlyDisk/Theming/ShortcutIcon.cs
</smell>
<smell id="16">
Smell: Unstable Dependency
Project: FlyDisk
Component: FlyDisk.Theming
Designite's finding: The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): FlyDisk.Engine
Participating classes: FlyDisk.Theming.LogService
Files: FlyDisk/Engine/LogService.cs
</smell>
</smells>
<dependency_graph>
FlyDisk (project FlyDisk): Ca 1, Ce 46, I 0.98
  -> FlyDisk.Engine: DiskText, EmbeddedFont, Form1, HelpDocument, Inspector, L2Manage, L2ManageForm, L2VerifyForm, OccupancyProgressForm, OccupancyQuery, OccupancyResultForm, PickerForm, Program, Settings, UpdateService use BlockSourceInfo, CacheService, EngineResult, IscsiCloneCheckException, IscsiInitiator, L2CacheInfo, L2LedgerProbe, L2LedgerStatus, L2RepairResult, L2SourceState, L2Verifier, L2VerifyPhase, L2VerifyProgress, L2VerifyResult, LedgerCommit, LogService, MemoryStatus, PhysicalDiskHandle, PhysicalDiskInfo, RemoteDiskInfo, RemotePeer, SmartCounterSnapshot, SsdCacheService, StopFailureKind, SystemMemory, TargetService, VolumeOccupancy
  -> FlyDisk.Engine.HandleScan: OccupancyProgressForm, OccupancyQuery, OccupancyResultForm use OccupancyScanResult, OccupantInfo
  -> FlyDisk.Localization: BriefView, Dialogs, DiskText, Form1, Inspector, L2Manage, L2ManageForm, L2VerifyForm, OccupancyProgressForm, OccupancyQuery, OccupancyResultForm, PickerForm, Program, RemoteForm, RiskBypassForm, Settings, StatText, WarningForm use ILocalizable, Locale, LocalizationManager
  -> FlyDisk.Models: BriefView, Form1, HelpDocument, Inspector, L2Manage, L2ManageForm, L2VerifyForm, Program, RemoteForm, Settings, StatText use AppState, BlockGeometry, CacheStats, ConfigService, DiskConfig, L2DiskConfig, ServiceConstants, StateService
  -> FlyDisk.Theming: BriefView, Dialogs, Form1, Inspector, L2ManageForm, L2VerifyForm, OccupancyProgressForm, OccupancyResultForm, PickerForm, Program, RemoteForm, RiskBypassForm, Settings, WarningForm use AppIcon, IThemedSurface, ShortcutIcon, ThemeManager, ThemePalette, ThemedForm
FlyDisk.Engine (project FlyDisk): Ca 17, Ce 9, I 0.35
  -> FlyDisk: L2Verifier use DiskText
  -> FlyDisk.Engine.HandleScan: VolumeOccupancy use HandleInfoRetriever, OccupancyScanResult
  -> FlyDisk.Localization: CacheService, CachedPhysicalDisk, L2Verifier, PhysicalDiskHandle, RemotePeer, SsdCacheService, TargetService, VolumeOccupancy use Locale
  -> FlyDisk.Models: CacheService, L2Verifier, LogService, SsdCacheService, TargetService use BlockGeometry, CacheStats, DiskConfig, L2DiskConfig, ServiceConstants
FlyDisk.Engine.HandleScan (project FlyDisk): Ca 4, Ce 0, I 0.00
FlyDisk.Localization (project FlyDisk): Ca 26, Ce 1, I 0.04
  -> FlyDisk.Engine: Locale use LogService
FlyDisk.Models (project FlyDisk): Ca 17, Ce 0, I 0.00
FlyDisk.Theming (project FlyDisk): Ca 14, Ce 2, I 0.12
  -> FlyDisk.Engine: ShortcutIcon use LogService
  -> FlyDisk.Models: ShortcutIcon use ServiceConstants
6 namespaces, 12 dependencies: average degree 4.00
</dependency_graph>
The solution is FlyDisk/FlyDisk.sln. It has no test projects.
Refactor the code so that the smells above are removed.
