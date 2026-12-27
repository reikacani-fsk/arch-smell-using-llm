<smells>
<smell id="1">
Smell: God Component
Project: Cloudreve.Desktop
Component: Cloudreve.Desktop
Designite's finding: The tool detected the smell in this component because the component contains high number of classes. Number of classes in the component are: 46
Participating classes: Cloudreve.Desktop.ActivityWindow; Cloudreve.Desktop.AdaptiveWorkQueue; Cloudreve.Desktop.AddDriveWindow; Cloudreve.Desktop.Step; Cloudreve.Desktop.BrandMark; Cloudreve.Desktop.DesktopFiles; Cloudreve.Desktop.DesktopLog; Cloudreve.Desktop.DesktopLogin; Cloudreve.Desktop.DesktopPreferences; Cloudreve.Desktop.DesktopText; Cloudreve.Desktop.DownloadPartial; Cloudreve.Desktop.DriveClient; Cloudreve.Desktop.DriveProfiles; Cloudreve.Desktop.FileSliceContent; Cloudreve.Desktop.DirectoryCheckFailure; Cloudreve.Desktop.FolderPairStore; Cloudreve.Desktop.ConflictChoice; Cloudreve.Desktop.PairScanAttempt; Cloudreve.Desktop.FolderPairSync; Cloudreve.Desktop.IgnoreRulesWindow; Cloudreve.Desktop.LegacyVolumeIds; Cloudreve.Desktop.LoginItemStatus; Cloudreve.Desktop.ILoginItemService; Cloudreve.Desktop.MacLoginItem; Cloudreve.Desktop.MacTray; Cloudreve.Desktop.MountedDrive; Cloudreve.Desktop.PairIgnoreRules; Cloudreve.Desktop.RemoteVersionFailure; Cloudreve.Desktop.PairInventory; Cloudreve.Desktop.PairWake; Cloudreve.Desktop.Program; Cloudreve.Desktop.DesktopApp; Cloudreve.Desktop.SessionFileStore; Cloudreve.Desktop.SettingsWindow; Cloudreve.Desktop.ScanPhase; Cloudreve.Desktop.SyncActivity; Cloudreve.Desktop.SharedState; Cloudreve.Desktop.SyncAction; Cloudreve.Desktop.SyncDecision; Cloudreve.Desktop.TransferQueue; Cloudreve.Desktop.TransferFiles; Cloudreve.Desktop.UiLanguage; Cloudreve.Desktop.UiText; Cloudreve.Desktop.TrExtension; Cloudreve.Desktop.UploadCipher; Cloudreve.Desktop.WorkspaceHost
Files: src/Cloudreve.Desktop/ActivityWindow.cs, src/Cloudreve.Desktop/AdaptiveWorkQueue.cs, src/Cloudreve.Desktop/AddDriveWindow.cs, src/Cloudreve.Desktop/BrandMark.cs, src/Cloudreve.Desktop/DesktopFiles.cs, src/Cloudreve.Desktop/DesktopLog.cs, src/Cloudreve.Desktop/DesktopLogin.cs, src/Cloudreve.Desktop/DesktopPreferences.cs, src/Cloudreve.Desktop/DesktopText.cs, src/Cloudreve.Desktop/DownloadPartial.cs, src/Cloudreve.Desktop/DriveClient.cs, src/Cloudreve.Desktop/DriveMutations.cs, src/Cloudreve.Desktop/DriveProfiles.cs, src/Cloudreve.Desktop/DriveUpload.cs, src/Cloudreve.Desktop/FileSliceContent.cs, src/Cloudreve.Desktop/FolderPair.cs, src/Cloudreve.Desktop/FolderPairSync.Directories.cs, src/Cloudreve.Desktop/FolderPairSync.Moves.cs, src/Cloudreve.Desktop/FolderPairSync.Transfers.cs, src/Cloudreve.Desktop/FolderPairSync.cs, src/Cloudreve.Desktop/IgnoreRulesWindow.cs, src/Cloudreve.Desktop/LegacyVolumeIds.cs, src/Cloudreve.Desktop/MacLoginItem.cs, src/Cloudreve.Desktop/MacTray.cs, src/Cloudreve.Desktop/MountedDrive.cs, src/Cloudreve.Desktop/PairIgnoreRules.cs, src/Cloudreve.Desktop/PairInventory.cs, src/Cloudreve.Desktop/PairWake.cs, src/Cloudreve.Desktop/Program.cs, src/Cloudreve.Desktop/SessionFileStore.cs, src/Cloudreve.Desktop/SettingsWindow.cs, src/Cloudreve.Desktop/SyncActivity.cs, src/Cloudreve.Desktop/SyncDecision.cs, src/Cloudreve.Desktop/TransferQueue.cs, src/Cloudreve.Desktop/UiText.cs, src/Cloudreve.Desktop/UploadCipher.cs, src/Cloudreve.Desktop/WorkspaceHost.cs
</smell>
<smell id="2">
Smell: Feature Concentration
Project: Cloudreve.Desktop
Component: Cloudreve.Sync
Designite's finding: The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [NodeKind' MacFile' AttributeList' TypeBuffer' IdentityBuffer' UuidBytes' VolumeBuffer' ContentVersionBuffer' DirectoryChangeResult]' [FailureLog]. LCC (Lack of Component Cohesion) = 0'2
Participating classes: Cloudreve.Sync.NodeKind; Cloudreve.Sync.DirectoryChangeResult; Cloudreve.Sync.MacFile; Cloudreve.Sync.AttributeList; Cloudreve.Sync.TypeBuffer; Cloudreve.Sync.IdentityBuffer; Cloudreve.Sync.UuidBytes; Cloudreve.Sync.VolumeBuffer; Cloudreve.Sync.ContentVersionBuffer; Cloudreve.Sync.FailureLog
Files: src/Cloudreve.Sync/FailureLog.cs, src/Cloudreve.Sync/MacFile.cs
</smell>
<smell id="3">
Smell: Feature Concentration
Project: Cloudreve.Sync
Component: Cloudreve.Sync
Designite's finding: The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [FailureLog' SyncJson' SyncEngine' NodeKind' MacFile' SyncResult]' [DirectoryChangeResult]' [AttributeList]' [TypeBuffer]' [IdentityBuffer]' [UuidBytes]' [VolumeBuffer]' [ContentVersionBuffer]' [Program]. LCC (Lack of Component Cohesion) = 0'64
Participating classes: Cloudreve.Sync.FailureLog; Cloudreve.Sync.NodeKind; Cloudreve.Sync.DirectoryChangeResult; Cloudreve.Sync.MacFile; Cloudreve.Sync.AttributeList; Cloudreve.Sync.TypeBuffer; Cloudreve.Sync.IdentityBuffer; Cloudreve.Sync.UuidBytes; Cloudreve.Sync.VolumeBuffer; Cloudreve.Sync.ContentVersionBuffer; Cloudreve.Sync.SyncResult; Cloudreve.Sync.SyncJson; Cloudreve.Sync.Program; Cloudreve.Sync.SyncEngine
Files: src/Cloudreve.Sync/FailureLog.cs, src/Cloudreve.Sync/MacFile.cs, src/Cloudreve.Sync/Program.cs, src/Cloudreve.Sync/SyncEngine.cs
</smell>
<smell id="4">
Smell: Feature Concentration
Project: Cloudreve.Sync.Tests
Component: Cloudreve.Sync.Tests
Designite's finding: The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [AdaptiveTransfersTests]' [DesktopLogTests]' [DriveProfilesTests]' [DriveProtocolTests' Handler]' [FolderPairSyncTests' GatedBaseline' Site]' [PairWakeTests]' [SessionFileStoreTests]' [SyncActivityTests]' [SyncDecisionTests]' [SyncTests]' [DesktopLanguageCollection]' [UiLanguageTests' TestApplication' WindowTests' LoginItemStub' Transport]' [UploadCipherTests]' [SelfRegisteredExtensions]. LCC (Lack of Component Cohesion) = 0'67
Participating classes: Cloudreve.Sync.Tests.AdaptiveTransfersTests; Cloudreve.Sync.Tests.DesktopLogTests; Cloudreve.Sync.Tests.DriveProfilesTests; Cloudreve.Sync.Tests.DriveProtocolTests; Cloudreve.Sync.Tests.Handler; Cloudreve.Sync.Tests.FolderPairSyncTests; Cloudreve.Sync.Tests.GatedBaseline; Cloudreve.Sync.Tests.Site; Cloudreve.Sync.Tests.PairWakeTests; Cloudreve.Sync.Tests.SessionFileStoreTests; Cloudreve.Sync.Tests.SyncActivityTests; Cloudreve.Sync.Tests.SyncDecisionTests; Cloudreve.Sync.Tests.SyncTests; Cloudreve.Sync.Tests.DesktopLanguageCollection; Cloudreve.Sync.Tests.UiLanguageTests; Cloudreve.Sync.Tests.UploadCipherTests; Cloudreve.Sync.Tests.TestApplication; Cloudreve.Sync.Tests.WindowTests; Cloudreve.Sync.Tests.LoginItemStub; Cloudreve.Sync.Tests.Transport; Cloudreve.Sync.Tests.SelfRegisteredExtensions
Files: tests/Cloudreve.Sync.Tests/AdaptiveTransfersTests.cs, tests/Cloudreve.Sync.Tests/DesktopLogTests.cs, tests/Cloudreve.Sync.Tests/DriveProfilesTests.cs, tests/Cloudreve.Sync.Tests/DriveProtocolTests.cs, tests/Cloudreve.Sync.Tests/FolderPairSyncTests.cs, tests/Cloudreve.Sync.Tests/PairWakeTests.cs, tests/Cloudreve.Sync.Tests/SessionFileStoreTests.cs, tests/Cloudreve.Sync.Tests/SyncActivityTests.cs, tests/Cloudreve.Sync.Tests/SyncDecisionTests.cs, tests/Cloudreve.Sync.Tests/SyncTests.cs, tests/Cloudreve.Sync.Tests/UiLanguageTests.cs, tests/Cloudreve.Sync.Tests/UploadCipherTests.cs, tests/Cloudreve.Sync.Tests/WindowTests.cs
</smell>
<smell id="5">
Smell: Scattered Functionality
Project: Cloudreve.Sync.Tests
Component: Cloudreve.Sync.Tests
Designite's finding: The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: Cloudreve.Sync' Cloudreve.Desktop
Participating classes: Cloudreve.Sync.MacFile; Cloudreve.Desktop.DesktopLog; Cloudreve.Desktop.DesktopPreferences; Cloudreve.Desktop.FolderPairStore; Cloudreve.Desktop.PairInventory
Files: src/Cloudreve.Desktop/DesktopLog.cs, src/Cloudreve.Desktop/DesktopPreferences.cs, src/Cloudreve.Desktop/FolderPair.cs, src/Cloudreve.Desktop/PairInventory.cs, src/Cloudreve.Sync/MacFile.cs
</smell>
</smells>
<dependency_graph>
Cloudreve.Desktop (project Cloudreve.Desktop): Ca 13, Ce 3, I 0.19
  -> Cloudreve.Sync: DesktopLog, DesktopPreferences, DownloadPartial, DriveProfiles, FolderPairStore, FolderPairSync, LegacyVolumeIds, PairInventory, SessionFileStore, TransferFiles, TransferQueue, WorkspaceHost use FailureLog, MacFile, NodeKind
Cloudreve.Sync (project Cloudreve.Desktop): Ca 14, Ce 0, I 0.00
Cloudreve.Sync.Tests (project Cloudreve.Sync.Tests): Ca 1, Ce 40, I 0.98
  -> Cloudreve.Desktop: AdaptiveTransfersTests, DesktopLogTests, DriveProfilesTests, DriveProtocolTests, FolderPairSyncTests, PairWakeTests, SessionFileStoreTests, SyncActivityTests, SyncDecisionTests, SyncTests, UiLanguageTests, UploadCipherTests, WindowTests use AdaptiveWorkQueue, AddDriveWindow, ConflictChoice, DesktopLog, DesktopLogin, DesktopPreferences, DesktopText, DirectoryCheckFailure, DriveClient, DriveProfiles, FileSliceContent, FolderPairStore, FolderPairSync, ILoginItemService, IgnoreRulesWindow, LegacyVolumeIds, LoginItemStatus, PairIgnoreRules, PairInventory, PairScanAttempt, PairWake, RemoteVersionFailure, ScanPhase, SessionFileStore, SettingsWindow, SyncAction, SyncActivity, SyncDecision, TransferFiles, TransferQueue, UiLanguage, UiText, UploadCipher, WorkspaceHost
  -> Cloudreve.Sync: DesktopLogTests, FolderPairSyncTests, SyncTests use DirectoryChangeResult, MacFile, NodeKind, SyncEngine, SyncResult
  -> Microsoft.CodeAnalysis: SelfRegisteredExtensions use EmbeddedAttribute
Microsoft.CodeAnalysis (project Cloudreve.Sync.Tests): Ca 1, Ce 0, I 0.00
Xunit.AutoGenerated._MsaLdjo9k (project Cloudreve.Sync.Tests): Ca 0, Ce 1, I 1.00
  -> Cloudreve.Sync.Tests: XunitAutoGeneratedEntryPoint use SelfRegisteredExtensions
Cloudreve.Sync (project Cloudreve.Sync): Ca 15, Ce 0, I 0.00
6 namespaces, 5 dependencies: average degree 1.67
</dependency_graph>
The solution is CloudreveMac.sln. It has test projects, but some tests already fail: do not try to fix those.
Refactor the code so that the smells above are removed.
