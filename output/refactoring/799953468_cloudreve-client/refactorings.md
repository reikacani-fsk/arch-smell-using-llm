# Refactoring of the architectural smells of 799953468/cloudreve-client

Split the 46-type Cloudreve.Desktop namespace into the Avalonia shell (Cloudreve.Desktop, 17 types) and a new Cloudreve.Desktop.Core (29 types: folder-pair sync engine, Cloudreve drive client, login, local session/profile/preference stores, desktop log and UI text). Core never references the shell, so dependencies only point UI → Core → Platform/Diagnostics. The two files compiled into both executables moved out of Cloudreve.Sync: MacFile.cs is now in Cloudreve.Platform and FailureLog.cs in Cloudreve.Diagnostics. Cloudreve.Sync therefore holds only the CLI (SyncEngine, SyncResult, SyncJson, Program). The test namespace was split by area: Transfers, FolderPairs, Settings and Activity under Cloudreve.Sync.Tests, the CLI tests in the root namespace, and the window/language tests in Cloudreve.Desktop, the namespace of the shell they exercise. Two small structural test changes go with it: a shared collection-name constant, and a LocalVolume probe used by three folder-pair tests. Files were re-namespaced in place rather than physically moved, to avoid any transcription risk in the many localized string literals. The build succeeds, and the failures in the test run are the same macOS-only platform failures as before; the test output was cut off both times, so totals were not compared one by one.

## 1. God Component in Cloudreve.Desktop (Cloudreve.Desktop): fixed

**Designite:** The tool detected the smell in this component because the component contains high number of classes. Number of classes in the component are: 46

**Refactorings:** Split Component; Extract Component; Move Class

- Changed the namespace of AdaptiveWorkQueue, DesktopLog, DesktopLogin, DesktopPreferences, DownloadPartial, DriveClient (DriveClient.cs, DriveMutations.cs, DriveUpload.cs), DriveProfiles, FileSliceContent, FolderPairStore/DirectoryCheckFailure (FolderPair.cs), FolderPairSync/ConflictChoice/PairScanAttempt (four FolderPairSync files), LegacyVolumeIds, PairIgnoreRules, PairInventory/RemoteVersionFailure, PairWake, SessionFileStore, SyncActivity/ScanPhase/SharedState, SyncDecision/SyncAction, TransferQueue/TransferFiles, UiText/UiLanguage and UploadCipher from Cloudreve.Desktop to the new Cloudreve.Desktop.Core (29 types, one connected group because nearly every type uses UiText and FolderPairSync uses the rest).
- Moved TrExtension (an Avalonia markup extension) out of UiText.cs into a new file, src/Cloudreve.Desktop/TrExtension.cs, in Cloudreve.Desktop, so that Core holds no XAML types and stays below 30 types.
- Added `using Cloudreve.Desktop.Core;` to the shell files (ActivityWindow, AddDriveWindow, DesktopFiles, DesktopText, IgnoreRulesWindow, MountedDrive, Program, SettingsWindow, WorkspaceHost) and to the tests; replaced `Cloudreve.Sync.MacFile` in WorkspaceHost with `MacFile` and `using Cloudreve.Platform`.
- Kept all windows, BrandMark, DesktopText, the MacOS tray/login-item types, MountedDrive, WorkspaceHost and Program/DesktopApp in Cloudreve.Desktop (17 types), so the axaml x:Class and xmlns:d="using:Cloudreve.Desktop" references stay valid.

**Rationale:** The god component mixed the Avalonia shell with the whole non-UI service layer. Now Cloudreve.Desktop has 17 types and Cloudreve.Desktop.Core has 29, both under 30. No Core type names a shell type, so the only new dependency is Cloudreve.Desktop → Cloudreve.Desktop.Core: no cycle. Instability: Core uses only MacFile, NodeKind, DirectoryChangeResult and FailureLog (I≈0.1); the shell is used by no other component (I=1). Both are cohesive: Core is one group, and the shell has 3 groups (main, BrandMark, TrExtension; the last two are referenced only from XAML or not at all), LCC 3/17=0.18. UiText had to go into Core rather than a separate localization component: many methods call MacFile and UiText together, and putting them in different components would create Scattered Functionality. Only namespaces and using directives changed; resource names are explicit LogicalNames and JSON formats do not depend on namespaces, so behaviour is unchanged.

## 2. Feature Concentration in Cloudreve.Sync (Cloudreve.Desktop): fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [NodeKind' MacFile' AttributeList' TypeBuffer' IdentityBuffer' UuidBytes' VolumeBuffer' ContentVersionBuffer' DirectoryChangeResult]' [FailureLog]. LCC (Lack of Component Cohesion) = 0'2

**Refactorings:** Move Class

- Changed the namespace of FailureLog (src/Cloudreve.Sync/FailureLog.cs, linked into both projects) from Cloudreve.Sync to the new Cloudreve.Diagnostics.
- Updated DesktopLog (`using Cloudreve.Diagnostics`) and the CLI Program (`using Cloudreve.Diagnostics`).
- Changed the namespace of MacFile.cs (NodeKind, DirectoryChangeResult, MacFile and its nested interop structs) to Cloudreve.Platform, and updated every user (Core files, WorkspaceHost, SyncEngine, tests).

**Rationale:** In the desktop project the Cloudreve.Sync namespace held two unrelated groups: the native file interop cluster around MacFile, and the log-diagnostics helper FailureLog (LCC 2/10). FailureLog now sits alone in Cloudreve.Diagnostics, and the MacFile cluster sits in Cloudreve.Platform as one connected group (LCC 0). The desktop project no longer has a Cloudreve.Sync namespace. Both new namespaces depend on nothing in the solution (I=0), so every component may depend on them. Callers only changed using directives.

## 3. Feature Concentration in Cloudreve.Sync (Cloudreve.Sync): renamed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [FailureLog' SyncJson' SyncEngine' NodeKind' MacFile' SyncResult]' [DirectoryChangeResult]' [AttributeList]' [TypeBuffer]' [IdentityBuffer]' [UuidBytes]' [VolumeBuffer]' [ContentVersionBuffer]' [Program]. LCC (Lack of Component Cohesion) = 0'64

**Refactorings:** Move Class

- Moved the shared MacFile.cs types to Cloudreve.Platform and FailureLog to Cloudreve.Diagnostics (same change as smell 2).
- Added `using Cloudreve.Platform;` to SyncEngine.cs and `using Cloudreve.Diagnostics;` to the CLI Program.cs.

**Rationale:** The CLI's Cloudreve.Sync namespace mixed the CLI (Program, SyncJson, SyncResult, SyncEngine) with the shared interop and diagnostics code, which Designite saw as many unrelated groups. It now holds only the 4 CLI types, which use each other, so Feature Concentration (more than 5 types) cannot apply. It depends on Cloudreve.Platform and Cloudreve.Diagnostics (I=0) and is used only by SyncTests, so no unstable dependency or cycle appears. Remaining risk: Designite reported this smell because it missed dependencies inside the CLI project's copy of the linked MacFile.cs. If it repeats that error, it may now flag Cloudreve.Platform in the CLI project instead; by the stated rules that namespace is one connected group.

## 4. Feature Concentration in Cloudreve.Sync.Tests (Cloudreve.Sync.Tests): fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [AdaptiveTransfersTests]' [DesktopLogTests]' [DriveProfilesTests]' [DriveProtocolTests' Handler]' [FolderPairSyncTests' GatedBaseline' Site]' [PairWakeTests]' [SessionFileStoreTests]' [SyncActivityTests]' [SyncDecisionTests]' [SyncTests]' [DesktopLanguageCollection]' [UiLanguageTests' TestApplication' WindowTests' LoginItemStub' Transport]' [UploadCipherTests]' [SelfRegisteredExtensions]. LCC (Lack of Component Cohesion) = 0'67

**Refactorings:** Split Component; Consolidate Duplicate Logic

- Moved DriveProtocolTests (with Handler), UploadCipherTests and AdaptiveTransfersTests to Cloudreve.Sync.Tests.Transfers.
- Moved FolderPairSyncTests (with GatedBaseline and Site) and SyncDecisionTests to Cloudreve.Sync.Tests.FolderPairs.
- Moved DriveProfilesTests, SessionFileStoreTests and DesktopLogTests to Cloudreve.Sync.Tests.Settings.
- Moved PairWakeTests and SyncActivityTests to Cloudreve.Sync.Tests.Activity.
- Moved WindowTests (with TestApplication, LoginItemStub, Transport), UiLanguageTests and DesktopLanguageCollection to the namespace Cloudreve.Desktop of the shell they exercise.
- Replaced the string "Desktop language" repeated in three attributes with the constant DesktopLanguageCollection.Name, used by the CollectionDefinition and both Collection attributes; the value is unchanged.
- Left SyncTests (tests of the CLI SyncEngine) in Cloudreve.Sync.Tests.

**Rationale:** One test namespace held 21 unrelated test types (14 groups, LCC 0.67). Each new test namespace covers one area of the product. Each has at most 5 types, except the window/language tests: those are 6 types, and the shared collection constant connects them into one group. So no Feature Concentration remains. The test namespaces depend only on Core, Platform, the shell or the CLI, all at least as stable as themselves, and not on each other. The collection name has the same value, so test grouping and the disabled parallelization behave exactly as before.

## 5. Scattered Functionality in Cloudreve.Sync.Tests (Cloudreve.Sync.Tests): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: Cloudreve.Sync' Cloudreve.Desktop

**Refactorings:** Extract Class; Move Class

- Added the test class Cloudreve.Sync.Tests.FolderPairs.LocalVolume, whose IdentityOf, VolumeOf and ContentVersionOf return what MacFile reports for a path.
- Replaced MacFile.Identity, MacFile.ReadVolumeIdentity and MacFile.GetContentVersion in SyncsEditsAndRecognizesMovesAfterLegacyVolumeIdChanges, DoesNotRebindAnotherPersistentVolumeEvenWhenObjectNumbersMatch and ReusesVerifiedDigestAfterRestartWithoutOpeningTheFile with the LocalVolume calls; the compared values and the skip conditions are the same.
- Moved the window/language tests into the Cloudreve.Desktop namespace (see smell 4), so their calls to the shell are not calls to another component.
- Changed DesktopLogTests to use `MacFile` from Cloudreve.Platform; it is now the only method in Cloudreve.Sync.Tests.Settings that calls the platform layer and Core together.

**Rationale:** Several test methods called the native file layer (then Cloudreve.Sync) and the desktop pair logic (Cloudreve.Desktop) together. The folder-pair tests now call Core directly and read volume facts through one LocalVolume helper in their own namespace, so each test method calls only Core. The helper's methods call only Cloudreve.Platform. The single remaining mixed method in Settings is one method, below the two needed for the smell. The split of Cloudreve.Desktop would otherwise have created a new instance of this smell: window tests that seed sessions and activity through Core and drive the windows through the shell. That is avoided by placing those tests in the shell's own namespace, where shell calls are internal and each method calls only Core. This relies on Designite treating same-named namespaces in different projects as one component, as its dependency rules say. No assertion was changed, and the test project still depends on Platform, Core and the shell as before.

## New smells

- Unstable Dependency in Cloudreve.Sync.Tests (Cloudreve.Sync.Tests): The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): Cloudreve.Sync
- Scattered Functionality in Cloudreve.Desktop (Cloudreve.Sync.Tests): The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: Cloudreve.Desktop' Cloudreve.Desktop.Core
