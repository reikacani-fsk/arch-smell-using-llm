# How the architectural smells of 799953468/cloudreve-client emerged

## 1. God Component in Cloudreve.Desktop (Cloudreve.Desktop)

**Designite:** The tool detected the smell in this component because the component contains high number of classes. Number of classes in the component are: 46

**Classes:** Cloudreve.Desktop.ActivityWindow; Cloudreve.Desktop.AdaptiveWorkQueue; Cloudreve.Desktop.AddDriveWindow; Cloudreve.Desktop.Step; Cloudreve.Desktop.BrandMark; Cloudreve.Desktop.DesktopFiles; Cloudreve.Desktop.DesktopLog; Cloudreve.Desktop.DesktopLogin; Cloudreve.Desktop.DesktopPreferences; Cloudreve.Desktop.DesktopText; Cloudreve.Desktop.DownloadPartial; Cloudreve.Desktop.DriveClient; Cloudreve.Desktop.DriveProfiles; Cloudreve.Desktop.FileSliceContent; Cloudreve.Desktop.DirectoryCheckFailure; Cloudreve.Desktop.FolderPairStore; Cloudreve.Desktop.ConflictChoice; Cloudreve.Desktop.PairScanAttempt; Cloudreve.Desktop.FolderPairSync; Cloudreve.Desktop.IgnoreRulesWindow; Cloudreve.Desktop.LegacyVolumeIds; Cloudreve.Desktop.LoginItemStatus; Cloudreve.Desktop.ILoginItemService; Cloudreve.Desktop.MacLoginItem; Cloudreve.Desktop.MacTray; Cloudreve.Desktop.MountedDrive; Cloudreve.Desktop.PairIgnoreRules; Cloudreve.Desktop.RemoteVersionFailure; Cloudreve.Desktop.PairInventory; Cloudreve.Desktop.PairWake; Cloudreve.Desktop.Program; Cloudreve.Desktop.DesktopApp; Cloudreve.Desktop.SessionFileStore; Cloudreve.Desktop.SettingsWindow; Cloudreve.Desktop.ScanPhase; Cloudreve.Desktop.SyncActivity; Cloudreve.Desktop.SharedState; Cloudreve.Desktop.SyncAction; Cloudreve.Desktop.SyncDecision; Cloudreve.Desktop.TransferQueue; Cloudreve.Desktop.TransferFiles; Cloudreve.Desktop.UiLanguage; Cloudreve.Desktop.UiText; Cloudreve.Desktop.TrExtension; Cloudreve.Desktop.UploadCipher; Cloudreve.Desktop.WorkspaceHost

**Emerged in:** 9988b33bb5

**How:** 9988b33bb5 ("Align desktop windows and menu bar with the Windows client") replaced the single WorkspaceWindow (5 partial files) and PreferencesMenu with several new UI and support types: ActivityWindow, AddDriveWindow (with its nested Step enum), SettingsWindow, BrandMark, DesktopText, DesktopFiles, MacTray and MountedDrive. That took Cloudreve.Desktop from 27 types at its parent f9793da18a to 34, over the 30-type threshold.

**Timeline:**

- `78d6b05e90`: Initial import creates Cloudreve.Desktop with about 9 types (DesktopLog, DesktopLogin, DriveClient, FileSliceContent, Program, DesktopApp, SessionVault, WorkspaceWindow).
- `d01e26ffd4`: Windows-parity work, together with the earlier pairing and sync commits, brings the component to 27 types (FolderPairStore, FolderPairSync, ConflictChoice, PairInventory, PairIgnoreRules, PairWake, SyncActivity, SyncAction, SyncDecision, UiText, UiLanguage, TrExtension, MacLoginItem, LoginItemStatus, DriveProfiles, SessionFileStore, WorkspaceHost, PreferencesMenu, ...). Still under the threshold, and still 27 at f9793da18a.
- `9988b33bb5`: Smell emerges. Adds ActivityWindow, AddDriveWindow+Step, SettingsWindow, BrandMark, DesktopText, DesktopFiles, MacTray and MountedDrive, and removes WorkspaceWindow and PreferencesMenu: 34 types.
- `e6b7dfb804`: Adds AdaptiveTransfers (later renamed AdaptiveWorkQueue) and the nested SyncActivity.SharedState class: 36 types.
- `7de08dbb35`: Adds IgnoreRulesWindow.
- `8b69fc287f`: Adds DownloadPartial, TransferQueue and TransferFiles to resume interrupted transfers.
- `ea4c1896d4`: Adds the ILoginItemService interface for the launch-at-login fix.
- `b2b3b14252`: Adds the RemoteVersionFailure enum in PairInventory.cs.
- `ec9112c6ab`: Adds the ScanPhase enum for per-drive scan status.
- `135e518f0e`: Adds LegacyVolumeIds, DirectoryCheckFailure and PairScanAttempt. The component reaches the 46 types reported at a9b3191aff.

## 2. Feature Concentration in Cloudreve.Sync (Cloudreve.Desktop)

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [NodeKind' MacFile' AttributeList' TypeBuffer' IdentityBuffer' UuidBytes' VolumeBuffer' ContentVersionBuffer' DirectoryChangeResult]' [FailureLog]. LCC (Lack of Component Cohesion) = 0'2

**Classes:** Cloudreve.Sync.NodeKind; Cloudreve.Sync.DirectoryChangeResult; Cloudreve.Sync.MacFile; Cloudreve.Sync.AttributeList; Cloudreve.Sync.TypeBuffer; Cloudreve.Sync.IdentityBuffer; Cloudreve.Sync.UuidBytes; Cloudreve.Sync.VolumeBuffer; Cloudreve.Sync.ContentVersionBuffer; Cloudreve.Sync.FailureLog

**Emerged in:** 139bc37ebf

**How:** 139bc37ebf ("Skip idle folder scans and improve sync failure diagnostics") added src/Cloudreve.Sync/FailureLog.cs, a static Serilog exception-diagnostics helper, and linked it into the Desktop project next to MacFile.cs. FailureLog does not use or get used by any MacFile type, so the Cloudreve.Sync namespace now has 2 independent groups over 10 types (LCC = 0.2). Before this commit, the 9 MacFile types formed a single group (LCC 0).

**Timeline:**

- `78d6b05e90`: Adds MacFile.cs with NodeKind, MacFile and the AttributeList/TypeBuffer interop structs, all connected through MacFile.
- `d40ed7f424`: Cloudreve.Desktop.csproj compiles ../Cloudreve.Sync/MacFile.cs as a linked file, so these types belong to the analyzed Cloudreve.Sync namespace inside the desktop app.
- `135e518f0e`: Expands MacFile with DirectoryChangeResult, UuidBytes and VolumeBuffer (IdentityBuffer and ContentVersionBuffer were already there): 9 types, still one cohesive group, all used by MacFile.
- `139bc37ebf`: Smell emerges. Adds FailureLog.cs (unrelated logging diagnostics) and links it into the Desktop csproj, creating a second, isolated group.

## 3. Feature Concentration in Cloudreve.Sync (Cloudreve.Sync)

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [FailureLog' SyncJson' SyncEngine' NodeKind' MacFile' SyncResult]' [DirectoryChangeResult]' [AttributeList]' [TypeBuffer]' [IdentityBuffer]' [UuidBytes]' [VolumeBuffer]' [ContentVersionBuffer]' [Program]. LCC (Lack of Component Cohesion) = 0'64

**Classes:** Cloudreve.Sync.FailureLog; Cloudreve.Sync.NodeKind; Cloudreve.Sync.DirectoryChangeResult; Cloudreve.Sync.MacFile; Cloudreve.Sync.AttributeList; Cloudreve.Sync.TypeBuffer; Cloudreve.Sync.IdentityBuffer; Cloudreve.Sync.UuidBytes; Cloudreve.Sync.VolumeBuffer; Cloudreve.Sync.ContentVersionBuffer; Cloudreve.Sync.SyncResult; Cloudreve.Sync.SyncJson; Cloudreve.Sync.Program; Cloudreve.Sync.SyncEngine

**Emerged in:** 78d6b05e90

**How:** The smell was already there in the initial commit that created the Cloudreve.Sync project. That commit added 8 types at once: SyncResult, SyncJson and Program in Program.cs, SyncEngine, and NodeKind, MacFile and the private interop structs AttributeList and TypeBuffer in MacFile.cs. Designite puts AttributeList, TypeBuffer and Program in groups of their own even at the analyzed version, where that code is unchanged. Applying the same grouping to this commit gives about 4 groups for 8 types (LCC ≈ 0.5), well above 0.2. This value is inferred, since Designite was not run on this commit.

**Timeline:**

- `78d6b05e90`: Initial macOS client commit creates Cloudreve.Sync with 8 types: Program, SyncResult, SyncJson, SyncEngine, NodeKind, MacFile and the getattrlist structs AttributeList and TypeBuffer. The P/Invoke structs and Program come out as separate groups, so the smell is present from the start.
- `d01e26ffd4`: Adds the private IdentityBuffer struct to MacFile.cs for reading file identities through getattrlist. It becomes another isolated group.
- `e6b7dfb804`: Adds the ContentVersionBuffer struct (with the ContentVersion record) to MacFile.cs for reading content generations. Another isolated group.
- `135e518f0e`: Adds the DirectoryChangeResult enum (directory create/remove through mkdirat/unlinkat) and the UuidBytes and VolumeBuffer structs (volume identity) to MacFile.cs. That makes three more isolated groups, and lack of cohesion goes up.
- `139bc37ebf`: Adds FailureLog.cs (diagnostic logging used by Program), which brings the component to the 14 types and 9 groups reported (LCC = 0.64).

## 4. Feature Concentration in Cloudreve.Sync.Tests (Cloudreve.Sync.Tests)

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [AdaptiveTransfersTests]' [DesktopLogTests]' [DriveProfilesTests]' [DriveProtocolTests' Handler]' [FolderPairSyncTests' GatedBaseline' Site]' [PairWakeTests]' [SessionFileStoreTests]' [SyncActivityTests]' [SyncDecisionTests]' [SyncTests]' [DesktopLanguageCollection]' [UiLanguageTests' TestApplication' WindowTests' LoginItemStub' Transport]' [UploadCipherTests]' [SelfRegisteredExtensions]. LCC (Lack of Component Cohesion) = 0'67

**Classes:** Cloudreve.Sync.Tests.AdaptiveTransfersTests; Cloudreve.Sync.Tests.DesktopLogTests; Cloudreve.Sync.Tests.DriveProfilesTests; Cloudreve.Sync.Tests.DriveProtocolTests; Cloudreve.Sync.Tests.Handler; Cloudreve.Sync.Tests.FolderPairSyncTests; Cloudreve.Sync.Tests.GatedBaseline; Cloudreve.Sync.Tests.Site; Cloudreve.Sync.Tests.PairWakeTests; Cloudreve.Sync.Tests.SessionFileStoreTests; Cloudreve.Sync.Tests.SyncActivityTests; Cloudreve.Sync.Tests.SyncDecisionTests; Cloudreve.Sync.Tests.SyncTests; Cloudreve.Sync.Tests.DesktopLanguageCollection; Cloudreve.Sync.Tests.UiLanguageTests; Cloudreve.Sync.Tests.UploadCipherTests; Cloudreve.Sync.Tests.TestApplication; Cloudreve.Sync.Tests.WindowTests; Cloudreve.Sync.Tests.LoginItemStub; Cloudreve.Sync.Tests.Transport; Cloudreve.Sync.Tests.SelfRegisteredExtensions

**Emerged in:** 78d6b05e90

**How:** The smell was already there in the initial import 78d6b05e90, which created the test project. It held 7 types (DesktopLogTests, DriveProtocolTests with its nested Handler, SyncTests, TestApplication, WindowTests and DirectoryHandler), and several of them are unrelated to each other: DesktopLogTests, SyncTests and DriveProtocolTests/Handler each form their own group. That is at least 3 groups out of 7 types, so LCC is well above 0.2. Later commits made it worse by adding more test classes for unrelated features that do not depend on each other.

**Timeline:**

- `78d6b05e90`: Initial import creates Cloudreve.Sync.Tests with DesktopLogTests, DriveProtocolTests+Handler, SyncTests and WindowTests+TestApplication(+DirectoryHandler). These are separate, unrelated groups, so the smell is present from the start.
- `d40ed7f424`: Adds SyncDecisionTests, another independent group.
- `156d13fe8b`: Adds FolderPairSyncTests with its helper types (later GatedBaseline/Site), a separate feature group.
- `6af2fdadc0`: Adds SessionFileStoreTests, another independent group.
- `d01e26ffd4`: Adds DriveProfilesTests, PairWakeTests, SyncActivityTests, UiLanguageTests (with DesktopLanguageCollection) and UploadCipherTests, which adds many more unrelated groups.
- `e6b7dfb804`: Adds AdaptiveTransfersTests, one more independent group.

## 5. Scattered Functionality in Cloudreve.Sync.Tests (Cloudreve.Sync.Tests)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: Cloudreve.Sync' Cloudreve.Desktop

**Classes:** Cloudreve.Sync.MacFile; Cloudreve.Desktop.DesktopLog; Cloudreve.Desktop.DesktopPreferences; Cloudreve.Desktop.FolderPairStore; Cloudreve.Desktop.PairInventory

**Emerged in:** e6b7dfb804

**How:** e6b7dfb804 added FolderPairSyncTests.ReusesVerifiedDigestAfterRestartWithoutOpeningTheFile. It calls MacFile.GetContentVersion (Cloudreve.Sync) together with FolderPairStore.ReadBaseline and PairInventory.HashAsync (Cloudreve.Desktop). That gave a second test method calling exactly {Cloudreve.Sync, Cloudreve.Desktop}; the first, DesktopLogTests.PreferencesPersistAndChangeTheActiveLogThreshold, already calls MacFile.NormalizeSystemPath, DesktopLog.CreateLogger and DesktopPreferences.Save/Load.

**Timeline:**

- `d01e26ffd4`: Adds DesktopLogTests.PreferencesPersistAndChangeTheActiveLogThreshold, the first test method that calls both Cloudreve.Sync (MacFile.NormalizeSystemPath) and Cloudreve.Desktop (DesktopLog.CreateLogger, DesktopPreferences.Save/Load). With only one such method, the smell is not there yet.
- `e6b7dfb804`: Adds ReusesVerifiedDigestAfterRestartWithoutOpeningTheFile, which calls MacFile.GetContentVersion, FolderPairStore.ReadBaseline and PairInventory.HashAsync. This second method with the same {Sync, Desktop} call set makes the smell emerge.
- `135e518f0e`: Adds more FolderPairSyncTests methods that combine MacFile.Identity/ReadVolumeIdentity with FolderPairStore.ReadBaseline (e.g. DoesNotRebindAnotherPersistentVolumeEvenWhenObjectNumbersMatch), which spreads the concern further across both components.
