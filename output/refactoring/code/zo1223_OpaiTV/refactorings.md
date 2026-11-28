# Refactoring of the architectural smells of zo1223/OpaiTV (code)

**Summary:** I moved the navigation shell `MainWindow` and the page navigation contracts (`INavigationAware`, `INavigationVisibilityAware`) into `OrionTV.Desktop.App.Views`, so the root `OrionTV.Desktop.App` namespace no longer depends on Views. I moved the shared `PlaybackState` enum into `OrionTV.Desktop.Core`, next to the other playback policies, so `LocalPlayback` no longer depends on the root App namespace. I also moved the helpers used only by views (OsdController, PlayerKeyboardHook, LiveChannelViewModel, VodCacheLookup, LocalCachePlaybackCatalog, AiSourceWatcher) from the root namespace into Views, where they now sit next to the views that use them. The root namespace drops from 42 to 29 classes, and by my count its LCC drops from 0.21 to about 0.17; Views becomes one connected group of 29 classes. The build succeeds, but I could not run the tests because no test-run tool was available here. The Core god component, the test-namespace smells and the Scattered Functionality smells in Views are left as they were (Scattered 10 may now be reported with LocalPlayback named instead of App), for the reasons given per smell.

**Checks:** builds yes, tests failing_before, Designite after the refactoring ok

**Patch:** [refactoring.patch](refactoring.patch)

## 1. Cyclic Dependency in OrionTV.Desktop.App (OrionTV.Desktop.App)

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: OrionTV.Desktop.App' OrionTV.Desktop.App.Views

**Refactorings:** Move Class

**Steps:**

- Moved `OrionTV.Desktop.App.MainWindow` (with its nested `SectionNavigationState`) to `OrionTV.Desktop.App.Views.MainWindow`: Views/MainWindow.xaml(.cs), x:Class updated, the `using OrionTV.Desktop.App.Views` directive removed.
- Changed App.xaml StartupUri to `Views/MainWindow.xaml`.

**Rationale:** The only App → Views edge was MainWindow, which creates every view. MainWindow is itself a view (the navigation window), so it now lives in Views and uses App's IAppHost/AppServices/AppPage from there. Dependencies now run only Views → App, which breaks the cycle. Behaviour is the same: same class body and same XAML, only the namespace and folder changed. PlayerNavigationSurfaceTests already imported the Views namespace.

**Smell removed:** yes -> **fixed**

## 2. Cyclic Dependency in OrionTV.Desktop.App (OrionTV.Desktop.App)

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: OrionTV.Desktop.App' OrionTV.Desktop.App.Views' OrionTV.Desktop.App.LocalPlayback

**Refactorings:** Move Class

**Steps:**

- Same MainWindow move as smell 1, which removes App → Views.
- Moved the enum `PlaybackState` from PlaybackController.cs (namespace App) to the new file OrionTV.Desktop.Core/PlaybackState.cs (namespace Core); added `using OrionTV.Desktop.Core` to MpvLocalEngine.

**Rationale:** The cycle was App → Views → LocalPlayback → App. Both App → Views (MainWindow) and LocalPlayback → App (MpvLocalEngine's use of PlaybackState) are gone. PlaybackState is a plain enum shared by the libVLC and mpv engines, and it belongs with Core's playback types (PlaybackStartupSignal and the other playback policies). LocalPlayback now depends only on the stable Core namespace. Enum values are unchanged.

**Smell removed:** yes -> **fixed**

## 3. Feature Concentration in OrionTV.Desktop.App (OrionTV.Desktop.App)

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [AiCliTool' AiCliLauncher' AiCliTaskMode' MainWindow' SectionNavigationState' AppPage' IAppHost' INavigationAware' INavigationVisibilityAware' AiSourceWatcher' ChangeKind' AppServices' DesktopUpdateService' PlaybackController' VodCacheService' InlineProgress<T>' VodCacheLog' VodDownloadManager' Job' VodPlayableSourceResolver' VodSourceProbeStatus' VodSourceHealthDisplay' VodSourceHealthProbe' LibVlcMediaDecodeProbe' WindowMessage' HlsAesDecryptMerger' VodCacheSession' CacheFile' PlaybackState' VodDownloadJobStatus' MediaDecodeProbeStatus' IMediaDecodeProbe' VodSourceProbeSampler]' [App]' [EmptyStringToVisibilityConverter]' [ImageLoader]' [LiveChannelViewModel]' [LocalCachePlaybackCatalog]' [OsdController]' [PlayerKeyboardHook' KbdLlHookStruct]' [VodCacheLookup]. LCC (Lack of Component Cohesion) = 0'21

**Refactorings:** Move Class

**Steps:**

- Moved MainWindow and SectionNavigationState to Views (see smell 1).
- Moved `INavigationAware` and `INavigationVisibilityAware` from Navigation.cs to Views/NavigationContracts.cs. The pages implement them and MainWindow calls them.
- Moved PlaybackState to Core (see smell 2).
- Moved OsdController, PlayerKeyboardHook (with KbdLlHookStruct), LiveChannelViewModel, VodCacheLookup, LocalCachePlaybackCatalog and AiSourceWatcher (with ChangeKind) into Views/. Only Views classes use them (LiveView, PlayerView, DetailView, HomeView, LocalVideoView, MainWindow). Updated the two tests' `using` directives.

**Rationale:** Most of the isolated groups in the root namespace were helpers used only by views, so nothing in App connected to them. The navigation interfaces became isolated once MainWindow left. They now sit with the classes that use them. By my count the root keeps 29 classes in 5 groups: the AppServices / update / VOD cache / download / source-health / PlaybackController / IAppHost group, the App class, the AiCli trio, EmptyStringToVisibilityConverter and ImageLoader. That gives LCC = 5/29 ≈ 0.17, below 0.2. No code changed, so behaviour is the same.

**Smell removed:** yes -> **fixed**

## 4. God Component in OrionTV.Desktop.App (OrionTV.Desktop.App)

**Designite:** The tool detected the smell in this component because the component contains high number of classes. Number of classes in the component are: 42

**Refactorings:** Move Class

**Steps:**

- Same moves as smell 3: 13 classes left the root namespace (MainWindow, SectionNavigationState, INavigationAware, INavigationVisibilityAware, PlaybackState, OsdController, PlayerKeyboardHook, KbdLlHookStruct, LiveChannelViewModel, VodCacheLookup, LocalCachePlaybackCatalog, AiSourceWatcher, ChangeKind).

**Rationale:** Shell and view-helper classes now live in Views, and the shared engine enum lives in Core. That takes OrionTV.Desktop.App from 42 to 29 classes, under the limit of 30. Views grows to 29 classes, also under the limit, and stays one connected group.

**Smell removed:** yes -> **fixed**

## 5. Unstable Dependency in OrionTV.Desktop.App (OrionTV.Desktop.App)

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): OrionTV.Desktop.App.Views

**Refactorings:** Move Class

**Steps:**

- Moved MainWindow into OrionTV.Desktop.App.Views (see smell 1).

**Rationale:** The dependency on the less stable Views namespace existed only because MainWindow creates the views. With MainWindow in Views, the root App namespace depends only on Core (I = 0). The remaining edge Views → App points from the less stable namespace to the more stable one.

**Smell removed:** yes -> **fixed**

## 6. Unstable Dependency in OrionTV.Desktop.App.LocalPlayback (OrionTV.Desktop.App)

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): OrionTV.Desktop.App

**Refactorings:** Move Class

**Steps:**

- Moved `PlaybackState` to `OrionTV.Desktop.Core` (Core/PlaybackState.cs) and updated MpvLocalEngine's usings.

**Rationale:** LocalPlayback's only outgoing dependency was the App enum PlaybackState. It now depends only on Core, which has I = 0, so it no longer depends on anything less stable than itself.

**Smell removed:** yes -> **fixed**

## 7. Feature Concentration in OrionTV.Desktop.App.Views (OrionTV.Desktop.App)

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [AiImportDialog]' [DetailView]' [FavoritesView]' [HomeView]' [LiveView]' [LocalVideoView' ActiveJobItem' LocalCacheItem' LocalMediaCardItem]' [PlayerShortcutCommand' PlayerShortcutMap' PlayerView' LoadingNoticeMode' PlayerSourceSwitchPolicy' PlayerEpisodeAdvancePolicy]' [SearchView]' [SettingsView]. LCC (Lack of Component Cohesion) = 0'53

**Refactorings:** Move Class

**Steps:**

- MainWindow (which creates and holds every page and the AiImportDialog) and the page interfaces INavigationAware / INavigationVisibilityAware, which the pages implement, now live in Views.
- The view helpers OsdController, PlayerKeyboardHook, LiveChannelViewModel, VodCacheLookup, LocalCachePlaybackCatalog and AiSourceWatcher moved to Views, next to the views that use them.

**Rationale:** The pages were separate groups because nothing in Views tied them together. The navigation shell that composes them, and the contracts they implement, were in another namespace. Now MainWindow uses every page, and the pages inherit from the shared navigation interfaces, so Views forms one connected group. That gives LCC ≈ 1/29, well below 0.2.

**Smell removed:** yes -> **fixed**

## 8. Scattered Functionality in OrionTV.Desktop.App.Views (OrionTV.Desktop.App)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: OrionTV.Desktop.App' OrionTV.Desktop.Core

**Refactorings:** none

**Steps:**

- No change aimed at this smell. Some Views methods that used App helpers (LiveChannelViewModel, OsdController, VodCacheLookup, LocalCachePlaybackCatalog) now use Views-local types instead.

**Rationale:** Left as it is. The page code-behind methods have to combine the app services container (AppServices / IAppHost in App) with Core domain types. Removing this would mean a facade per page, or duplicating Core logic in App, which would only push the scattering into App. Moving the view helpers into Views reduced the number of App + Core combinations but did not remove them.

**Smell removed:** no -> **not_fixed**

## 9. Scattered Functionality in OrionTV.Desktop.App.Views (OrionTV.Desktop.App)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: OrionTV.Desktop.App.Controls' OrionTV.Desktop.Core

**Refactorings:** none

**Steps:**

- No change.

**Rationale:** Left as it is. A page that shows Core catalog items in the shared CardGrid control has to use both the Controls and Core namespaces. Moving CardGrid into Views or Core would put a UI control in the wrong layer, or create a Controls ↔ Views cycle, because VideoCardControl and CardGrid are also used from XAML.

**Smell removed:** no -> **not_fixed**

## 10. Scattered Functionality in OrionTV.Desktop.App.Views (OrionTV.Desktop.App)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: OrionTV.Desktop.App' OrionTV.Desktop.App.LiveTranslation

**Refactorings:** none

**Steps:**

- No change aimed at this smell. PlaybackState moved to Core (see smell 2), so methods that use it now use Core instead of App for that type.

**Rationale:** Left as it is. LiveView combines the libVLC PlaybackController and AppServices (App) with the LiveTranslationController (LiveTranslation), because it coordinates playback and live translation. Removing this would need a new coordinator, and that coordinator would itself use both components, so the smell would only move to another namespace.

**Smell removed:** no -> **not_fixed**

## 11. Scattered Functionality in OrionTV.Desktop.App.Views (OrionTV.Desktop.App)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: OrionTV.Desktop.Core' OrionTV.Desktop.App.LiveTranslation

**Refactorings:** none

**Steps:**

- No change.

**Rationale:** Left as it is. The settings and live pages configure translation (Core protocol names and options) and use the LiveTranslation controller and credential store. Moving the protocols out of Core into LiveTranslation would make LiveTranslation's tests and other users depend on a less stable namespace.

**Smell removed:** no -> **not_fixed**

## 12. Scattered Functionality in OrionTV.Desktop.App.Views (OrionTV.Desktop.App)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: OrionTV.Desktop.App.LocalPlayback' OrionTV.Desktop.App

**Refactorings:** none

**Steps:**

- No change aimed at this smell. MpvLocalEngine no longer depends on App, because PlaybackState moved to Core.

**Rationale:** Left as it is. PlayerView switches between the mpv engine (LocalPlayback) and the libVLC PlaybackController and services (App). Merging PlaybackController into LocalPlayback would create a 5-class namespace in 3 unconnected groups (MpvHost and PotPlayerLauncher are isolated), which is a new Feature Concentration smell. A separate Playback namespace would add new combinations to scatter over.

**Smell removed:** no -> **not_fixed**

## 13. God Component in OrionTV.Desktop.Core (OrionTV.Desktop.Core)

**Designite:** The tool detected the smell in this component because the component contains high number of classes. Number of classes in the component are: 56

**Refactorings:** none

**Steps:**

- No change, apart from adding the PlaybackState enum to Core (see smell 2).

**Rationale:** Left as it is. To get under 30 classes, about 27 classes would have to leave Core. The candidate groups (translation protocols, live-channel health, local stores, settings) are each made of independent static classes, so every new namespace would itself show Feature Concentration. AppServices, the views, LiveTranslation and the tests would then use several Core sub-namespaces in the same methods, which creates new Scattered Functionality smells in App, Views and Tests. Adding PlaybackState next to its sibling playback types in Core does not change the nature of this smell.

**Smell removed:** no -> **not_fixed**

## 14. Feature Concentration in OrionTV.Desktop.Tests (OrionTV.Desktop.Tests)

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [AiCliLauncherTests]' [AppleCmsServiceTests' StubHandler' VodProtocolTests]' [ChannelHealthScoringTests' RecordingHandler' FlvResponseHandler' HtmlResponseHandler' MisleadingHtmlResponseHandler' EncryptedHlsHandler' HtmlSegmentHandler' VariantRecordingHandler]' [DesktopSettingsTests]' [LocalStoreTests' TestStringStore]' [DesktopUpdateServiceTests' StubHttpMessageHandler' InlineProgress]' [ExtraVideoSourcesTests]' [HlsAdSkipTests]' [HomeCategoryMatcherTests]' [LocalCachePlaybackCatalogTests]' [LocalMediaLibraryTests]' [M3uParserTests]' [MpvLocalEngineTests]' [PlaybackResumePolicyTests]' [WpfNavigationCollection' PlayerNavigationSurfaceTests]' [PlayerShortcutTests]' [PlayRecordHistoryTests]' [RealtimeTranslationProtocolTests]' [GeminiLiveTranslateProtocolTests]' [DeepgramSttProtocolTests]' [DoubaoAstProtocolTests]' [SubscriptionParserTests]' [VodCacheLookupTests]' [VodCacheServiceTests' InlineProgress<T>' BlockingFirstProgress' FakeHlsServer]' [VodSourceHealthProbeTests' StubDecodeProbe]. LCC (Lack of Component Cohesion) = 0'6

**Refactorings:** none

**Steps:**

- Only `using OrionTV.Desktop.App.Views` was added to VodCacheLookupTests and LocalCachePlaybackCatalogTests to follow the moved classes.

**Rationale:** Left as it is. Unit test classes do not use each other by design, so every test namespace consists of independent groups. Splitting it would only produce several namespaces with the same low cohesion.

**Smell removed:** no -> **not_fixed**

## 15. God Component in OrionTV.Desktop.Tests (OrionTV.Desktop.Tests)

**Designite:** The tool detected the smell in this component because the component contains high number of classes. Number of classes in the component are: 42

**Refactorings:** none

**Steps:**

- No structural change.

**Rationale:** Left as it is. Splitting the 42 test classes into sub-namespaces, for example per tested project, would remove the god component. But each part would be a set of independent test classes, which is Feature Concentration again, so one smell would become two. Tests cannot be changed beyond following the new structure.

**Smell removed:** no -> **not_fixed**

## New smells

none
