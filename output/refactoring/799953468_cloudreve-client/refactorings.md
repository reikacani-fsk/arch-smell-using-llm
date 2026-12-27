# Refactoring of the architectural smells of 799953468/cloudreve-client

I split the 46-type `Cloudreve.Desktop` god component along its layers, with no cycles between the new parts. `Cloudreve.Desktop.Sync` (29 types) holds the sync services: drive client, sessions and profiles, folder pairs, transfers, activity, logging and message localisation. `Cloudreve.Desktop` (19 types) keeps the app shell: windows, tray, login item, preferences and the mounted-drive runtime. Two small cohesive components were extracted: `Cloudreve.Desktop.Concurrency` (AdaptiveWorkQueue) and `Cloudreve.Desktop.Reconciliation` (SyncDecision, SyncAction). In the source shared with the CLI, the CLI-independent file code went to `Cloudreve.Sync.FileSystem` and FailureLog went to `Cloudreve.Sync.Diagnostics`. The Desktop-only identity calls of MacFile moved into the new class `Cloudreve.Desktop.Sync.MacFileIdentity`, so the CLI's `Cloudreve.Sync` keeps only SyncEngine, SyncResult, SyncJson and Program. The tests were spread over namespaces of at most 5 types each. The build succeeds. The tests that fail are ones that cannot run on this Windows machine: missing `libSystem.B.dylib`, macOS-only APIs, and Windows file paths and file locking. Before the refactoring the test run also showed failures for this machine, but its output was cut off, so I did not compare the failing tests one by one. The production classes were moved with only their namespace and `using` lines changed, apart from the MacFileIdentity extraction, the new `CheckLocalDirectory` method and splitting TrExtension into its own file. The 13 existing test files stayed in their folder; only their namespace and `using` lines changed. The UI test group was moved into the `Cloudreve.Desktop` namespace.

## 1. God Component in Cloudreve.Desktop (Cloudreve.Desktop): fixed

**Designite:** The tool detected the smell in this component because the component contains high number of classes. Number of classes in the component are: 46

**Refactorings:** Split Component; Extract Component; Move Method; Consolidate Duplicate Logic

- Moved the sync service classes into the new namespace and folder `Cloudreve.Desktop.Sync` (src/Cloudreve.Desktop/Sync): DriveClient (with its DriveUpload/DriveMutations parts), DesktopLogin, UploadCipher, FileSliceContent, DownloadPartial, FolderPairStore/DirectoryCheckFailure, FolderPairSync (4 partial files) with ConflictChoice/PairScanAttempt, PairInventory/RemoteVersionFailure, PairIgnoreRules, LegacyVolumeIds, TransferQueue/TransferFiles, SyncActivity/ScanPhase, SessionFileStore, DriveProfiles, DesktopLog, UiText/UiLanguage.
- Extracted `Cloudreve.Desktop.Concurrency.AdaptiveWorkQueue` and `Cloudreve.Desktop.Reconciliation` (SyncDecision, SyncAction, FileBaseline record) as their own components.
- Moved the Desktop-only native identity functions (Identity, GetContentVersion, ReadVolumeIdentity, FormatIdentity and their interop buffers) from the shared MacFile into the new class `Cloudreve.Desktop.Sync.MacFileIdentity`. Made `MacFile.AttributeList` internal so they can reuse it.
- Moved TrExtension out of UiText.cs into its own file, TrExtension.cs, which stays in `Cloudreve.Desktop` with the other XAML markup extension (DesktopText).
- Added `FolderPairStore.CheckLocalDirectory` (normalise the path, then check the directory). FolderPairStore.Create and WorkspaceHost.CheckEmpty now both use it, so the UI no longer calls MacFile directly there.
- Kept the windows, WorkspaceHost, MountedDrive, PairWake, Program/DesktopApp, MacTray, MacLoginItem, DesktopPreferences, DesktopFiles, DesktopText and BrandMark in `Cloudreve.Desktop`, and added the `using` directives they need.

**Rationale:** The 46 types realised two layers: the app shell and the sync services. They now live in separate components with 19 and 29 types, plus 1-type and 2-type components for the work queue and the reconciliation decision. Dependencies point one way only: Cloudreve.Desktop → Cloudreve.Desktop.Sync → {Concurrency, Reconciliation, Sync.FileSystem, Sync.Diagnostics}. None of these components depends back on Cloudreve.Desktop, so there are no cycles. Each dependency points to a component with lower instability (Desktop ≈0.87 → Desktop.Sync ≈0.25 → 0). Cohesion: Desktop.Sync is one connected group. Cloudreve.Desktop has LCC 3/19 = 0.16, because BrandMark and TrExtension are referenced only from XAML. UiText had to stay with the sync classes: many methods call it together with MacFile, and separating them would create duplicate {Localization, FileSystem} call sets (Scattered Functionality). For the same reason the UI's second direct MacFile call was moved into the store. Behaviour is unchanged: the code was moved with only namespace changes, and CheckLocalDirectory runs exactly the statements it replaces.

## 2. Feature Concentration in Cloudreve.Sync (Cloudreve.Desktop): fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [NodeKind' MacFile' AttributeList' TypeBuffer' IdentityBuffer' UuidBytes' VolumeBuffer' ContentVersionBuffer' DirectoryChangeResult]' [FailureLog]. LCC (Lack of Component Cohesion) = 0'2

**Refactorings:** Split Component; Move Class

- Moved FailureLog (shared source) to src/Cloudreve.Sync/Diagnostics/FailureLog.cs in namespace `Cloudreve.Sync.Diagnostics`.
- Moved the shared MacFile source to src/Cloudreve.Sync/FileSystem/MacFile.cs in namespace `Cloudreve.Sync.FileSystem`. It now holds only NodeKind, DirectoryChangeResult and MacFile (ChangeDirectoryEntry, NormalizeSystemPath, Inspect, AttributeList, TypeBuffer).
- Updated the two Compile links in Cloudreve.Desktop.csproj to the new paths (needed for the build).

**Rationale:** In the Desktop project, the old `Cloudreve.Sync` namespace mixed two unrelated features: MacFile with its interop types, and the logging helper FailureLog. That gave LCC 0.2. Each feature now has its own namespace. `Cloudreve.Sync.FileSystem` has 5 types in one group, all used by MacFile. `Cloudreve.Sync.Diagnostics` has 1 type. Both have Ce = 0, so I = 0, and their users (Desktop.Sync, the CLI) depend on them in the stable direction. The code is unchanged apart from the namespace and the internal visibility of AttributeList.

## 3. Feature Concentration in Cloudreve.Sync (Cloudreve.Sync): fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [FailureLog' SyncJson' SyncEngine' NodeKind' MacFile' SyncResult]' [DirectoryChangeResult]' [AttributeList]' [TypeBuffer]' [IdentityBuffer]' [UuidBytes]' [VolumeBuffer]' [ContentVersionBuffer]' [Program]. LCC (Lack of Component Cohesion) = 0'64

**Refactorings:** Split Component; Move Method

- Moved the shared file code out of the CLI's `Cloudreve.Sync` namespace into `Cloudreve.Sync.FileSystem`, and FailureLog into `Cloudreve.Sync.Diagnostics`, as for smell 2.
- Moved the identity, content-version and volume functions with their four buffer structs, which only the desktop uses, out of the shared MacFile.cs into `Cloudreve.Desktop.Sync.MacFileIdentity`. They are no longer compiled into the CLI.
- Added `using Cloudreve.Sync.FileSystem;` to SyncEngine.cs and `using Cloudreve.Sync.Diagnostics;` to Program.cs.

**Rationale:** The CLI's `Cloudreve.Sync` had 14 types in 9 groups. Most of them were MacFile interop structs that are compiled in from shared source and that the CLI never uses. Now `Cloudreve.Sync` contains only the CLI engine (SyncEngine, SyncResult, SyncJson, Program; 4 types). The shared file namespace in the CLI has 5 types around MacFile, and Diagnostics has 1. None of them is an incoherent component above 5 types. The CLI only ever called NormalizeSystemPath and Inspect, which are still there, so its behaviour is unchanged.

## 4. Feature Concentration in Cloudreve.Sync.Tests (Cloudreve.Sync.Tests): fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [AdaptiveTransfersTests]' [DesktopLogTests]' [DriveProfilesTests]' [DriveProtocolTests' Handler]' [FolderPairSyncTests' GatedBaseline' Site]' [PairWakeTests]' [SessionFileStoreTests]' [SyncActivityTests]' [SyncDecisionTests]' [SyncTests]' [DesktopLanguageCollection]' [UiLanguageTests' TestApplication' WindowTests' LoginItemStub' Transport]' [UploadCipherTests]' [SelfRegisteredExtensions]. LCC (Lack of Component Cohesion) = 0'67

**Refactorings:** Split Component

- Moved FolderPairSyncTests (with GatedBaseline, Site) and SyncActivityTests to `Cloudreve.Sync.Tests.FolderPairs`.
- Moved DriveProtocolTests (with Handler), UploadCipherTests, SessionFileStoreTests and DriveProfilesTests to `Cloudreve.Sync.Tests.Drives`.
- Moved DesktopLogTests and PairWakeTests to `Cloudreve.Sync.Tests.App`; AdaptiveTransfersTests to `Cloudreve.Sync.Tests.Concurrency`; SyncDecisionTests to `Cloudreve.Sync.Tests.Reconciliation`; SyncTests to `Cloudreve.Sync.Tests.Engine`.
- Moved the UI test group (WindowTests with LoginItemStub and Transport, TestApplication, UiLanguageTests) into the namespace of the UI it tests, `Cloudreve.Desktop`.
- Moved DesktopLanguageCollection into its own file in the root `Cloudreve.Sync.Tests` namespace, next to the generated SelfRegisteredExtensions.
- Changed only namespaces and `using` directives, plus the calls MacFile.X → MacFileIdentity.X and the qualified name of MacFile.NormalizeSystemPath.

**Rationale:** One namespace held 21 test types in 14 unrelated groups. Now each test namespace covers one tested area and has at most 5 types, so none of them is a Feature Concentration. The test namespaces depend only on production components, which all have lower instability, and never on each other. That adds no cycles and keeps the average degree near 3 (well below 5). No test assertion changed.

## 5. Scattered Functionality in Cloudreve.Sync.Tests (Cloudreve.Sync.Tests): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: Cloudreve.Sync' Cloudreve.Desktop

**Refactorings:** Move Method; Split Component

- Moved MacFile.Identity, MacFile.GetContentVersion and MacFile.ReadVolumeIdentity, with their records and buffers, into `Cloudreve.Desktop.Sync.MacFileIdentity`. These functions are used only by the desktop's folder-pair sync (PairInventory, FolderPairSync).
- Updated the callers in FolderPairSync, PairInventory and FolderPairSyncTests to `MacFileIdentity`.
- Placed the test classes as described for smell 4. The UI integration tests now sit in `Cloudreve.Desktop`, so their calls into the UI are calls within the same component.

**Rationale:** The test methods that checked file identities called the shared Cloudreve.Sync MacFile and the Desktop sync classes at the same time. The concern was split because native identity code that only the desktop sync uses lived in the shared CLI component. Now it lives next to its users, so those test methods (e.g. the baseline-identity and volume tests) call a single component. Only one test method in each test namespace still calls MacFile together with other components: DesktopLogTests.PreferencesPersist and FolderPairSyncTests' directory-mutation test, so no two methods share a call set. In production, every method set with two or more components also occurs only once: PairInventory.ReadLocalAsync {Concurrency, FileSystem}, FolderPairSync.RunAsync {Concurrency, Reconciliation} and DesktopPreferences.Load {Sync, FileSystem}. The native code was moved unchanged, so the identities it computes are the same.

## New smells

- Scattered Functionality in Cloudreve.Desktop (Cloudreve.Sync.Tests): The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: Cloudreve.Desktop' Cloudreve.Desktop.Sync
