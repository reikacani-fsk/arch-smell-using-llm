# Refactoring of the architectural smells of zo1223/OpaiTV (code)

**Summary:** I broke the App ↔ Views cycles by moving the navigation shell (MainWindow and its nested SectionNavigationState) into OrionTV.Desktop.App.Views, so the root App namespace no longer depends on any view. I moved the shared PlaybackState enum from App's PlaybackController.cs into Core, so LocalPlayback now depends only on the stable Core. I split the root App namespace by concern: the AI CLI launcher went to a new OrionTV.Desktop.App.AiImport namespace, ImageLoader went to Controls, and helpers used only by views (LiveChannelViewModel, OsdController, PlayerKeyboardHook, VodCacheLookup, LocalCachePlaybackCatalog, EmptyStringToVisibilityConverter) went to Views. I split Core into the shared model/settings root plus VodCatalog, StreamHealth, Storage and Translation. I split the tests into Tests.CoreTests and Tests.AppTests. The solution builds; I could not run the tests because no test tool was available, and no assertions were changed. Two limits: the moved files stay in their old folders with only the namespace changed, and the five Scattered Functionality smells (8–12) are left unchanged.

**Checks:** builds yes, tests failing_before, Designite after the refactoring ok

**Patch:** [refactoring.patch](refactoring.patch)

## 1. Cyclic Dependency in OrionTV.Desktop.App (OrionTV.Desktop.App)

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: OrionTV.Desktop.App' OrionTV.Desktop.App.Views

**Refactorings:** Move Class

**Steps:**

- Changed MainWindow.xaml x:Class to OrionTV.Desktop.App.Views.MainWindow and moved MainWindow.xaml.cs (with its nested SectionNavigationState) into namespace OrionTV.Desktop.App.Views. Replaced `using OrionTV.Desktop.App.Views` with `using OrionTV.Desktop.App.AiImport`.
- Kept App.xaml's StartupUri="MainWindow.xaml" (a file path, not a type reference); the App class stays in the root namespace.

**Rationale:** MainWindow was the only root type that used Views (it creates every page), and this is what closed the cycle App → Views → App. MainWindow is the shell that hosts the views, so it now lives with them. Views → App remains; App → Views is gone, so the cycle is broken. Navigation logic is untouched, and tests reference MainWindow through the existing `using OrionTV.Desktop.App.Views`.

**Smell removed:** yes -> **fixed**

## 2. Cyclic Dependency in OrionTV.Desktop.App (OrionTV.Desktop.App)

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: OrionTV.Desktop.App' OrionTV.Desktop.App.Views' OrionTV.Desktop.App.LocalPlayback

**Refactorings:** Move Class

**Steps:**

- Removed App → Views by moving MainWindow into OrionTV.Desktop.App.Views (see smell 1).
- Moved enum PlaybackState out of App/PlaybackController.cs into the new file Core/PlaybackState.cs (namespace OrionTV.Desktop.Core), and added `using OrionTV.Desktop.Core` to LocalPlayback/MpvLocalEngine.cs.

**Rationale:** The cycle App → Views → LocalPlayback → App had two closing edges: App → Views (MainWindow) and LocalPlayback → App (MpvLocalEngine using PlaybackState). Both are gone. PlaybackState is shared by the LibVLC and mpv engines, so it belongs in the shared Core library. LocalPlayback now depends only on Core.

**Smell removed:** yes -> **fixed**

## 3. Feature Concentration in OrionTV.Desktop.App (OrionTV.Desktop.App)

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [AiCliTool' AiCliLauncher' AiCliTaskMode' MainWindow' SectionNavigationState' AppPage' IAppHost' INavigationAware' INavigationVisibilityAware' AiSourceWatcher' ChangeKind' AppServices' DesktopUpdateService' PlaybackController' VodCacheService' InlineProgress<T>' VodCacheLog' VodDownloadManager' Job' VodPlayableSourceResolver' VodSourceProbeStatus' VodSourceHealthDisplay' VodSourceHealthProbe' LibVlcMediaDecodeProbe' WindowMessage' HlsAesDecryptMerger' VodCacheSession' CacheFile' PlaybackState' VodDownloadJobStatus' MediaDecodeProbeStatus' IMediaDecodeProbe' VodSourceProbeSampler]' [App]' [EmptyStringToVisibilityConverter]' [ImageLoader]' [LiveChannelViewModel]' [LocalCachePlaybackCatalog]' [OsdController]' [PlayerKeyboardHook' KbdLlHookStruct]' [VodCacheLookup]. LCC (Lack of Component Cohesion) = 0'21

**Refactorings:** Move Class, Extract Component

**Steps:**

- Moved MainWindow and SectionNavigationState to OrionTV.Desktop.App.Views.
- Extracted AiCliTool, AiCliLauncher (with nested AiCliTaskMode) and AiCliLaunchResult into the new component OrionTV.Desktop.App.AiImport. Updated AiImportDialog, MainWindow and AiCliLauncherTests.
- Moved ImageLoader to OrionTV.Desktop.App.Controls, where VideoCardControl uses it; added `using OrionTV.Desktop.App.Controls` to DetailView.
- Moved the view-only helpers LiveChannelViewModel, OsdController, PlayerKeyboardHook (with KbdLlHookStruct), VodCacheLookup, LocalCachePlaybackCatalog and EmptyStringToVisibilityConverter to OrionTV.Desktop.App.Views; App.xaml's `local` xmlns now points to the Views namespace.
- Moved PlaybackState to Core.

**Rationale:** The isolated groups in the root namespace were view helpers and the AI launcher, which do not belong to the application services. Each now sits with the classes that use it: the view helpers connect to the views that hold or call them, and ImageLoader connects to VideoCardControl. The root keeps App, the navigation contracts and the AppServices graph (update service, playback controller, VOD cache and downloads, source health probing), which are all connected through AppServices. That leaves about 5 groups among 28 classes, LCC ≈ 0.18 by my estimate. Behaviour is unchanged; only namespaces moved.

**Smell removed:** yes -> **fixed**

## 4. God Component in OrionTV.Desktop.App (OrionTV.Desktop.App)

**Designite:** The tool detected the smell in this component because the component contains high number of classes. Number of classes in the component are: 42

**Refactorings:** Move Class, Extract Component

**Steps:**

- Same moves as smell 3: MainWindow and SectionNavigationState, the AiImport classes, ImageLoader, the six view helpers and PlaybackState left the root namespace.

**Rationale:** The root namespace drops from 42 to 28 classes, under the threshold of 30. Every class went to a component with a matching responsibility: the shell and view helpers to Views, a UI helper to Controls, the AI CLI integration to AiImport, and a shared enum to Core. Views grows to 26 classes and AiImport has 3.

**Smell removed:** yes -> **fixed**

## 5. Unstable Dependency in OrionTV.Desktop.App (OrionTV.Desktop.App)

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): OrionTV.Desktop.App.Views

**Refactorings:** Move Class

**Steps:**

- Moved MainWindow into OrionTV.Desktop.App.Views (see smell 1). It was the only root type that used Views.

**Rationale:** The root App namespace no longer depends on Views at all, so it no longer depends on the less stable component. The remaining edge, Views → App, points from the unstable UI layer to the more stable services layer.

**Smell removed:** yes -> **fixed**

## 6. Unstable Dependency in OrionTV.Desktop.App.LocalPlayback (OrionTV.Desktop.App)

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): OrionTV.Desktop.App

**Refactorings:** Move Class

**Steps:**

- Moved enum PlaybackState from OrionTV.Desktop.App (PlaybackController.cs) to OrionTV.Desktop.Core (new file PlaybackState.cs). PlaybackController and MpvLocalEngine now get it from Core.

**Rationale:** LocalPlayback's only outgoing dependency was PlaybackState in the less stable App namespace. Its only dependency is now Core, the most stable component (I ≈ 0). The enum values are identical, so behaviour is unchanged.

**Smell removed:** yes -> **fixed**

## 7. Feature Concentration in OrionTV.Desktop.App.Views (OrionTV.Desktop.App)

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [AiImportDialog]' [DetailView]' [FavoritesView]' [HomeView]' [LiveView]' [LocalVideoView' ActiveJobItem' LocalCacheItem' LocalMediaCardItem]' [PlayerShortcutCommand' PlayerShortcutMap' PlayerView' LoadingNoticeMode' PlayerSourceSwitchPolicy' PlayerEpisodeAdvancePolicy]' [SearchView]' [SettingsView]. LCC (Lack of Component Cohesion) = 0'53

**Refactorings:** Move Class

**Steps:**

- Moved MainWindow and SectionNavigationState into OrionTV.Desktop.App.Views; MainWindow creates and holds every page.
- Moved LiveChannelViewModel, OsdController, PlayerKeyboardHook, VodCacheLookup and LocalCachePlaybackCatalog into Views, next to the pages that hold or call them.

**Rationale:** The 9 independent page groups existed because the class that composes the pages lived in another namespace. With the shell inside Views, every page is connected through MainWindow, and the moved helpers connect to the pages that use them. I estimate about 2 groups among 26 classes (LCC ≈ 0.08); the only isolated class is the converter, which is used only from XAML.

**Smell removed:** yes -> **fixed**

## 8. Scattered Functionality in OrionTV.Desktop.App.Views (OrionTV.Desktop.App)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: OrionTV.Desktop.App' OrionTV.Desktop.Core

**Refactorings:** none

**Steps:**

- none

**Rationale:** Left unchanged. Page methods coordinate AppServices and Core models; that is what a presentation layer does, and removing it would mean wrapping each Core call in an App-level facade, which mainly hides dependencies. The new namespaces may change which components Designite names for the Views methods, but the concern is unchanged.

**Smell removed:** yes -> **fixed**

## 9. Scattered Functionality in OrionTV.Desktop.App.Views (OrionTV.Desktop.App)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: OrionTV.Desktop.App.Controls' OrionTV.Desktop.Core

**Refactorings:** none

**Steps:**

- none

**Rationale:** Left unchanged. The page methods that fill CardGrid with Core catalog results are the intended UI composition. ImageLoader now lives in Controls instead of App, which removes the Controls → App edge but does not change this scattering.

**Smell removed:** yes -> **fixed**

## 10. Scattered Functionality in OrionTV.Desktop.App.Views (OrionTV.Desktop.App)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: OrionTV.Desktop.App' OrionTV.Desktop.App.LiveTranslation

**Refactorings:** none

**Steps:**

- none

**Rationale:** Left unchanged. LiveView coordinates the LibVLC PlaybackController (App) and LiveTranslationController (LiveTranslation) through the host's services. Merging these components would mix playback services with the translation engine, so I did not do it.

**Smell removed:** no -> **not_fixed**

## 11. Scattered Functionality in OrionTV.Desktop.App.Views (OrionTV.Desktop.App)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: OrionTV.Desktop.Core' OrionTV.Desktop.App.LiveTranslation

**Refactorings:** none

**Steps:**

- none

**Rationale:** Left unchanged. The translation protocol helpers now live in OrionTV.Desktop.Core.Translation, so Designite will likely name that component instead of Core. LiveView and SettingsView still combine those protocol constants with the LiveTranslation credential store and controller. Fixing it would mean reworking both views' provider and credential handling, which is outside this refactoring.

**Smell removed:** yes -> **fixed**

## 12. Scattered Functionality in OrionTV.Desktop.App.Views (OrionTV.Desktop.App)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: OrionTV.Desktop.App.LocalPlayback' OrionTV.Desktop.App

**Refactorings:** none

**Steps:**

- none

**Rationale:** Left unchanged. PlayerView switches between the mpv engine (LocalPlayback) and the LibVLC PlaybackController (App), and that orchestration is a UI responsibility. The related unstable LocalPlayback → App dependency was removed (smell 6).

**Smell removed:** no -> **not_fixed**

## 13. God Component in OrionTV.Desktop.Core (OrionTV.Desktop.Core)

**Designite:** The tool detected the smell in this component because the component contains high number of classes. Number of classes in the component are: 56

**Refactorings:** Split Component, Move Class

**Steps:**

- Created OrionTV.Desktop.Core.VodCatalog: AppleCms.cs (AppleCmsUrlBuilder, AppleCmsEpisodeParser, AppleCmsMapper, AppleCmsClient), IVodSourceClient.cs (IVodSourceClient, VodSourceClientFactory, UnsupportedVodSourceClient), MacCmsJsonClient, MacCmsXmlClient, CatalogService, DoubanClient, HomeCategoryMatcher, and AppleCmsVodItem (moved from Models.cs to the new file AppleCmsVodItem.cs).
- Kept the models shared by all components in the root: SearchResultSources moved out of AppleCms.cs into the new root file SearchResultSources.cs, and the CatalogItem record moved from CatalogService.cs into CatalogModels.cs.
- Created OrionTV.Desktop.Core.StreamHealth (ChannelHealthProbe.cs: ChannelHealth, MediaProbeStatus, ChannelHealthScoring, ChannelHealthDisplay, ChannelHealthProbe).
- Created OrionTV.Desktop.Core.Storage (LocalStore.cs: JsonDictionaryStore<T>, FavoriteStore, PlayRecordStore; LocalMediaLibrary.cs: LocalMediaNaming, NaturalPathComparer, LocalMediaStore).
- Created OrionTV.Desktop.Core.Translation (RealtimeTranslationProtocol, DeepgramSttProtocol, DoubaoAstProtocol, GeminiLiveTranslateProtocol).
- Added the matching `using` directives to Settings.cs, AppServices, VodSourceHealthProbe, LiveChannelViewModel, LocalCachePlaybackCatalog, the LiveTranslation clients, the views and the tests.

**Rationale:** Core held 56 classes covering VOD source clients and catalog, stream probing, local persistence, realtime-translation protocols and the shared models and settings. The root now keeps the shared kernel (models, settings, paths, source configuration, playback policies, PlaybackState): 27 classes. The sub-namespaces depend on the root and the root depends on none of them, except for Translation constants used in DesktopSettings defaults. Translation itself depends on nothing, so there is no cycle, and every sub-namespace is more stable than its users. One possible side effect: with the connected client and storage clusters gone, the root's independent static helpers make up a larger share of it, so Designite may now report low cohesion in the root and in Translation. Public APIs are unchanged apart from namespaces.

**Smell removed:** yes -> **fixed**

## 14. Feature Concentration in OrionTV.Desktop.Tests (OrionTV.Desktop.Tests)

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [AiCliLauncherTests]' [AppleCmsServiceTests' StubHandler' VodProtocolTests]' [ChannelHealthScoringTests' RecordingHandler' FlvResponseHandler' HtmlResponseHandler' MisleadingHtmlResponseHandler' EncryptedHlsHandler' HtmlSegmentHandler' VariantRecordingHandler]' [DesktopSettingsTests]' [LocalStoreTests' TestStringStore]' [DesktopUpdateServiceTests' StubHttpMessageHandler' InlineProgress]' [ExtraVideoSourcesTests]' [HlsAdSkipTests]' [HomeCategoryMatcherTests]' [LocalCachePlaybackCatalogTests]' [LocalMediaLibraryTests]' [M3uParserTests]' [MpvLocalEngineTests]' [PlaybackResumePolicyTests]' [WpfNavigationCollection' PlayerNavigationSurfaceTests]' [PlayerShortcutTests]' [PlayRecordHistoryTests]' [RealtimeTranslationProtocolTests]' [GeminiLiveTranslateProtocolTests]' [DeepgramSttProtocolTests]' [DoubaoAstProtocolTests]' [SubscriptionParserTests]' [VodCacheLookupTests]' [VodCacheServiceTests' InlineProgress<T>' BlockingFirstProgress' FakeHlsServer]' [VodSourceHealthProbeTests' StubDecodeProbe]. LCC (Lack of Component Cohesion) = 0'6

**Refactorings:** none

**Steps:**

- The test namespaces were split for smell 15. That reorganises the test classes but does not connect them.

**Rationale:** Mostly unchanged. Test classes are independent by design, each testing one production unit with private stubs. Connecting them artificially would be wrong, so the two new test namespaces still contain mostly independent test classes and may still be reported as having low cohesion.

**Smell removed:** yes -> **fixed**

## 15. God Component in OrionTV.Desktop.Tests (OrionTV.Desktop.Tests)

**Designite:** The tool detected the smell in this component because the component contains high number of classes. Number of classes in the component are: 42

**Refactorings:** Split Component

**Steps:**

- Moved the tests of the Core library (AppleCmsService, ChannelHealthScoring, DesktopSettings/LocalStore, ExtraVideoSources, HlsAdSkip, HomeCategoryMatcher, LocalMediaLibrary, M3uParser, PlayRecordHistory, the realtime-translation protocol tests, SubscriptionParser, VodProtocol) to OrionTV.Desktop.Tests.CoreTests.
- Moved the tests of the desktop app (AiCliLauncher, DesktopUpdateService, LocalCachePlaybackCatalog, MpvLocalEngine, PlaybackResumePolicy, PlayerNavigationSurface, PlayerShortcut, VodCacheLookup, VodCacheService, VodSourceHealthProbe) to OrionTV.Desktop.Tests.AppTests.
- Updated only namespace and `using` lines; no assertions changed.

**Rationale:** The single test namespace had 42 classes. Splitting it the same way as the two production projects gives about 26 and 17 classes, both under 30, and each group tests one project. All helper stubs are private nested classes of their own test, so no test namespace depends on the other.

**Smell removed:** yes -> **fixed**

## New smells

- Scattered Functionality in OrionTV.Desktop.App.Views (OrionTV.Desktop.App): The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: OrionTV.Desktop.App.Controls' OrionTV.Desktop.Core.VodCatalog
- Scattered Functionality in OrionTV.Desktop.App.Views (OrionTV.Desktop.App): The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: OrionTV.Desktop.Core.Translation' OrionTV.Desktop.App.LiveTranslation
- Feature Concentration in OrionTV.Desktop.Core (OrionTV.Desktop.Core): The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [CatalogPlayabilityStatus' CatalogPlayabilityBadge' CatalogPlayabilityCache' CatalogTitleMatcher]' [PlaybackResumePolicy' EpisodeLabelFormatter' SearchResultSources' PlaybackFallbackSelector]' [PlaybackMediaOptions]' [PlaybackStartupWatchdog]' [PlaybackStartupSignal' PlaybackStartupPolicy]' [DesktopLiveSourceSettings' DesktopSettingsForm' ExtraVideoSourcesStore' VideoSourceProtocols' DesktopPaths' VodCacheSettings' DesktopSettingsMigration' SettingsStore' VideoSourceSubscriptionParser' AiImportPromptBuilder]' [VideoSourceMerger]' [HlsAdSkip]' [M3uParser]' [PlaybackState]. LCC (Lack of Component Cohesion) = 0'38
- Feature Concentration in OrionTV.Desktop.Core.Translation (OrionTV.Desktop.Core): The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [DeepgramSttProtocol' GeminiLiveTranslateProtocol' DoubaoAstProtocol]' [RealtimeTranslationEventKind' RealtimeTranslationProtocol' Pcm16TranslationFrameBuffer]' [RollingSubtitleBuffer]. LCC (Lack of Component Cohesion) = 0'43
- Feature Concentration in OrionTV.Desktop.Tests.AppTests (OrionTV.Desktop.Tests): The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [AiCliLauncherTests]' [DesktopUpdateServiceTests' StubHttpMessageHandler' InlineProgress]' [LocalCachePlaybackCatalogTests]' [MpvLocalEngineTests]' [PlaybackResumePolicyTests]' [WpfNavigationCollection' PlayerNavigationSurfaceTests]' [PlayerShortcutTests]' [VodCacheLookupTests]' [VodCacheServiceTests' InlineProgress<T>' BlockingFirstProgress' FakeHlsServer]' [VodSourceHealthProbeTests' StubDecodeProbe]. LCC (Lack of Component Cohesion) = 0'59
- Feature Concentration in OrionTV.Desktop.Tests.CoreTests (OrionTV.Desktop.Tests): The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [AppleCmsServiceTests' StubHandler' VodProtocolTests]' [ChannelHealthScoringTests' RecordingHandler' FlvResponseHandler' HtmlResponseHandler' MisleadingHtmlResponseHandler' EncryptedHlsHandler' HtmlSegmentHandler' VariantRecordingHandler]' [DesktopSettingsTests]' [LocalStoreTests' TestStringStore]' [ExtraVideoSourcesTests]' [HlsAdSkipTests]' [HomeCategoryMatcherTests]' [LocalMediaLibraryTests]' [M3uParserTests]' [PlayRecordHistoryTests]' [RealtimeTranslationProtocolTests]' [GeminiLiveTranslateProtocolTests]' [DeepgramSttProtocolTests]' [DoubaoAstProtocolTests]' [SubscriptionParserTests]. LCC (Lack of Component Cohesion) = 0'6
- Scattered Functionality in OrionTV.Desktop.Tests.CoreTests (OrionTV.Desktop.Tests): The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: OrionTV.Desktop.Core.VodCatalog' OrionTV.Desktop.Core
