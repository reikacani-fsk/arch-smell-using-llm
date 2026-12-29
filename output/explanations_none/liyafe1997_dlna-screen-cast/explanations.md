# How the architectural smells of liyafe1997/dlna-screen-cast emerged

## 1. Feature Concentration in DesktopDlnaCast.App (DesktopDlnaCast.App)

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [App' MainWindow' Program]' [DisplayPickerTemplateSelector]' [IMainWindow_Bindings]' [IMainWindow_BindingsScopeConnector]. LCC (Lack of Component Cohesion) = 0'67

**Classes:** DesktopDlnaCast.App.App; DesktopDlnaCast.App.DisplayPickerTemplateSelector; DesktopDlnaCast.App.MainWindow; DesktopDlnaCast.App.Program; DesktopDlnaCast.App.IMainWindow_Bindings; DesktopDlnaCast.App.IMainWindow_BindingsScopeConnector

**Emerged in:** 9d13cbe4c9

**How:** In 9d13cbe4c9 ("Show preview of display"), DisplayPickerTemplateSelector.cs was added to the DesktopDlnaCast.App namespace. It is a DataTemplateSelector that uses only WinUI types. MainWindow.xaml uses it as a StaticResource, but the C# code of App, MainWindow and Program never references it, so it formed an independent class set and split the component's features. Caveat: IMainWindow_Bindings and IMainWindow_BindingsScopeConnector are not in the repository. They look like classes the XAML compiler generates for MainWindow's x:Bind bindings, which are already in the first commit. If the tool had also counted them back then, the smell would trace to d825c6b1b8. I could not check this from the source history.

**Timeline:**

- `d825c6b1b8`: First commit. Added App (App.xaml.cs), MainWindow (MainWindow.xaml.cs, whose XAML already uses x:Bind) and the tools' Program classes (MockRenderer, NativeCaptureProbe, NativeCastProbe, StreamProbe), which make up the main [App, MainWindow, Program] set.
- `9d13cbe4c9`: Added DisplayPickerTemplateSelector in namespace DesktopDlnaCast.App. It is referenced only from MainWindow.xaml as the display ComboBox's ItemTemplateSelector, not from any C# class, so it is a second, unrelated class set. The smell emerges here. The file was not changed again up to 38d127866c.

## 2. Cyclic Dependency in DesktopDlnaCast.Core.Abstractions (DesktopDlnaCast.Core)

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: DesktopDlnaCast.Core.Abstractions' DesktopDlnaCast.Core.Casting

**Classes:** DesktopDlnaCast.Core.Abstractions.IStaticMediaTestSession; DesktopDlnaCast.Core.Casting.AudioCastProfileSelector; DesktopDlnaCast.Core.Casting.LiveCastSession

**Emerged in:** d825c6b1b8

**How:** The cycle was already there in the initial import. Services.cs in Abstractions has `using DesktopDlnaCast.Core.Casting` because IStaticMediaTestSession and ICastSession expose CastSessionState, CastFailure and CastStopReason. In the other direction, LiveCastSession, StaticMediaTestSession and UnavailableMediaCaptureSessionFactory in Casting use Abstractions interfaces (ICastSession, ILiveStreamPublisher, IMediaCaptureSessionFactory, IDlnaRendererClient, ...).

**Timeline:**

- `d825c6b1b8`: Initial import adds Services.cs, whose IStaticMediaTestSession and ICastSession depend on Casting's CastSessionState, CastFailure and CastStopReason. It also adds LiveCastSession (implements ICastSession and takes several Abstractions interfaces) and StaticMediaTestSession, so Abstractions and Casting depend on each other from the start.
- `17c23aa7cd`: 'Add audio only support' adds AudioCastProfileSelector to Casting. LiveCastSession now calls it after asking IRendererCapabilityProbe for sink protocol info, and IStreamMetadataFactory gains CreateAudioItem. This strengthens the coupling between the two namespaces in the cycle.

## 3. Feature Concentration in DesktopDlnaCast.Core.Abstractions (DesktopDlnaCast.Core)

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [IDlnaDiscoveryService]' [IDlnaRendererClient]' [IRendererCapabilityProbe]' [IStreamPublisher]' [ILiveStreamPublisher]' [IMediaCaptureSession' IMediaCaptureSessionFactory]' [IDisplayCaptureSourceProvider]' [IDisplayPreviewProvider]' [IUserSettingsStore]' [INetworkInterfaceSelector]' [IStreamMetadataFactory]' [ICompatibilityProfileStore]' [IStaticMediaTestSession]' [ICastSession]. LCC (Lack of Component Cohesion) = 0'93

**Classes:** DesktopDlnaCast.Core.Abstractions.IDlnaDiscoveryService; DesktopDlnaCast.Core.Abstractions.IDlnaRendererClient; DesktopDlnaCast.Core.Abstractions.IRendererCapabilityProbe; DesktopDlnaCast.Core.Abstractions.IStreamPublisher; DesktopDlnaCast.Core.Abstractions.ILiveStreamPublisher; DesktopDlnaCast.Core.Abstractions.IMediaCaptureSession; DesktopDlnaCast.Core.Abstractions.IMediaCaptureSessionFactory; DesktopDlnaCast.Core.Abstractions.IDisplayCaptureSourceProvider; DesktopDlnaCast.Core.Abstractions.IDisplayPreviewProvider; DesktopDlnaCast.Core.Abstractions.IUserSettingsStore; DesktopDlnaCast.Core.Abstractions.INetworkInterfaceSelector; DesktopDlnaCast.Core.Abstractions.IStreamMetadataFactory; DesktopDlnaCast.Core.Abstractions.ICompatibilityProfileStore; DesktopDlnaCast.Core.Abstractions.IStaticMediaTestSession; DesktopDlnaCast.Core.Abstractions.ICastSession

**Emerged in:** d825c6b1b8

**How:** The initial import put about a dozen unrelated service interfaces into the single Services.cs file of the Abstractions namespace: discovery, renderer client, capability probe, publishers, capture session/factory, display source provider, settings store, network selector, metadata factory, compatibility store, static test session and cast session. None of them reference each other, except IMediaCaptureSessionFactory, which returns IMediaCaptureSession, so the namespace already had low cohesion.

**Timeline:**

- `d825c6b1b8`: Initial import creates Abstractions/Services.cs with 13 mostly independent interfaces (all listed ones except IDisplayPreviewProvider).
- `17c23aa7cd`: Adds CreateAudioItem to IStreamMetadataFactory, so one more audio-specific responsibility goes into the namespace.
- `9d13cbe4c9`: 'Show preview of display' adds IDisplayPreviewProvider, another independent interface. This makes the 14th unrelated set.

## 4. Unstable Dependency in DesktopDlnaCast.Core.Abstractions (DesktopDlnaCast.Core)

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): DesktopDlnaCast.Core.Casting

**Classes:** DesktopDlnaCast.Core.Abstractions.CastSessionState; DesktopDlnaCast.Core.Abstractions.CastStopReason

**Emerged in:** d825c6b1b8

**How:** In the initial import, Abstractions (Services.cs) imports the Casting namespace to use the CastSessionState and CastStopReason enums, plus CastFailure, in its session interfaces. Casting itself depends on Abstractions and Models and is used by DependencyInjection, so it is less stable than Abstractions. Abstractions is used by Casting, Configuration and DependencyInjection. The same namespace-level dependency structure is unchanged at the analyzed version.

**Timeline:**

- `d825c6b1b8`: Initial import adds CastSessionState.cs and CastStopReason.cs in Casting. It also adds Services.cs, where ICastSession and IStaticMediaTestSession expose these types, so the stable Abstractions namespace depends on the less stable Casting namespace.

## 5. Feature Concentration in DesktopDlnaCast.Core.Models (DesktopDlnaCast.Core)

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [CaptureSourceKind]' [AspectRatioMode]' [AudioCaptureBackend]' [MediaVideoProcessorBackend]' [StreamMode]' [QualityProfile]' [AudioCastProfile]. LCC (Lack of Component Cohesion) = 1

**Classes:** DesktopDlnaCast.Core.Models.CaptureSourceKind; DesktopDlnaCast.Core.Models.AspectRatioMode; DesktopDlnaCast.Core.Models.AudioCaptureBackend; DesktopDlnaCast.Core.Models.MediaVideoProcessorBackend; DesktopDlnaCast.Core.Models.StreamMode; DesktopDlnaCast.Core.Models.QualityProfile; DesktopDlnaCast.Core.Models.AudioCastProfile

**Emerged in:** d825c6b1b8

**How:** The initial import's Models namespace already held four unrelated enums: CaptureSourceKind and MediaVideoProcessorBackend in MediaCaptureModels.cs, StreamMode and QualityProfile in StreamingModels.cs. None of them reference each other, so the namespace had no cohesion among them (LCC = 1) from the start. The namespace's records do not appear among the participants at all.

**Timeline:**

- `d825c6b1b8`: Initial import adds MediaCaptureModels.cs (CaptureSourceKind, MediaVideoProcessorBackend) and StreamingModels.cs (StreamMode, QualityProfile), four independent enums.
- `17c23aa7cd`: 'Add audio only support' adds the independent AudioCastProfile enum to StreamingModels.cs.
- `f40898566c`: 'Add aspect ratio and custom resolution options' adds the independent AspectRatioMode enum to MediaCaptureModels.cs.
- `e455da10ce`: 'Improve auto mute experience' adds the independent AudioCaptureBackend enum to MediaCaptureModels.cs, which brings the count to seven unrelated sets.

## 6. Feature Concentration in DesktopDlnaCast.Core.Tests.Casting (DesktopDlnaCast.Core.Tests)

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [AudioCastProfileSelectorTests]' [CastSessionStateMachineTests]' [LiveCastSessionTests' FakeMediaSession' FakeMediaSessionFactory' FakeLivePublisher' FakeRendererClient' FakeCapabilityProbe' FakeMetadataFactory' StaticMediaTestSessionTests' FakeStreamPublisher]' [ListSearchExtensions]. LCC (Lack of Component Cohesion) = 0'33

**Classes:** DesktopDlnaCast.Core.Tests.Casting.AudioCastProfileSelectorTests; DesktopDlnaCast.Core.Tests.Casting.CastSessionStateMachineTests; DesktopDlnaCast.Core.Tests.Casting.LiveCastSessionTests; DesktopDlnaCast.Core.Tests.Casting.FakeMediaSession; DesktopDlnaCast.Core.Tests.Casting.FakeMediaSessionFactory; DesktopDlnaCast.Core.Tests.Casting.FakeLivePublisher; DesktopDlnaCast.Core.Tests.Casting.FakeRendererClient; DesktopDlnaCast.Core.Tests.Casting.FakeCapabilityProbe; DesktopDlnaCast.Core.Tests.Casting.FakeMetadataFactory; DesktopDlnaCast.Core.Tests.Casting.ListSearchExtensions; DesktopDlnaCast.Core.Tests.Casting.StaticMediaTestSessionTests; DesktopDlnaCast.Core.Tests.Casting.FakeStreamPublisher

**Emerged in:** d825c6b1b8

**How:** The smell was already there in the initial import d825c6b1b8, which created the Casting test namespace with classes that share no dependencies: CastSessionStateMachineTests; LiveCastSessionTests together with its private fakes, linked to StaticMediaTestSessionTests through fakes with the same names (FakeCapabilityProbe, FakeMetadataFactory, FakeRendererClient); and the standalone helper ListSearchExtensions, declared in LiveCastSessionTests.cs. That already makes at least three independent sets of classes in one component. A later commit made it worse by adding a fourth unrelated set.

**Timeline:**

- `d825c6b1b8`: Initial import added CastSessionStateMachineTests.cs, LiveCastSessionTests.cs (with FakeMediaSession, FakeMediaSessionFactory, FakeLivePublisher, FakeRendererClient, FakeCapabilityProbe, FakeMetadataFactory and the internal static ListSearchExtensions) and StaticMediaTestSessionTests.cs (with its own FakeCapabilityProbe, FakeMetadataFactory, FakeStreamPublisher and FakeRendererClient). This gave the component several independent sets of classes from the start.
- `17c23aa7cd`: 'Add audio only support' added AudioCastProfileSelectorTests.cs, a standalone test class unrelated to the other test classes, so the component got a fourth independent set. It also added CreateAudioItem to both FakeMetadataFactory classes and audio-only tests to LiveCastSessionTests.

## 7. Scattered Functionality in DesktopDlnaCast.IntegrationTests.MockRenderer (DesktopDlnaCast.IntegrationTests)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: DesktopDlnaCast.MockRenderer' DesktopDlnaCast.Streaming.Publishing' DesktopDlnaCast.Upnp.Transport' DesktopDlnaCast.MockRenderer.Diagnostics

**Classes:** DesktopDlnaCast.MockRenderer.MockRendererHost; DesktopDlnaCast.Streaming.Publishing.StaticTestClipPublisher; DesktopDlnaCast.Upnp.Transport.AvTransportClient; DesktopDlnaCast.MockRenderer.Diagnostics.MockRendererEventStore; DesktopDlnaCast.Streaming.Publishing.ContinuousMpegTsPublisher

**Emerged in:** d825c6b1b8

**How:** The smell was already there in the initial import ("First commit"). That commit added tests/DesktopDlnaCast.IntegrationTests/MockRenderer/StaticMediaDlnaFlowTests.cs, and its end-to-end tests drive MockRendererHost, StaticTestClipPublisher, ContinuousMpegTsPublisher, AvTransportClient and the MockRendererEventStore (mockRenderer.Events, WaitForEventAsync) all together. So from the start one concern, the DLNA cast flow against the mock renderer, was spread across the MockRenderer, MockRenderer.Diagnostics, Streaming.Publishing and Upnp.Transport components. No later commit removed it.

**Timeline:**

- `d825c6b1b8`: Initial import. It adds the five participating classes (tools/MockRenderer/MockRendererHost.cs, tools/MockRenderer/Diagnostics/MockRendererEventStore.cs, StaticTestClipPublisher.cs, ContinuousMpegTsPublisher.cs, AvTransportClient.cs). It also adds StaticMediaDlnaFlowTests in the IntegrationTests.MockRenderer namespace, whose tests and helpers (CreateTransportClientAsync, CreatePublisher, CreateLivePublisher, WaitForEventAsync) combine all of them, so the smell is present from this commit on.
- `17c23aa7cd`: "Add audio only support" makes the smell worse. It adds the test ContinuousPublisherFeedsDeclaredMp3AudioToMockRenderer, which again uses MockRendererHost (new RequireAudio/RequireVideo options), AvTransportClient, ContinuousMpegTsPublisher and the renderer event store. In the same commit MockRendererHost.cs (+97 lines), MockRendererOptions.cs and ContinuousMpegTsPublisher.cs (+44 lines) grow.

## 8. Cyclic Dependency in DesktopDlnaCast.Media.Interop (DesktopDlnaCast.Media.Interop)

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: DesktopDlnaCast.Media.Interop' DesktopDlnaCast.Media.Interop.Native

**Classes:** DesktopDlnaCast.Media.Interop.NativeMediaCaptureSession; DesktopDlnaCast.Media.Interop.Native.NativeMethods

**Emerged in:** d825c6b1b8

**How:** The cycle was already there in the initial import, which added both namespaces together. NativeMediaCaptureSession (and NativeMediaCaptureSessionFactory) in DesktopDlnaCast.Media.Interop call NativeMethods in the .Native sub-namespace. NativeMethods in turn uses NativeAbi.LibraryName, and NativeAbi is declared in the parent namespace DesktopDlnaCast.Media.Interop, in every [DllImport] attribute. So each namespace depends on the other.

**Timeline:**

- `d825c6b1b8`: Initial import adds NativeAbi (namespace DesktopDlnaCast.Media.Interop), NativeMethods/NativeMediaSessionHandle (namespace .Native) whose DllImports reference NativeAbi.LibraryName, and NativeMediaCaptureSession/Factory, which use NativeMethods and NativeResult from .Native. This closes the cycle.
- `17c23aa7cd`: Adds the AudioOnly/AudioProfile fields to the native structures and bumps NativeAbi.Version. Both sides of the cycle keep their dependencies on each other.

## 9. Feature Concentration in DesktopDlnaCast.Media.Interop (DesktopDlnaCast.Media.Interop)

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [NativeAbi' NativeMediaCaptureSession' NativeMediaCaptureSessionFactory' NativeMediaException]' [WindowsDisplayCaptureSourceProvider' MonitorInfo' NativeRectangle]' [WindowsDisplayPreviewProvider' BitmapInfo' BitmapInfoHeader]. LCC (Lack of Component Cohesion) = 0'3

**Classes:** DesktopDlnaCast.Media.Interop.NativeAbi; DesktopDlnaCast.Media.Interop.NativeMediaCaptureSession; DesktopDlnaCast.Media.Interop.NativeMediaCaptureSessionFactory; DesktopDlnaCast.Media.Interop.NativeMediaException; DesktopDlnaCast.Media.Interop.WindowsDisplayCaptureSourceProvider; DesktopDlnaCast.Media.Interop.MonitorInfo; DesktopDlnaCast.Media.Interop.NativeRectangle; DesktopDlnaCast.Media.Interop.WindowsDisplayPreviewProvider; DesktopDlnaCast.Media.Interop.BitmapInfo; DesktopDlnaCast.Media.Interop.BitmapInfoHeader

**Emerged in:** d825c6b1b8

**How:** The initial import already put two unrelated groups of classes in the DesktopDlnaCast.Media.Interop namespace: the native capture-session wrapper (NativeAbi, NativeMediaCaptureSession, NativeMediaCaptureSessionFactory, NativeMediaException) and the user32 monitor enumeration (WindowsDisplayCaptureSourceProvider with its private MonitorInfo/NativeRectangle structs). Neither group references the other. My evidence is weak on one point: I could not check Designite's threshold. If the tool only flags a ratio of about 0.3 (three independent groups over ten classes, the reported LCC), the first two groups (2 over 7, about 0.29) may have fallen just below it, and the smell would instead have emerged in 9d13cbe4c9.

**Timeline:**

- `d825c6b1b8`: Adds the native session group (NativeAbi, NativeMediaCaptureSession, NativeMediaCaptureSessionFactory, NativeMediaException) and, unconnected to it, WindowsDisplayCaptureSourceProvider with its MonitorInfo/NativeRectangle structs, all in the same namespace.
- `9d13cbe4c9`: 'Show preview of display' adds WindowsDisplayPreviewProvider with private BitmapInfo/BitmapInfoHeader structs (GDI screenshot preview). It is a third group, independent of the other two, which raises LCC to 0.3.
- `9970d62fb5`: 'Add window-only casting feature' gives WindowsDisplayCaptureSourceProvider window enumeration (EnumWindows, GetWindowRect with NativeRectangle, DWM checks) and WindowsDisplayPreviewProvider window-DC preview. This adds responsibilities to the separate groups without connecting them.

## 10. Unstable Dependency in DesktopDlnaCast.Media.Interop.Native (DesktopDlnaCast.Media.Interop)

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): DesktopDlnaCast.Media.Interop

**Classes:** DesktopDlnaCast.Media.Interop.Native.NativeAbi

**Emerged in:** d825c6b1b8

**How:** The dependency was already in the initial import: every DllImport in NativeMethods in the .Native namespace references NativeAbi.LibraryName, and NativeAbi lives in the parent DesktopDlnaCast.Media.Interop namespace. That parent namespace has more outgoing dependencies (Core.Abstractions, Core.Models, .Native) than incoming ones, so it is less stable than .Native, which depends on it.

**Timeline:**

- `d825c6b1b8`: Adds NativeAbi in DesktopDlnaCast.Media.Interop and NativeMethods in .Native, which uses NativeAbi.LibraryName. The Interop namespace itself depends on Core.Abstractions, Core.Models and .Native, so .Native ends up depending on a less stable component.
- `17c23aa7cd`: Changes NativeAbi.Version from 4 to 6 and extends the native structures. The dependency of .Native on NativeAbi stays.

## 11. Scattered Functionality in DesktopDlnaCast.MockRenderer (DesktopDlnaCast.MockRenderer)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: DesktopDlnaCast.MockRenderer.Discovery' DesktopDlnaCast.MockRenderer.Diagnostics

**Classes:** DesktopDlnaCast.MockRenderer.Discovery.MockSsdpResponder; DesktopDlnaCast.MockRenderer.Diagnostics.MockRendererEventStore

**Emerged in:** d825c6b1b8

**How:** The smell was already present in the initial import. The commit added both MockSsdpResponder (Discovery) and MockRendererEventStore (Diagnostics), and MockSsdpResponder takes a MockRendererEventStore and records SsdpReady and SsdpSearchReceived events in it, so one concern is split across the Discovery and Diagnostics namespaces. No later commit changed either file.

**Timeline:**

- `d825c6b1b8`: Initial import added tools/MockRenderer/Discovery/MockSsdpResponder.cs and tools/MockRenderer/Diagnostics/MockRendererEventStore.cs. The SSDP responder depends on the event store to record discovery events. git_log shows no later change to either file.

## 12. Scattered Functionality in DesktopDlnaCast.MockRenderer (DesktopDlnaCast.MockRenderer)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: DesktopDlnaCast.MockRenderer.Soap' DesktopDlnaCast.MockRenderer.Diagnostics

**Classes:** DesktopDlnaCast.MockRenderer.Soap.MockSoapCodec; DesktopDlnaCast.MockRenderer.Diagnostics.MockRendererEventStore

**Emerged in:** d825c6b1b8

**How:** The smell was already present in the initial import. The commit added both the static MockSoapCodec (SOAP request parsing and building responses and faults) and MockRendererEventStore. Both are bounded message-handling helpers of the mock renderer, placed in separate Soap and Diagnostics namespaces. Neither file changed afterwards, so the scattering dates from that commit.

**Timeline:**

- `d825c6b1b8`: Initial import added tools/MockRenderer/Soap/MockSoapCodec.cs and tools/MockRenderer/Diagnostics/MockRendererEventStore.cs. git_log shows no later change to either file.

## 13. Scattered Functionality in DesktopDlnaCast.MockRenderer (DesktopDlnaCast.MockRenderer)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: DesktopDlnaCast.MockRenderer.Diagnostics' DesktopDlnaCast.Streaming.Validation

**Classes:** DesktopDlnaCast.MockRenderer.Diagnostics.MockRendererEventStore; DesktopDlnaCast.Streaming.Validation.MpegTsInspector

**Emerged in:** d825c6b1b8

**How:** The smell was already present in the initial import. The commit added both MockRendererEventStore in the MockRenderer tool and MpegTsInspector (MPEG-TS stream validation) in DesktopDlnaCast.Streaming, so the concern was already spread across the two components. MockRendererEventStore never changed later. MpegTsInspector got only a small change in 17c23aa7cd (an optional requireVideo parameter in Complete for audio-only streams), and that change did not create the scattering.

**Timeline:**

- `d825c6b1b8`: Initial import added src/DesktopDlnaCast.Streaming/Validation/MpegTsInspector.cs and tools/MockRenderer/Diagnostics/MockRendererEventStore.cs.

## 14. Cyclic Dependency in DesktopDlnaCast.Upnp.Description (DesktopDlnaCast.Upnp)

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: DesktopDlnaCast.Upnp.Description' DesktopDlnaCast.Upnp.Discovery

**Classes:** DesktopDlnaCast.Upnp.Description.DeviceDescriptionClient; DesktopDlnaCast.Upnp.Description.DeviceDescriptionParser; DesktopDlnaCast.Upnp.Discovery.SsdpDiscoveryService

**Emerged in:** d825c6b1b8

**How:** The smell was already there in the first commit, which added the whole DesktopDlnaCast.Upnp project in one import. In that commit, DeviceDescriptionParser (Description) uses Discovery.SsdpUsn.TryGetUdn to normalise the UDN, and SsdpDiscoveryService (Discovery) takes an IDeviceDescriptionClient and uses RendererDeviceDescription from Description, so the two namespaces depend on each other.

**Timeline:**

- `d825c6b1b8`: Initial import added DeviceDescriptionClient, DeviceDescriptionParser (which imports DesktopDlnaCast.Upnp.Discovery and calls SsdpUsn.TryGetUdn) and SsdpDiscoveryService (which imports DesktopDlnaCast.Upnp.Description and uses IDeviceDescriptionClient/RendererDeviceDescription). This closed the Description<->Discovery cycle. No later commit changed these files.

## 15. Unstable Dependency in DesktopDlnaCast.Upnp.Description (DesktopDlnaCast.Upnp)

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): DesktopDlnaCast.Upnp.Http

**Classes:** DesktopDlnaCast.Upnp.Description.BoundedHttpContentReader

**Emerged in:** d825c6b1b8

**How:** The smell was already there in the first commit, which imported the whole Upnp project at once. In it, DeviceDescriptionClient in Description imports DesktopDlnaCast.Upnp.Http and calls BoundedHttpContentReader.ReadAsync. Description is used by many namespaces (Control, Capabilities, Soap, Rendering, Transport, Discovery), so it is more stable than the small Http namespace it depends on.

**Timeline:**

- `d825c6b1b8`: Initial import added Http/BoundedHttpContentReader and DeviceDescriptionClient, which reads description bodies through BoundedHttpContentReader.ReadAsync. Many other Upnp namespaces depend on Description. Neither the Http, Description nor Discovery files changed after this; the only later Upnp change (17c23aa7cd) touched just Metadata.

## 16. Unstable Dependency in DesktopDlnaCast.Upnp.Soap (DesktopDlnaCast.Upnp)

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): DesktopDlnaCast.Upnp.Http

**Classes:** DesktopDlnaCast.Upnp.Soap.BoundedHttpContentReader

**Emerged in:** d825c6b1b8

**How:** The smell was already there in the first commit, which imported the whole Upnp project at once. In it, UpnpSoapClient in Soap imports DesktopDlnaCast.Upnp.Http and calls BoundedHttpContentReader.ReadAsync to read SOAP responses. Soap is used by Capabilities, Control, Rendering and Transport, so it is more stable than the Http namespace it depends on.

**Timeline:**

- `d825c6b1b8`: Initial import added Http/BoundedHttpContentReader and Soap/UpnpSoapClient, which reads response bodies through BoundedHttpContentReader.ReadAsync. Capabilities, Control, Rendering and Transport depend on Soap. These files were not changed by any later commit.

## 17. Feature Concentration in DesktopDlnaCast.Upnp.Tests.Discovery (DesktopDlnaCast.Upnp.Tests)

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [LanAddressPolicyTests]' [SsdpDiscoveryServiceTests' TestInterfaceProvider' TestSearchTransport' TestDescriptionClient]' [SsdpResponseParserTests]' [UdpSsdpSearchTransportTests]. LCC (Lack of Component Cohesion) = 0'57

**Classes:** DesktopDlnaCast.Upnp.Tests.Discovery.LanAddressPolicyTests; DesktopDlnaCast.Upnp.Tests.Discovery.SsdpDiscoveryServiceTests; DesktopDlnaCast.Upnp.Tests.Discovery.TestInterfaceProvider; DesktopDlnaCast.Upnp.Tests.Discovery.TestSearchTransport; DesktopDlnaCast.Upnp.Tests.Discovery.TestDescriptionClient; DesktopDlnaCast.Upnp.Tests.Discovery.SsdpResponseParserTests; DesktopDlnaCast.Upnp.Tests.Discovery.UdpSsdpSearchTransportTests

**Emerged in:** d825c6b1b8

**How:** The smell was already there in the initial import d825c6b1b8. That commit added all four Discovery test files together: LanAddressPolicyTests, SsdpDiscoveryServiceTests (with its TestInterfaceProvider, TestSearchTransport and TestDescriptionClient doubles), SsdpResponseParserTests and UdpSsdpSearchTransportTests. Each of these tests a different production class and none of them depends on another, so the namespace splits into four unrelated groups (LCC 0.57).

**Timeline:**

- `d825c6b1b8`: Initial import added tests/DesktopDlnaCast.Upnp.Tests/Discovery with the four separate test classes and the doubles that SsdpDiscoveryServiceTests uses. The smell was present from the start. No later commit up to 38d127866c changed these files.

## 18. Scattered Functionality in DesktopDlnaCast.Upnp.Tests.Rendering (DesktopDlnaCast.Upnp.Tests)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: DesktopDlnaCast.Upnp.Tests.Soap' DesktopDlnaCast.Upnp.Rendering

**Classes:** DesktopDlnaCast.Upnp.Tests.Soap.UpnpSoapClientTests; DesktopDlnaCast.Upnp.Rendering.RenderingControlClient

**Emerged in:** d825c6b1b8

**How:** The smell was already there in the initial import d825c6b1b8. In that commit RenderingControlClient (Rendering) calls UpnpSoapClient.InvokeAsync and uses SoapActionResponseParser to send the GetVolume/SetVolume actions, and UpnpSoapClientTests (Tests.Soap) exercises the same UpnpSoapClient.InvokeAsync. So the SOAP-invocation concern is split across the Rendering and Tests.Soap components.

**Timeline:**

- `d825c6b1b8`: Initial import added RenderingControlClient, which is built on UpnpSoapClient and SoapActionResponseParser, and UpnpSoapClientTests, which tests UpnpSoapClient.InvokeAsync. Neither file changed afterwards. The only later Upnp change, in 17c23aa7cd, touched only the Metadata classes.
