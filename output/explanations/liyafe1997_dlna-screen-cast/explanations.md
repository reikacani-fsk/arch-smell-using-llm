# How the architectural smells of liyafe1997/dlna-screen-cast emerged

## 1. Feature Concentration in DesktopDlnaCast.App (DesktopDlnaCast.App)

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [App' MainWindow' Program]' [DisplayPickerTemplateSelector]' [IMainWindow_Bindings]' [IMainWindow_BindingsScopeConnector]. LCC (Lack of Component Cohesion) = 0'67

**Classes:** DesktopDlnaCast.App.App; DesktopDlnaCast.App.DisplayPickerTemplateSelector; DesktopDlnaCast.App.MainWindow; DesktopDlnaCast.App.Program; DesktopDlnaCast.App.IMainWindow_Bindings; DesktopDlnaCast.App.IMainWindow_BindingsScopeConnector

**Emerged in:** 9d13cbe4c9

**How:** Commit 9d13cbe4c9 ("Show preview of display") added DisplayPickerTemplateSelector, a DataTemplateSelector subclass in namespace DesktopDlnaCast.App. No other type in the namespace names it in C# code; only MainWindow.xaml uses it. This made it a sixth type that forms a group of its own. Before it, the namespace had only 5 types (App, MainWindow, Program and the IMainWindow_Bindings / IMainWindow_BindingsScopeConnector types that the compiler generates for MainWindow's x:Bind bindings), which is not above the threshold of 5. Afterwards there are 6 types in 4 groups, so LCC = 4/6 = 0.67.

**Timeline:**

- `d825c6b1b8`: The initial import added App (App.xaml.cs), MainWindow (MainWindow.xaml.cs, whose XAML already uses x:Bind, so the IMainWindow_Bindings and IMainWindow_BindingsScopeConnector types are generated) and the tools' Program classes. That gave 5 types in the component, which does not exceed the 5-type threshold, so there was no smell yet.
- `9d13cbe4c9`: Added DisplayPickerTemplateSelector to namespace DesktopDlnaCast.App as part of the display-preview feature. It is used only from MainWindow.xaml and is not linked to any other type in the namespace. The component reached 6 types in 4 independent groups (LCC 0.67), and the smell emerged.

## 2. Cyclic Dependency in DesktopDlnaCast.Core.Abstractions (DesktopDlnaCast.Core)

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: DesktopDlnaCast.Core.Abstractions' DesktopDlnaCast.Core.Casting

**Classes:** DesktopDlnaCast.Core.Abstractions.IStaticMediaTestSession; DesktopDlnaCast.Core.Casting.AudioCastProfileSelector; DesktopDlnaCast.Core.Casting.LiveCastSession

**Emerged in:** d825c6b1b8

**How:** The cycle was already there in the initial import. Services.cs in Abstractions declares ICastSession and IStaticMediaTestSession, whose State/StopReason properties name the Casting enums CastSessionState and CastStopReason. In the other direction, Casting's LiveCastSession implements ICastSession, StaticMediaTestSession implements IStaticMediaTestSession and UnavailableMediaCaptureSessionFactory implements IMediaCaptureSessionFactory, which closes the loop Abstractions -> Casting -> Abstractions.

**Timeline:**

- `d825c6b1b8`: Initial import adds Abstractions/Services.cs, whose session interfaces name CastSessionState and CastStopReason (in Casting), together with the Casting classes LiveCastSession, StaticMediaTestSession and UnavailableMediaCaptureSessionFactory, which implement Abstractions interfaces. The cycle exists from this commit on.
- `17c23aa7cd`: Adds AudioCastProfileSelector to Casting ("Add audio only support"). The tool lists it as a participant, but in the code it only names the Models enum AudioCastProfile, so it does not change the cycle.
- `1505a605c6`: Adds the MediaPipelineFailed value to CastStopReason and extends LiveCastSession. Both sides of the cycle stay in place.

## 3. Feature Concentration in DesktopDlnaCast.Core.Abstractions (DesktopDlnaCast.Core)

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [IDlnaDiscoveryService]' [IDlnaRendererClient]' [IRendererCapabilityProbe]' [IStreamPublisher]' [ILiveStreamPublisher]' [IMediaCaptureSession' IMediaCaptureSessionFactory]' [IDisplayCaptureSourceProvider]' [IDisplayPreviewProvider]' [IUserSettingsStore]' [INetworkInterfaceSelector]' [IStreamMetadataFactory]' [ICompatibilityProfileStore]' [IStaticMediaTestSession]' [ICastSession]. LCC (Lack of Component Cohesion) = 0'93

**Classes:** DesktopDlnaCast.Core.Abstractions.IDlnaDiscoveryService; DesktopDlnaCast.Core.Abstractions.IDlnaRendererClient; DesktopDlnaCast.Core.Abstractions.IRendererCapabilityProbe; DesktopDlnaCast.Core.Abstractions.IStreamPublisher; DesktopDlnaCast.Core.Abstractions.ILiveStreamPublisher; DesktopDlnaCast.Core.Abstractions.IMediaCaptureSession; DesktopDlnaCast.Core.Abstractions.IMediaCaptureSessionFactory; DesktopDlnaCast.Core.Abstractions.IDisplayCaptureSourceProvider; DesktopDlnaCast.Core.Abstractions.IDisplayPreviewProvider; DesktopDlnaCast.Core.Abstractions.IUserSettingsStore; DesktopDlnaCast.Core.Abstractions.INetworkInterfaceSelector; DesktopDlnaCast.Core.Abstractions.IStreamMetadataFactory; DesktopDlnaCast.Core.Abstractions.ICompatibilityProfileStore; DesktopDlnaCast.Core.Abstractions.IStaticMediaTestSession; DesktopDlnaCast.Core.Abstractions.ICastSession

**Emerged in:** d825c6b1b8

**How:** The smell was present from the initial import. Services.cs put 14 unrelated service interfaces (discovery, renderer control, capability probe, publishers, capture, settings, network selection, metadata, compatibility store, sessions) into the one Abstractions namespace. Only IMediaCaptureSessionFactory -> IMediaCaptureSession links two of them, which gives 13 groups out of 14 types (LCC 0.93).

**Timeline:**

- `d825c6b1b8`: Initial import creates Abstractions/Services.cs with 14 mostly independent interfaces (LCC = 13/14 = 0.93).
- `17c23aa7cd`: Adds CreateAudioItem to IStreamMetadataFactory, so the namespace takes on audio-only casting as well.
- `9d13cbe4c9`: "Show preview of display" adds another independent interface, IDisplayPreviewProvider (15 types, 14 groups, LCC 0.93).

## 4. Unstable Dependency in DesktopDlnaCast.Core.Abstractions (DesktopDlnaCast.Core)

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): DesktopDlnaCast.Core.Casting

**Classes:** DesktopDlnaCast.Core.Abstractions.CastSessionState; DesktopDlnaCast.Core.Abstractions.CastStopReason

**Emerged in:** d825c6b1b8

**How:** The smell was present from the initial import. Abstractions (Services.cs) depends only on the Casting enums CastSessionState and CastStopReason (CastFailure is a record and does not count), and many types in App, Streaming, Upnp, Media.Interop, tests and tools use it, so its instability is very low. Casting depends on many Abstractions interfaces and is used by fewer types, which makes it less stable than the Abstractions namespace that depends on it.

**Timeline:**

- `d825c6b1b8`: Initial import: ICastSession and IStaticMediaTestSession in Abstractions name CastSessionState and CastStopReason in Casting. Abstractions is used by about 25 files across all projects, while Casting depends on several Abstractions interfaces, so Casting has the higher instability.
- `17c23aa7cd`: Adds AudioCastProfileSelector to Casting, adding one more Casting type that depends on outside types (the Models enum AudioCastProfile).
- `1505a605c6`: Adds MediaPipelineFailed to CastStopReason, a change to the unstable component that Abstractions depends on.

## 5. Feature Concentration in DesktopDlnaCast.Core.Models (DesktopDlnaCast.Core)

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [CaptureSourceKind]' [AspectRatioMode]' [AudioCaptureBackend]' [MediaVideoProcessorBackend]' [StreamMode]' [QualityProfile]' [AudioCastProfile]. LCC (Lack of Component Cohesion) = 1

**Classes:** DesktopDlnaCast.Core.Models.CaptureSourceKind; DesktopDlnaCast.Core.Models.AspectRatioMode; DesktopDlnaCast.Core.Models.AudioCaptureBackend; DesktopDlnaCast.Core.Models.MediaVideoProcessorBackend; DesktopDlnaCast.Core.Models.StreamMode; DesktopDlnaCast.Core.Models.QualityProfile; DesktopDlnaCast.Core.Models.AudioCastProfile

**Emerged in:** f40898566c

**How:** "Add aspect ratio and custom resolution options" added the AspectRatioMode enum to MediaCaptureModels.cs. This raised the number of types in Models (only enums count, since the records are excluded) from 5 to 6, which passes the more-than-5 threshold. None of the enums depends on another, so LCC = 6/6 = 1.

**Timeline:**

- `d825c6b1b8`: Initial import adds the Models enums CaptureSourceKind, MediaVideoProcessorBackend, StreamMode and QualityProfile, none of which depends on another (4 types, below the threshold).
- `17c23aa7cd`: Adds the independent enum AudioCastProfile to StreamingModels.cs (5 types, still below the threshold).
- `f40898566c`: Adds the independent enum AspectRatioMode to MediaCaptureModels.cs. With 6 unrelated types and LCC = 1, the smell emerges.
- `e455da10ce`: "Improve auto mute experience" adds a seventh independent enum, AudioCaptureBackend (7 groups out of 7 types).

## 6. Feature Concentration in DesktopDlnaCast.Core.Tests.Casting (DesktopDlnaCast.Core.Tests)

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [AudioCastProfileSelectorTests]' [CastSessionStateMachineTests]' [LiveCastSessionTests' FakeMediaSession' FakeMediaSessionFactory' FakeLivePublisher' FakeRendererClient' FakeCapabilityProbe' FakeMetadataFactory' StaticMediaTestSessionTests' FakeStreamPublisher]' [ListSearchExtensions]. LCC (Lack of Component Cohesion) = 0'33

**Classes:** DesktopDlnaCast.Core.Tests.Casting.AudioCastProfileSelectorTests; DesktopDlnaCast.Core.Tests.Casting.CastSessionStateMachineTests; DesktopDlnaCast.Core.Tests.Casting.LiveCastSessionTests; DesktopDlnaCast.Core.Tests.Casting.FakeMediaSession; DesktopDlnaCast.Core.Tests.Casting.FakeMediaSessionFactory; DesktopDlnaCast.Core.Tests.Casting.FakeLivePublisher; DesktopDlnaCast.Core.Tests.Casting.FakeRendererClient; DesktopDlnaCast.Core.Tests.Casting.FakeCapabilityProbe; DesktopDlnaCast.Core.Tests.Casting.FakeMetadataFactory; DesktopDlnaCast.Core.Tests.Casting.ListSearchExtensions; DesktopDlnaCast.Core.Tests.Casting.StaticMediaTestSessionTests; DesktopDlnaCast.Core.Tests.Casting.FakeStreamPublisher

**Emerged in:** d825c6b1b8

**How:** The smell was already there in the initial import d825c6b1b8, which added the Casting test namespace with 11 types in 3 unrelated groups (LCC = 3/11 ≈ 0.27, above the 0.2 threshold). The groups are: CastSessionStateMachineTests, which uses only production types; the LiveCastSessionTests/StaticMediaTestSessionTests fixtures with their nested fakes; and the top-level ListSearchExtensions helper. ListSearchExtensions is only reached through an extension-method call (events.IndexOf(...)) that never names the class, so it forms a group of its own.

**Timeline:**

- `d825c6b1b8`: Initial import adds CastSessionStateMachineTests.cs, LiveCastSessionTests.cs and StaticMediaTestSessionTests.cs. LiveCastSessionTests.cs contains the nested fakes FakeMediaSession, FakeMediaSessionFactory, FakeLivePublisher, FakeRendererClient, FakeCapabilityProbe and FakeMetadataFactory, plus a top-level internal static ListSearchExtensions class. StaticMediaTestSessionTests.cs contains FakeCapabilityProbe, FakeMetadataFactory, FakeStreamPublisher and FakeRendererClient. Result: 11 types in 3 groups (LCC ≈ 0.27), so the smell is present from the start.
- `17c23aa7cd`: 'Add audio only support' adds AudioCastProfileSelectorTests.cs. It depends only on the production AudioCastProfileSelector and AudioCastProfile and on no other test type, so it becomes a fourth independent group: 12 types, LCC rises to 0.33.

## 7. Scattered Functionality in DesktopDlnaCast.IntegrationTests.MockRenderer (DesktopDlnaCast.IntegrationTests)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: DesktopDlnaCast.MockRenderer' DesktopDlnaCast.Streaming.Publishing' DesktopDlnaCast.Upnp.Transport' DesktopDlnaCast.MockRenderer.Diagnostics

**Classes:** DesktopDlnaCast.MockRenderer.MockRendererHost; DesktopDlnaCast.Streaming.Publishing.StaticTestClipPublisher; DesktopDlnaCast.Upnp.Transport.AvTransportClient; DesktopDlnaCast.MockRenderer.Diagnostics.MockRendererEventStore; DesktopDlnaCast.Streaming.Publishing.ContinuousMpegTsPublisher

**Emerged in:** d825c6b1b8

**How:** The smell has been there since the initial import (d825c6b1b8 "First commit"), which added StaticMediaDlnaFlowTests in DesktopDlnaCast.IntegrationTests.MockRenderer together with the classes it calls. Several of its test methods each call exactly the same four components: they start a MockRendererHost (DesktopDlnaCast.MockRenderer), start and feed a StaticTestClipPublisher or ContinuousMpegTsPublisher (Streaming.Publishing), drive AvTransportClient.SetTransportUriAsync/PlayAsync/StopAsync (Upnp.Transport) and read MockRendererEventStore.Snapshot() (MockRenderer.Diagnostics). Examples are HeadPullHonorsDelay..., InjectedMidstreamDisconnect... and ContinuousPublisherFeedsKeyframeAwareMpegTs....

**Timeline:**

- `d825c6b1b8`: Initial import. It adds MockRendererHost, MockRendererEventStore, StaticTestClipPublisher, ContinuousMpegTsPublisher and AvTransportClient, plus StaticMediaDlnaFlowTests. Several of the test methods each call methods of exactly these four components: MockRenderer, Streaming.Publishing, Upnp.Transport and MockRenderer.Diagnostics. The smell is present from this commit.
- `17c23aa7cd`: "Add audio only support" adds the test ContinuousPublisherFeedsDeclaredMp3AudioToMockRenderer. It is one more method calling the same four components (MockRendererHost.StartAsync, ContinuousMpegTsPublisher.StartAsync/PublishAsync/StopAsync, AvTransportClient.SetTransportUriAsync/PlayAsync/StopAsync, Events.Snapshot), so the smell gets worse.

## 8. Cyclic Dependency in DesktopDlnaCast.Media.Interop (DesktopDlnaCast.Media.Interop)

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: DesktopDlnaCast.Media.Interop' DesktopDlnaCast.Media.Interop.Native

**Classes:** DesktopDlnaCast.Media.Interop.NativeMediaCaptureSession; DesktopDlnaCast.Media.Interop.Native.NativeMethods

**Emerged in:** d825c6b1b8

**How:** The cycle was already there in the initial import, which added the Interop project with both namespaces. NativeMediaCaptureSession and NativeMediaCaptureSessionFactory in DesktopDlnaCast.Media.Interop call NativeMethods and use NativeResult and NativeMediaSessionHandle from DesktopDlnaCast.Media.Interop.Native. In the other direction, NativeMethods in the Native namespace names NativeAbi.LibraryName (from the parent Interop namespace) in every [DllImport].

**Timeline:**

- `d825c6b1b8`: Initial import added NativeAbi, NativeMediaCaptureSession and NativeMediaCaptureSessionFactory to DesktopDlnaCast.Media.Interop, and NativeMethods, NativeResult, NativeStructures and NativeMediaSessionHandle to DesktopDlnaCast.Media.Interop.Native. Interop uses the Native types and NativeMethods uses NativeAbi, which closes the cycle.

## 9. Feature Concentration in DesktopDlnaCast.Media.Interop (DesktopDlnaCast.Media.Interop)

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [NativeAbi' NativeMediaCaptureSession' NativeMediaCaptureSessionFactory' NativeMediaException]' [WindowsDisplayCaptureSourceProvider' MonitorInfo' NativeRectangle]' [WindowsDisplayPreviewProvider' BitmapInfo' BitmapInfoHeader]. LCC (Lack of Component Cohesion) = 0'3

**Classes:** DesktopDlnaCast.Media.Interop.NativeAbi; DesktopDlnaCast.Media.Interop.NativeMediaCaptureSession; DesktopDlnaCast.Media.Interop.NativeMediaCaptureSessionFactory; DesktopDlnaCast.Media.Interop.NativeMediaException; DesktopDlnaCast.Media.Interop.WindowsDisplayCaptureSourceProvider; DesktopDlnaCast.Media.Interop.MonitorInfo; DesktopDlnaCast.Media.Interop.NativeRectangle; DesktopDlnaCast.Media.Interop.WindowsDisplayPreviewProvider; DesktopDlnaCast.Media.Interop.BitmapInfo; DesktopDlnaCast.Media.Interop.BitmapInfoHeader

**Emerged in:** d825c6b1b8

**How:** The smell was already there in the initial import. DesktopDlnaCast.Media.Interop then had 7 types in 2 unrelated groups: the native-session group (NativeAbi, NativeMediaCaptureSession, NativeMediaCaptureSessionFactory, NativeMediaException) and the monitor-enumeration group (WindowsDisplayCaptureSourceProvider with its nested MonitorInfo and NativeRectangle). That gives LCC = 2/7 ≈ 0.29, which is at least 0.2.

**Timeline:**

- `d825c6b1b8`: Initial import added the native-session classes and the separate, unrelated WindowsDisplayCaptureSourceProvider (with its nested MonitorInfo and NativeRectangle structs) to the same namespace: 2 groups out of 7 types.
- `9d13cbe4c9`: 'Show preview of display' added WindowsDisplayPreviewProvider with its nested BitmapInfo and BitmapInfoHeader structs. This third, independent group (GDI preview capture) raised LCC to 3/10 = 0.3.
- `9970d62fb5`: 'Add window-only casting feature' added window enumeration (EnumWindows and related calls) to WindowsDisplayCaptureSourceProvider and window-preview logic to WindowsDisplayPreviewProvider. Both groups took on more responsibilities, but no link to the other groups was added.

## 10. Unstable Dependency in DesktopDlnaCast.Media.Interop.Native (DesktopDlnaCast.Media.Interop)

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): DesktopDlnaCast.Media.Interop

**Classes:** DesktopDlnaCast.Media.Interop.Native.NativeAbi

**Emerged in:** d825c6b1b8

**How:** The smell was already there in the initial import. The small Native namespace's only outside dependency is NativeAbi in the parent Interop namespace, used by NativeMethods for the library name. It is used by NativeMediaCaptureSession, NativeMediaCaptureSessionFactory and NativeAbiLayoutTests, so its instability is low (about 1/4). The Interop namespace depends on many Native and Core types and is used by only a few, so it is less stable than Native.

**Timeline:**

- `d825c6b1b8`: Initial import created DesktopDlnaCast.Media.Interop.Native, whose NativeMethods names NativeAbi.LibraryName from DesktopDlnaCast.Media.Interop. Interop has a high efferent coupling: it depends on the Native types plus Core abstractions and models such as IMediaCaptureSession, IMediaCaptureSessionFactory and IDisplayCaptureSourceProvider.

## 11. Scattered Functionality in DesktopDlnaCast.MockRenderer (DesktopDlnaCast.MockRenderer)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: DesktopDlnaCast.MockRenderer.Discovery' DesktopDlnaCast.MockRenderer.Diagnostics

**Classes:** DesktopDlnaCast.MockRenderer.Discovery.MockSsdpResponder; DesktopDlnaCast.MockRenderer.Diagnostics.MockRendererEventStore

**Emerged in:** d825c6b1b8

**How:** The smell was already there in the first commit (d825c6b1b8), which added the whole MockRenderer tool at once. In the root MockRenderer namespace, MockRendererHost.StartAsync calls responder.Start() (Discovery) and Events.Record (Diagnostics), and MockRendererHost.DisposeAsync calls ssdpResponder.DisposeAsync() (Discovery) and Events.Record (Diagnostics). That gives two methods that call exactly the same pair of components, so the SSDP-lifecycle-plus-logging concern is split across Discovery and Diagnostics.

**Timeline:**

- `d825c6b1b8`: Initial import added MockRendererHost, MockSsdpResponder and MockRendererEventStore together. StartAsync and DisposeAsync each call a MockSsdpResponder method and MockRendererEventStore.Record, and nothing in any other component.

## 12. Scattered Functionality in DesktopDlnaCast.MockRenderer (DesktopDlnaCast.MockRenderer)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: DesktopDlnaCast.MockRenderer.Soap' DesktopDlnaCast.MockRenderer.Diagnostics

**Classes:** DesktopDlnaCast.MockRenderer.Soap.MockSoapCodec; DesktopDlnaCast.MockRenderer.Diagnostics.MockRendererEventStore

**Emerged in:** d825c6b1b8

**How:** The smell was already there in the first commit (d825c6b1b8), which added the MockRenderer tool. MockRendererHost.HandleAvTransportAsync and HandleConnectionManagerAsync each call MockSoapCodec.ReadRequestAsync (Soap) and Events.Record (Diagnostics), and calls in their own namespace (WriteFaultAsync and others) don't count. So two methods call exactly {Soap, Diagnostics}, and SOAP request handling is split across those two components.

**Timeline:**

- `d825c6b1b8`: Initial import added MockRendererHost, MockSoapCodec and MockRendererEventStore. The two SOAP control handlers, HandleAvTransportAsync and HandleConnectionManagerAsync, both parse the request through MockSoapCodec and log through MockRendererEventStore.Record.

## 13. Scattered Functionality in DesktopDlnaCast.MockRenderer (DesktopDlnaCast.MockRenderer)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: DesktopDlnaCast.MockRenderer.Diagnostics' DesktopDlnaCast.Streaming.Validation

**Classes:** DesktopDlnaCast.MockRenderer.Diagnostics.MockRendererEventStore; DesktopDlnaCast.Streaming.Validation.MpegTsInspector

**Emerged in:** d825c6b1b8

**How:** The smell was already there in the first commit (d825c6b1b8), which added the MockRenderer tool and the Streaming project, including MpegTsInspector. MockRendererHost.PullMediaAsync calls inspector.Push (Streaming.Validation) and Events.Record (Diagnostics), and RecordMediaValidation calls inspector.Complete and Events.Record. So two methods call exactly {Diagnostics, Streaming.Validation}, and the media-validation concern is split across both.

**Timeline:**

- `d825c6b1b8`: Initial import added MockRendererHost.PullMediaAsync and RecordMediaValidation. Each calls MpegTsInspector methods (Push, Complete) and MockRendererEventStore.Record.

## 14. Cyclic Dependency in DesktopDlnaCast.Upnp.Description (DesktopDlnaCast.Upnp)

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: DesktopDlnaCast.Upnp.Description' DesktopDlnaCast.Upnp.Discovery

**Classes:** DesktopDlnaCast.Upnp.Description.DeviceDescriptionClient; DesktopDlnaCast.Upnp.Description.DeviceDescriptionParser; DesktopDlnaCast.Upnp.Discovery.SsdpDiscoveryService

**Emerged in:** d825c6b1b8

**How:** The smell was already present in the first commit that added these classes, the initial import d825c6b1b8. In it, DeviceDescriptionParser (Description) calls SsdpUsn.TryGetUdn from Discovery, and SsdpDiscoveryService (Discovery) takes an IDeviceDescriptionClient from Description, which closes the Description ↔ Discovery cycle.

**Timeline:**

- `d825c6b1b8`: Initial import added DeviceDescriptionClient, DeviceDescriptionParser and IDeviceDescriptionClient (Description) and SsdpDiscoveryService and SsdpUsn (Discovery). The parser depends on Discovery.SsdpUsn, and the discovery service depends on Description.IDeviceDescriptionClient, so the cycle exists from the start. None of these files changed again up to 38d127866c.

## 15. Unstable Dependency in DesktopDlnaCast.Upnp.Description (DesktopDlnaCast.Upnp)

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): DesktopDlnaCast.Upnp.Http

**Classes:** DesktopDlnaCast.Upnp.Description.BoundedHttpContentReader

**Emerged in:** d825c6b1b8

**How:** The smell was already present in the initial import d825c6b1b8. There DeviceDescriptionClient (Description) calls the internal helper Http.BoundedHttpContentReader. Http has few incoming uses (Description, Soap and the DI extensions) and one outgoing dependency, on Core's DesktopDlnaCastOptions, so it is less stable than Description, which tests and other Upnp classes use heavily.

**Timeline:**

- `d825c6b1b8`: Initial import added the Http namespace (BoundedHttpContentReader; UpnpHttpTransport, which depends on Core's DesktopDlnaCastOptions) and DeviceDescriptionClient, which reads response bodies through BoundedHttpContentReader. Description's incoming uses come from Control, Discovery, DependencyInjection and test classes. The Upnp source files involved were never changed afterwards, and the later test change in 17c23aa7cd added no new use of Description or Http types.

## 16. Unstable Dependency in DesktopDlnaCast.Upnp.Soap (DesktopDlnaCast.Upnp)

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): DesktopDlnaCast.Upnp.Http

**Classes:** DesktopDlnaCast.Upnp.Soap.BoundedHttpContentReader

**Emerged in:** d825c6b1b8

**How:** The smell was already present in the initial import d825c6b1b8. There UpnpSoapClient (Soap) calls Http.BoundedHttpContentReader to read SOAP responses with a size limit. Http has few incoming uses and one outgoing dependency (Core's DesktopDlnaCastOptions), so it is less stable than Soap, which Capabilities, Control, Rendering, Transport, DI and many tests use.

**Timeline:**

- `d825c6b1b8`: Initial import added the Http namespace (BoundedHttpContentReader, UpnpHttpTransport) and the Soap namespace, where UpnpSoapClient uses BoundedHttpContentReader. Soap types are used by ConnectionManagerClient, DlnaRendererClient, RenderingControlClient, AvTransportClient, the DI extensions and the test classes. None of these Soap or Http files changed afterwards.

## 17. Feature Concentration in DesktopDlnaCast.Upnp.Tests.Discovery (DesktopDlnaCast.Upnp.Tests)

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [LanAddressPolicyTests]' [SsdpDiscoveryServiceTests' TestInterfaceProvider' TestSearchTransport' TestDescriptionClient]' [SsdpResponseParserTests]' [UdpSsdpSearchTransportTests]. LCC (Lack of Component Cohesion) = 0'57

**Classes:** DesktopDlnaCast.Upnp.Tests.Discovery.LanAddressPolicyTests; DesktopDlnaCast.Upnp.Tests.Discovery.SsdpDiscoveryServiceTests; DesktopDlnaCast.Upnp.Tests.Discovery.TestInterfaceProvider; DesktopDlnaCast.Upnp.Tests.Discovery.TestSearchTransport; DesktopDlnaCast.Upnp.Tests.Discovery.TestDescriptionClient; DesktopDlnaCast.Upnp.Tests.Discovery.SsdpResponseParserTests; DesktopDlnaCast.Upnp.Tests.Discovery.UdpSsdpSearchTransportTests

**Emerged in:** d825c6b1b8

**How:** The smell was already there in the initial import, "First commit". That commit added all four Discovery test files at once: LanAddressPolicyTests, SsdpDiscoveryServiceTests with its three test doubles (TestInterfaceProvider, TestSearchTransport, TestDescriptionClient), SsdpResponseParserTests and UdpSsdpSearchTransportTests. They make 7 types in 4 groups that don't reference each other, so LCC = 4/7 = 0.57, which is at least the 0.2 threshold.

**Timeline:**

- `d825c6b1b8`: Initial import added the namespace DesktopDlnaCast.Upnp.Tests.Discovery with four independent test classes. Three test doubles are used only by SsdpDiscoveryServiceTests, giving 7 types in 4 unconnected groups. No later commit changed these files (the only later commit under tests/DesktopDlnaCast.Upnp.Tests, 17c23aa7cd, changed only Metadata/DidlLiteWriterTests.cs).

## 18. Scattered Functionality in DesktopDlnaCast.Upnp.Tests.Rendering (DesktopDlnaCast.Upnp.Tests)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: DesktopDlnaCast.Upnp.Tests.Soap' DesktopDlnaCast.Upnp.Rendering

**Classes:** DesktopDlnaCast.Upnp.Tests.Soap.UpnpSoapClientTests; DesktopDlnaCast.Upnp.Rendering.RenderingControlClient

**Emerged in:** d825c6b1b8

**How:** The smell was already there in the initial import, "First commit". In that commit, several test methods of RenderingControlClientTests (namespace DesktopDlnaCast.Upnp.Tests.Rendering), such as GetVolumeReadsCurrentVolume, GetVolumeRejectsNonNumericCurrentVolume and SetVolumeSendsMasterChannelAndDesiredVolume, each call the helper methods UpnpSoapClientTests.CreateResponse/CreateActionResponse (DesktopDlnaCast.Upnp.Tests.Soap) and RenderingControlClient.GetVolumeAsync/SetVolumeAsync (DesktopDlnaCast.Upnp.Rendering). So at least two methods call exactly the same two components.

**Timeline:**

- `d825c6b1b8`: Initial import added RenderingControlClient, UpnpSoapClientTests with its internal static helpers CreateResponse/CreateActionResponse, and RenderingControlClientTests. The tests reuse those helpers together with RenderingControlClient's methods in several test methods. None of these three files changed after this commit.
