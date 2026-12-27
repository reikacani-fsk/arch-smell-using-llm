# Refactoring of the architectural smells of 799953468/cloudreve-client

I split Cloudreve.Desktop by layer. The 17 shell types (Program/DesktopApp, WorkspaceHost, MountedDrive, the windows and their AXAML, BrandMark, DesktopText/TrExtension, DesktopFiles, MacTray, the login item) moved to the new namespace Cloudreve.Desktop.App under src/Cloudreve.Desktop/App. The 29 sync-core types stay in Cloudreve.Desktop. App depends only on the core and MacFile, and the core does not depend on App. I also reorganised the code both projects share: MacFile (with NodeKind) now lives in Cloudreve.Sync.FileSystem and FailureLog in Cloudreve.Sync.Diagnostics. The MacFile functions only the desktop uses (identity, volume, content generation, directory changes, DirectoryChangeResult) moved into a partial file that only the Desktop project compiles, so the Cloudreve.Sync tool no longer builds them. I split the test project into namespaces that follow the code under test (App, Pairs, Drive, Settings, plus the root for the Cloudreve.Sync tool tests and the shared xunit collection definition), each with at most 5 types. The build succeeds. Every test failure I could see in the cut-off output is a macOS-only problem on the Windows test host (`libSystem.B.dylib` cannot be loaded, `PlatformNotSupportedException`), the kind of failure that already existed; I could not see the pass/fail totals.

## 1. God Component in Cloudreve.Desktop (Cloudreve.Desktop): fixed

**Designite:** The tool detected the smell in this component because the component contains high number of classes. Number of classes in the component are: 46

**Refactorings:** Split Component; Move Class

- Moved ActivityWindow (plus the ScanRow and WaitingRow records), AddDriveWindow (with Step), SettingsWindow, IgnoreRulesWindow and BrandMark (.cs and .axaml) to src/Cloudreve.Desktop/App with namespace Cloudreve.Desktop.App; updated x:Class and xmlns:d="using:Cloudreve.Desktop.App" in the AXAML
- Moved Program/DesktopApp, WorkspaceHost, MountedDrive, DesktopFiles, MacTray and MacLoginItem/ILoginItemService/LoginItemStatus to Cloudreve.Desktop.App
- Moved DesktopText to Cloudreve.Desktop.App and moved TrExtension (an XAML markup extension) out of UiText.cs into the same file
- Kept the sync core (FolderPairSync, PairInventory, TransferQueue, DriveClient, the stores, UiText, DesktopLog, …) in Cloudreve.Desktop
- Updated the tests to use `using Cloudreve.Desktop.App`

**Rationale:** Cloudreve.Desktop had 46 types. It now has 29 sync-core types: all one connected group, LCC 0, with at least 2 public methods so there is no Ambiguous Interface. Cloudreve.Desktop.App has 17 types and 3 groups (BrandMark is only used from XAML and TrExtension is unused, so each forms its own group), LCC 0.18, below 0.2. App depends on the core and on Cloudreve.Sync.FileSystem, and nothing in the core names an App type, so no cycle is created. App is unstable (only tests depend on it), so it only depends on more stable components. UiText deliberately stays in the core: many core methods call both MacFile and UiText, and a separate localisation component would have created Scattered Functionality. Behaviour is unchanged: only namespaces and file locations changed, the resource LogicalNames and avares paths are absolute, and extension methods (WriteFailure) are still found from the enclosing namespace. Trade-off: the UI integration tests (WindowTests) call both WorkspaceHost (App) and SessionFileStore/SyncActivity (core), so Designite will probably report a Scattered Functionality {Cloudreve.Desktop, Cloudreve.Desktop.App} in Cloudreve.Sync.Tests.App. Any split of the 46-type component would cause this without changing what the tests do.

## 2. Feature Concentration in Cloudreve.Sync (Cloudreve.Desktop): renamed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [NodeKind' MacFile' AttributeList' TypeBuffer' IdentityBuffer' UuidBytes' VolumeBuffer' ContentVersionBuffer' DirectoryChangeResult]' [FailureLog]. LCC (Lack of Component Cohesion) = 0'2

**Refactorings:** Split Component; Move Class

- Moved MacFile and NodeKind to the namespace Cloudreve.Sync.FileSystem (src/Cloudreve.Sync/FileSystem/MacFile.cs)
- Moved FailureLog to the namespace Cloudreve.Sync.Diagnostics (src/Cloudreve.Sync/Diagnostics/FailureLog.cs)
- Updated the Compile links in Cloudreve.Desktop.csproj and the using directives in the Desktop core

**Rationale:** In the Desktop project the shared namespace Cloudreve.Sync held two unrelated concerns: macOS file-system primitives (MacFile with its structs and enums) and failure-log diagnostics (FailureLog), so LCC was 0.2. Each concern now has its own namespace. FileSystem (9 types in the Desktop build) is one group around MacFile, Diagnostics has 1 type, and the Desktop project no longer has a Cloudreve.Sync namespace. Both new namespaces depend on nothing (I = 0), so the core, which is the more stable side, depends only on fully stable components. The code itself is unchanged.

## 3. Feature Concentration in Cloudreve.Sync (Cloudreve.Sync): fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [FailureLog' SyncJson' SyncEngine' NodeKind' MacFile' SyncResult]' [DirectoryChangeResult]' [AttributeList]' [TypeBuffer]' [IdentityBuffer]' [UuidBytes]' [VolumeBuffer]' [ContentVersionBuffer]' [Program]. LCC (Lack of Component Cohesion) = 0'64

**Refactorings:** Split Component; Move Method

- Moved MacFile/NodeKind to Cloudreve.Sync.FileSystem and FailureLog to Cloudreve.Sync.Diagnostics (shared with smell 2)
- Moved the desktop-only MacFile members (ChangeDirectoryEntry, ReadVolumeIdentity, GetContentVersion, Identity, FormatIdentity, their LibraryImports and the IdentityBuffer, UuidBytes, VolumeBuffer and ContentVersionBuffer structs) and DirectoryChangeResult into the partial file src/Cloudreve.Desktop/Sync/FileSystem/MacFile.Identity.cs, which only the Desktop project compiles
- Added using directives for the new namespaces in SyncEngine.cs and Program.cs

**Rationale:** Cloudreve.Sync in the Sync project mixed the sync tool (Program, SyncEngine, SyncResult, SyncJson), diagnostics and the shared native file layer, including about 120 lines of P/Invoke the tool never calls. It now holds only the tool's 4 types. Its file-system namespace has the 4 types the tool actually uses (MacFile, NodeKind, AttributeList, TypeBuffer), and Diagnostics has 1. With no more than 5 types per namespace, Feature Concentration cannot apply, even if Designite again misses dependencies of the types compiled into both projects. The Desktop build still compiles both MacFile parts as one partial class, so its behaviour is unchanged. Cloudreve.Sync now depends on FileSystem and Diagnostics, which are both stable, and only the tests depend on it.

## 4. Feature Concentration in Cloudreve.Sync.Tests (Cloudreve.Sync.Tests): fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [AdaptiveTransfersTests]' [DesktopLogTests]' [DriveProfilesTests]' [DriveProtocolTests' Handler]' [FolderPairSyncTests' GatedBaseline' Site]' [PairWakeTests]' [SessionFileStoreTests]' [SyncActivityTests]' [SyncDecisionTests]' [SyncTests]' [DesktopLanguageCollection]' [UiLanguageTests' TestApplication' WindowTests' LoginItemStub' Transport]' [UploadCipherTests]' [SelfRegisteredExtensions]. LCC (Lack of Component Cohesion) = 0'67

**Refactorings:** Split Component; Move Class

- Moved UiLanguageTests and WindowTests (with TestApplication, LoginItemStub, Transport) to Cloudreve.Sync.Tests.App (tests/…/App)
- Moved FolderPairSyncTests (with GatedBaseline, Site), SyncDecisionTests and PairWakeTests to Cloudreve.Sync.Tests.Pairs
- Moved DriveProtocolTests (with Handler), UploadCipherTests, AdaptiveTransfersTests and SyncActivityTests to Cloudreve.Sync.Tests.Drive
- Moved DesktopLogTests, DriveProfilesTests and SessionFileStoreTests to Cloudreve.Sync.Tests.Settings
- Moved DesktopLanguageCollection out of UiLanguageTests.cs into its own file in the root namespace, next to SyncTests and the generated SelfRegisteredExtensions

**Rationale:** The single test namespace had 21 types in 14 unrelated groups (LCC 0.67). Each test namespace now covers one area of the code under test: the desktop shell, folder-pair sync, the drive protocol and transfers, local settings/stores, and in the root the Cloudreve.Sync tool plus assembly-wide test infrastructure. Each has 5 types or fewer, so Feature Concentration does not apply, and no namespace has exactly one public method. Only namespaces, using directives and file locations changed; test bodies and assertions are unchanged, and the xunit collection is still matched by its name.

## 5. Scattered Functionality in Cloudreve.Sync.Tests (Cloudreve.Sync.Tests): renamed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: Cloudreve.Sync' Cloudreve.Desktop

**Refactorings:** none

- No dedicated change. MacFile's component is now Cloudreve.Sync.FileSystem, and the MacFile-calling tests are now in Cloudreve.Sync.Tests.Pairs (FolderPairSyncTests) and Cloudreve.Sync.Tests.Settings (DesktopLogTests)

**Rationale:** The cause is that several test methods check the desktop sync core (FolderPairStore, PairInventory, DesktopPreferences, DesktopLog) against values they compute directly with MacFile (Identity, ReadVolumeIdentity, GetContentVersion, NormalizeSystemPath). Removing it would mean replacing those MacFile calls, which are part of the assertions, or hiding them behind a test-local wrapper. The rules forbid both. Merging MacFile into the Desktop core would either duplicate the shared native code for the Sync tool or push the core back over the God Component limit. The DesktopLogTests method is now the only such method in its namespace, so it no longer contributes. The three FolderPairSyncTests methods in Cloudreve.Sync.Tests.Pairs still each call {Cloudreve.Sync.FileSystem, Cloudreve.Desktop}, so this is the same smell under new names and remains.

## New smells

- Unstable Dependency in Cloudreve.Sync.Tests (Cloudreve.Sync.Tests): The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): Cloudreve.Sync
- Scattered Functionality in Cloudreve.Sync.Tests.App (Cloudreve.Sync.Tests): The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: Cloudreve.Desktop.App' Cloudreve.Desktop
