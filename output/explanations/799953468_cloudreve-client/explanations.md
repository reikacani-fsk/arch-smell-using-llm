# How the architectural smells of 799953468/cloudreve-client emerged

## 1. God Component in Cloudreve.Desktop (Cloudreve.Desktop)

**Designite:** The tool detected the smell in this component because the component contains high number of classes. Number of classes in the component are: 46

**Classes:** Cloudreve.Desktop.ActivityWindow; Cloudreve.Desktop.AdaptiveWorkQueue; Cloudreve.Desktop.AddDriveWindow; Cloudreve.Desktop.Step; Cloudreve.Desktop.BrandMark; Cloudreve.Desktop.DesktopFiles; Cloudreve.Desktop.DesktopLog; Cloudreve.Desktop.DesktopLogin; Cloudreve.Desktop.DesktopPreferences; Cloudreve.Desktop.DesktopText; Cloudreve.Desktop.DownloadPartial; Cloudreve.Desktop.DriveClient; Cloudreve.Desktop.DriveProfiles; Cloudreve.Desktop.FileSliceContent; Cloudreve.Desktop.DirectoryCheckFailure; Cloudreve.Desktop.FolderPairStore; Cloudreve.Desktop.ConflictChoice; Cloudreve.Desktop.PairScanAttempt; Cloudreve.Desktop.FolderPairSync; Cloudreve.Desktop.IgnoreRulesWindow; Cloudreve.Desktop.LegacyVolumeIds; Cloudreve.Desktop.LoginItemStatus; Cloudreve.Desktop.ILoginItemService; Cloudreve.Desktop.MacLoginItem; Cloudreve.Desktop.MacTray; Cloudreve.Desktop.MountedDrive; Cloudreve.Desktop.PairIgnoreRules; Cloudreve.Desktop.RemoteVersionFailure; Cloudreve.Desktop.PairInventory; Cloudreve.Desktop.PairWake; Cloudreve.Desktop.Program; Cloudreve.Desktop.DesktopApp; Cloudreve.Desktop.SessionFileStore; Cloudreve.Desktop.SettingsWindow; Cloudreve.Desktop.ScanPhase; Cloudreve.Desktop.SyncActivity; Cloudreve.Desktop.SharedState; Cloudreve.Desktop.SyncAction; Cloudreve.Desktop.SyncDecision; Cloudreve.Desktop.TransferQueue; Cloudreve.Desktop.TransferFiles; Cloudreve.Desktop.UiLanguage; Cloudreve.Desktop.UiText; Cloudreve.Desktop.TrExtension; Cloudreve.Desktop.UploadCipher; Cloudreve.Desktop.WorkspaceHost

**Emerged in:** 9988b33bb5

**How:** Commit 9988b33bb5 ("Align desktop windows and menu bar with the Windows client") replaced WorkspaceWindow and PreferencesMenu with separate window and helper types: ActivityWindow, AddDriveWindow (with its nested Step enum), BrandMark, DesktopFiles, DesktopText, MacTray, MountedDrive and SettingsWindow. That took Cloudreve.Desktop from 27 non-record types to 34, past the 30-type limit. Later commits kept adding types until it reached the 46 that were reported.

**Timeline:**

- `78d6b05e90`: Initial macOS client created the Cloudreve.Desktop project with its first types (DriveClient, Program/DesktopApp, etc.).
- `d40ed7f424`: Added folder pairing and two-way sync decision types (FolderPair store, SyncDecision/SyncAction).
- `156d13fe8b`: Added background folder sync types (FolderPairSync, PairInventory). The component had 15 types by 6af2fdadc0.
- `d01e26ffd4`: Windows-parity expansion added DesktopPreferences, DriveProfiles, ConflictChoice, LoginItemStatus, MacLoginItem, PairIgnoreRules, PairWake, PreferencesMenu, SyncActivity, UiLanguage, UiText, TrExtension, UploadCipher and WorkspaceHost, bringing the count to 27.
- `9988b33bb5`: Added ActivityWindow, AddDriveWindow+Step, BrandMark, DesktopFiles, DesktopText, MacTray, MountedDrive and SettingsWindow, and removed WorkspaceWindow and PreferencesMenu. The count reached 34 (≥30), so the smell emerged.
- `e6b7dfb804`: Added AdaptiveTransfers (later renamed AdaptiveWorkQueue in 6398ded9fc) and the nested SharedState class (36).
- `7de08dbb35`: Added IgnoreRulesWindow (37).
- `8b69fc287f`: Added DownloadPartial, TransferQueue and TransferFiles for resumable transfers (40).
- `ea4c1896d4`: Added the ILoginItemService interface (41).
- `b2b3b14252`: Added the RemoteVersionFailure enum (42).
- `ec9112c6ab`: Added the ScanPhase enum and the PairScanAttempt class for per-drive scan status (44).
- `135e518f0e`: Added LegacyVolumeIds and the DirectoryCheckFailure enum (46, the reported count).

## 2. Feature Concentration in Cloudreve.Sync (Cloudreve.Desktop)

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [NodeKind' MacFile' AttributeList' TypeBuffer' IdentityBuffer' UuidBytes' VolumeBuffer' ContentVersionBuffer' DirectoryChangeResult]' [FailureLog]. LCC (Lack of Component Cohesion) = 0'2

**Classes:** Cloudreve.Sync.NodeKind; Cloudreve.Sync.DirectoryChangeResult; Cloudreve.Sync.MacFile; Cloudreve.Sync.AttributeList; Cloudreve.Sync.TypeBuffer; Cloudreve.Sync.IdentityBuffer; Cloudreve.Sync.UuidBytes; Cloudreve.Sync.VolumeBuffer; Cloudreve.Sync.ContentVersionBuffer; Cloudreve.Sync.FailureLog

**Emerged in:** 139bc37ebf

**How:** Commit 139bc37ebf ("Skip idle folder scans and improve sync failure diagnostics") added FailureLog.cs, a Serilog diagnostics helper that depends on none of the MacFile-related types, and none of them depend on it. Cloudreve.Sync then had 10 types in 2 independent groups (MacFile cluster + FailureLog), so LCC = 2/10 = 0.2. Before this commit the MacFile cluster was the only group, so LCC was 0.

**Timeline:**

- `78d6b05e90`: Initial commit created Cloudreve.Sync with MacFile.cs (NodeKind, MacFile and the attribute/identity buffer structs), all one connected group.
- `135e518f0e`: Extended MacFile.cs with DirectoryChangeResult, UuidBytes and VolumeBuffer for volume identities and directory changes. The MacFile group grew to 9 types and was still the only group.
- `139bc37ebf`: Added the standalone FailureLog static class, which shares no dependencies with the MacFile types. It became a second group, making LCC 0.2, and the smell emerged.

## 3. Feature Concentration in Cloudreve.Sync (Cloudreve.Sync)

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [FailureLog' SyncJson' SyncEngine' NodeKind' MacFile' SyncResult]' [DirectoryChangeResult]' [AttributeList]' [TypeBuffer]' [IdentityBuffer]' [UuidBytes]' [VolumeBuffer]' [ContentVersionBuffer]' [Program]. LCC (Lack of Component Cohesion) = 0'64

**Classes:** Cloudreve.Sync.FailureLog; Cloudreve.Sync.NodeKind; Cloudreve.Sync.DirectoryChangeResult; Cloudreve.Sync.MacFile; Cloudreve.Sync.AttributeList; Cloudreve.Sync.TypeBuffer; Cloudreve.Sync.IdentityBuffer; Cloudreve.Sync.UuidBytes; Cloudreve.Sync.VolumeBuffer; Cloudreve.Sync.ContentVersionBuffer; Cloudreve.Sync.SyncResult; Cloudreve.Sync.SyncJson; Cloudreve.Sync.Program; Cloudreve.Sync.SyncEngine

**Emerged in:** 78d6b05e90

**How:** The smell was already there in the initial import 78d6b05e90, which created Cloudreve.Sync with 8 types. Program.cs held SyncResult, SyncJson and Program; MacFile.cs held NodeKind, MacFile and its private P/Invoke structs AttributeList and TypeBuffer; SyncEngine.cs held SyncEngine. As in the analyzed version, the tool links no other type of the component to AttributeList, TypeBuffer or Program, so they likely form groups of their own next to the sync core (SyncEngine, SyncResult, SyncJson, MacFile, NodeKind). That gives about 4 groups out of 8 types, LCC ≈ 0.5, above both thresholds (more than 5 types, LCC at least 0.2).

**Timeline:**

- `78d6b05e90`: Initial import creates Cloudreve.Sync with 8 types: Program, SyncResult, SyncJson, SyncEngine, MacFile, NodeKind and the native interop structs AttributeList and TypeBuffer nested in MacFile. The interop structs and Program are not connected to the sync core, so the component already has several groups (LCC ≈ 0.5). The smell is present from the start.
- `d01e26ffd4`: Adds the private interop struct IdentityBuffer to MacFile. It is another type with no dependency link to the other types of the component, so it adds one more separate group.
- `e6b7dfb804`: Adds ContentVersionBuffer (and the ContentVersion record) to MacFile for adaptive sync. ContentVersionBuffer becomes another single-type group.
- `135e518f0e`: For keeping sync running across remounts and directory changes, adds the enum DirectoryChangeResult and the interop structs UuidBytes and VolumeBuffer (plus the VolumeIdentity record) to MacFile.cs. Each forms its own group, which pushes LCC up further.
- `139bc37ebf`: Adds FailureLog.cs, a static class for Serilog diagnostics on sync failures. The tool puts it in the main group. This brings the component to its analyzed state: 14 types in 9 groups, LCC = 0.64.

## 4. Feature Concentration in Cloudreve.Sync.Tests (Cloudreve.Sync.Tests)

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [AdaptiveTransfersTests]' [DesktopLogTests]' [DriveProfilesTests]' [DriveProtocolTests' Handler]' [FolderPairSyncTests' GatedBaseline' Site]' [PairWakeTests]' [SessionFileStoreTests]' [SyncActivityTests]' [SyncDecisionTests]' [SyncTests]' [DesktopLanguageCollection]' [UiLanguageTests' TestApplication' WindowTests' LoginItemStub' Transport]' [UploadCipherTests]' [SelfRegisteredExtensions]. LCC (Lack of Component Cohesion) = 0'67

**Classes:** Cloudreve.Sync.Tests.AdaptiveTransfersTests; Cloudreve.Sync.Tests.DesktopLogTests; Cloudreve.Sync.Tests.DriveProfilesTests; Cloudreve.Sync.Tests.DriveProtocolTests; Cloudreve.Sync.Tests.Handler; Cloudreve.Sync.Tests.FolderPairSyncTests; Cloudreve.Sync.Tests.GatedBaseline; Cloudreve.Sync.Tests.Site; Cloudreve.Sync.Tests.PairWakeTests; Cloudreve.Sync.Tests.SessionFileStoreTests; Cloudreve.Sync.Tests.SyncActivityTests; Cloudreve.Sync.Tests.SyncDecisionTests; Cloudreve.Sync.Tests.SyncTests; Cloudreve.Sync.Tests.DesktopLanguageCollection; Cloudreve.Sync.Tests.UiLanguageTests; Cloudreve.Sync.Tests.UploadCipherTests; Cloudreve.Sync.Tests.TestApplication; Cloudreve.Sync.Tests.WindowTests; Cloudreve.Sync.Tests.LoginItemStub; Cloudreve.Sync.Tests.Transport; Cloudreve.Sync.Tests.SelfRegisteredExtensions

**Emerged in:** 78d6b05e90

**How:** The smell was already there in the initial import 78d6b05e90, the commit that created the test project. It added 7 types: DesktopLogTests, DriveProtocolTests with its nested Handler, SyncTests, TestApplication, and WindowTests with its nested DirectoryHandler. These form at least 4 unrelated groups ({DesktopLogTests}, {DriveProtocolTests, Handler}, {SyncTests}, {WindowTests and its helpers}), giving LCC ≥ 4/7 ≈ 0.57, well above 0.2. That is because each test class exercises a different feature of the production code and none uses another.

**Timeline:**

- `78d6b05e90`: Created the Cloudreve.Sync.Tests project with 7 types: DesktopLogTests, DriveProtocolTests plus its private Handler, SyncTests, TestApplication, and WindowTests plus its private DirectoryHandler. These are independent groups, so the smell was present from this first commit.
- `d40ed7f424`: Added SyncDecisionTests, another standalone group for the two-way sync decisions.
- `156d13fe8b`: Added FolderPairSyncTests with its private Site HTTP handler, a new group for folder-pair sync.
- `6af2fdadc0`: Added SessionFileStoreTests, a new independent group for session file storage.
- `d01e26ffd4`: Added DriveProfilesTests, PairWakeTests, SyncActivityTests, UploadCipherTests and UiLanguageTests with DesktopLanguageCollection. Each is a separate feature group, which made the concentration much worse. The diff summary also shows DesktopLogTests.cs changed here.
- `e6b7dfb804`: Added AdaptiveTransfersTests, a further independent group for adaptive transfer scheduling.
- `6398ded9fc`: Added the nested GatedBaseline helper inside FolderPairSyncTests (present at 6398ded9fc but absent at 8b69fc287f).
- `ea4c1896d4`: Added the nested LoginItemStub inside WindowTests for the launch-at-login switch. This adds to the window-tests group. Between d01e26ffd4 and 8b69fc287f, WindowTests' nested DirectoryHandler was replaced by a Transport handler; I did not pin down the exact commit.
