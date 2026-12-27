# Refactoring of the architectural smells of 799953468/cloudreve-client

The code is the same as in my previous submission, and Designite finds 1 smell, down from 5. Smells 2, 3, 4 and 5 are removed and no new smell is introduced.

- **Shared native code (smells 2, 3):** MacFile (with NodeKind, DirectoryChangeResult and an internal AttributeList) is now in Cloudreve.Sync.FileSystem, and FailureLog is in Cloudreve.Sync.Diagnostics. Both projects still compile them from src/Cloudreve.Sync.
- **Desktop-only identity code (smell 5):** the identity, volume and content-generation functions are in the new class Cloudreve.Desktop.MacFileIdentity, which only the Desktop project compiles.
- **Tests (smell 4):** the test project is split into the namespaces App, Pairs, Drive, Settings and Engine, each with at most 5 types. The root namespace keeps the xunit collection definition and the generated entry point.

The God Component (smell 1, now 51 types) remains, and I found no way to remove it without another smell:
- Splitting the shell from the sync core gives a Scattered Functionality in the UI integration tests; Designite reported it when I tried.
- The only parts that could leave without cycles are a few leaf types. They are far too few to get under 30, and moving MacFileIdentity out brings smell 5 back.

The build succeeds. The test failures I could see are the same macOS/Windows host failures as before; I could not see the pass/fail totals because the output was cut off.

## 1. God Component in Cloudreve.Desktop (Cloudreve.Desktop): not_fixed

**Designite:** The tool detected the smell in this component because the component contains high number of classes. Number of classes in the component are: 46

**Refactorings:** none

- Tried splitting Cloudreve.Desktop into a sync core (29 types) and Cloudreve.Desktop.App (17 shell types). It produced a new Scattered Functionality {Cloudreve.Desktop, Cloudreve.Desktop.App} in the UI test namespace, so I reverted it
- Cloudreve.Desktop additionally holds MacFileIdentity and its 4 P/Invoke buffer structs (see smell 5), so it now has 51 types

**Rationale:** Left as a trade-off. WindowTests exercises the shell (WorkspaceHost and the windows) and the stores (SessionFileStore, DriveProfiles, FolderPairStore, TransferQueue, SyncActivity) in the same test methods. Those stores belong to the strongly connected sync core and cannot leave it without cycles, so any split below 30 types creates Scattered Functionality in the tests. The only types that could leave without cycles are dependency-free leaves (AdaptiveWorkQueue, SyncDecision/SyncAction, a few enums, the tray and login-item interop, BrandMark), about 13 types; that is too few, and splitting them off would scatter other call combinations. MacFileIdentity is also a leaf, but moving it out recreates smell 5. UiText cannot leave either, because many core methods call it together with MacFile. Every option creates at least as many smells as it removes.

## 2. Feature Concentration in Cloudreve.Sync (Cloudreve.Desktop): fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [NodeKind' MacFile' AttributeList' TypeBuffer' IdentityBuffer' UuidBytes' VolumeBuffer' ContentVersionBuffer' DirectoryChangeResult]' [FailureLog]. LCC (Lack of Component Cohesion) = 0'2

**Refactorings:** Split Component; Move Class

- Moved MacFile, NodeKind and DirectoryChangeResult to Cloudreve.Sync.FileSystem (src/Cloudreve.Sync/FileSystem/MacFile.cs, linked into the Desktop project)
- Moved FailureLog to Cloudreve.Sync.Diagnostics (src/Cloudreve.Sync/Diagnostics/FailureLog.cs)
- Updated the Compile links in Cloudreve.Desktop.csproj and the using directives of the Desktop types that use them

**Rationale:** The Desktop project's Cloudreve.Sync namespace mixed native file-system primitives and failure-log diagnostics (LCC 0.2). Each concern now has its own namespace with at most 5 types, and both depend on nothing (I = 0). The Desktop project no longer has a Cloudreve.Sync namespace. The code is unchanged.

## 3. Feature Concentration in Cloudreve.Sync (Cloudreve.Sync): fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [FailureLog' SyncJson' SyncEngine' NodeKind' MacFile' SyncResult]' [DirectoryChangeResult]' [AttributeList]' [TypeBuffer]' [IdentityBuffer]' [UuidBytes]' [VolumeBuffer]' [ContentVersionBuffer]' [Program]. LCC (Lack of Component Cohesion) = 0'64

**Refactorings:** Split Component; Move Method; Extract Class

- Moved MacFile/NodeKind/DirectoryChangeResult to Cloudreve.Sync.FileSystem and FailureLog to Cloudreve.Sync.Diagnostics
- Extracted the identity/volume/content-generation primitives from MacFile into Cloudreve.Desktop.MacFileIdentity, which only the Desktop project compiles and which reuses the now-internal MacFile.AttributeList
- Added using directives in SyncEngine.cs and Program.cs

**Rationale:** Cloudreve.Sync in the Sync project now holds only the tool's 4 types (Program, SyncEngine, SyncResult, SyncJson). Its FileSystem namespace has 5 types and Diagnostics has 1, so Feature Concentration cannot apply, and the tool no longer compiles P/Invoke code it never calls. Behaviour is unchanged.

## 4. Feature Concentration in Cloudreve.Sync.Tests (Cloudreve.Sync.Tests): fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [AdaptiveTransfersTests]' [DesktopLogTests]' [DriveProfilesTests]' [DriveProtocolTests' Handler]' [FolderPairSyncTests' GatedBaseline' Site]' [PairWakeTests]' [SessionFileStoreTests]' [SyncActivityTests]' [SyncDecisionTests]' [SyncTests]' [DesktopLanguageCollection]' [UiLanguageTests' TestApplication' WindowTests' LoginItemStub' Transport]' [UploadCipherTests]' [SelfRegisteredExtensions]. LCC (Lack of Component Cohesion) = 0'67

**Refactorings:** Split Component; Move Class

- Cloudreve.Sync.Tests.App: UiLanguageTests, WindowTests (with TestApplication, LoginItemStub, Transport)
- Cloudreve.Sync.Tests.Pairs: FolderPairSyncTests (with GatedBaseline, Site), SyncDecisionTests, PairWakeTests
- Cloudreve.Sync.Tests.Drive: DriveProtocolTests (with Handler), UploadCipherTests, AdaptiveTransfersTests, SyncActivityTests
- Cloudreve.Sync.Tests.Settings: DesktopLogTests, DriveProfilesTests, SessionFileStoreTests
- Cloudreve.Sync.Tests.Engine: SyncTests
- Root Cloudreve.Sync.Tests: DesktopLanguageCollection (own file) and the generated SelfRegisteredExtensions

**Rationale:** Each test namespace covers one area of the code under test and has at most 5 types, so Feature Concentration does not apply. Engine has I = 1, which avoids an Unstable Dependency of the small root namespace on Cloudreve.Sync. Only namespaces, using directives, file locations and the class name of the moved identity methods changed; assertions are unchanged.

## 5. Scattered Functionality in Cloudreve.Sync.Tests (Cloudreve.Sync.Tests): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: Cloudreve.Sync' Cloudreve.Desktop

**Refactorings:** Extract Class; Move Method

- Extracted Identity, ReadVolumeIdentity, GetContentVersion and FormatIdentity, with their buffers, from the shared MacFile into Cloudreve.Desktop.MacFileIdentity
- Updated the callers in FolderPairSync(.Directories/.Moves), PairInventory and FolderPairSyncTests

**Rationale:** Persistent file identity is needed only by the desktop sync engine and is now owned by it. The tests that compare FolderPairStore/PairInventory results against file identity now call a single component. Core methods that use MacFile.Inspect and MacFileIdentity together reach only Cloudreve.Sync.FileSystem outside their own component. The P/Invoke code is unchanged.

## New smells

