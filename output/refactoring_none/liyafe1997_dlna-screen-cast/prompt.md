<smells>
<smell id="1">
Smell: Feature Concentration
Project: DesktopDlnaCast.App
Component: DesktopDlnaCast.App
Designite's finding: The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [App' MainWindow' Program]' [DisplayPickerTemplateSelector]' [IMainWindow_Bindings]' [IMainWindow_BindingsScopeConnector]. LCC (Lack of Component Cohesion) = 0'67
Participating classes: DesktopDlnaCast.App.App; DesktopDlnaCast.App.DisplayPickerTemplateSelector; DesktopDlnaCast.App.MainWindow; DesktopDlnaCast.App.Program; DesktopDlnaCast.App.IMainWindow_Bindings; DesktopDlnaCast.App.IMainWindow_BindingsScopeConnector
Files: src/DesktopDlnaCast.App/App.xaml.cs, src/DesktopDlnaCast.App/DisplayPickerTemplateSelector.cs, src/DesktopDlnaCast.App/MainWindow.xaml.cs, tools/MockRenderer/Program.cs, tools/NativeCaptureProbe/Program.cs, tools/NativeCastProbe/Program.cs, tools/StreamProbe/Program.cs
</smell>
<smell id="2">
Smell: Cyclic Dependency
Project: DesktopDlnaCast.Core
Component: DesktopDlnaCast.Core.Abstractions
Designite's finding: The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: DesktopDlnaCast.Core.Abstractions' DesktopDlnaCast.Core.Casting
Participating classes: DesktopDlnaCast.Core.Abstractions.IStaticMediaTestSession; DesktopDlnaCast.Core.Casting.AudioCastProfileSelector; DesktopDlnaCast.Core.Casting.LiveCastSession
Files: src/DesktopDlnaCast.Core/Abstractions/Services.cs, src/DesktopDlnaCast.Core/Casting/AudioCastProfileSelector.cs, src/DesktopDlnaCast.Core/Casting/LiveCastSession.cs
</smell>
<smell id="3">
Smell: Feature Concentration
Project: DesktopDlnaCast.Core
Component: DesktopDlnaCast.Core.Abstractions
Designite's finding: The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [IDlnaDiscoveryService]' [IDlnaRendererClient]' [IRendererCapabilityProbe]' [IStreamPublisher]' [ILiveStreamPublisher]' [IMediaCaptureSession' IMediaCaptureSessionFactory]' [IDisplayCaptureSourceProvider]' [IDisplayPreviewProvider]' [IUserSettingsStore]' [INetworkInterfaceSelector]' [IStreamMetadataFactory]' [ICompatibilityProfileStore]' [IStaticMediaTestSession]' [ICastSession]. LCC (Lack of Component Cohesion) = 0'93
Participating classes: DesktopDlnaCast.Core.Abstractions.IDlnaDiscoveryService; DesktopDlnaCast.Core.Abstractions.IDlnaRendererClient; DesktopDlnaCast.Core.Abstractions.IRendererCapabilityProbe; DesktopDlnaCast.Core.Abstractions.IStreamPublisher; DesktopDlnaCast.Core.Abstractions.ILiveStreamPublisher; DesktopDlnaCast.Core.Abstractions.IMediaCaptureSession; DesktopDlnaCast.Core.Abstractions.IMediaCaptureSessionFactory; DesktopDlnaCast.Core.Abstractions.IDisplayCaptureSourceProvider; DesktopDlnaCast.Core.Abstractions.IDisplayPreviewProvider; DesktopDlnaCast.Core.Abstractions.IUserSettingsStore; DesktopDlnaCast.Core.Abstractions.INetworkInterfaceSelector; DesktopDlnaCast.Core.Abstractions.IStreamMetadataFactory; DesktopDlnaCast.Core.Abstractions.ICompatibilityProfileStore; DesktopDlnaCast.Core.Abstractions.IStaticMediaTestSession; DesktopDlnaCast.Core.Abstractions.ICastSession
Files: src/DesktopDlnaCast.Core/Abstractions/Services.cs
</smell>
<smell id="4">
Smell: Unstable Dependency
Project: DesktopDlnaCast.Core
Component: DesktopDlnaCast.Core.Abstractions
Designite's finding: The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): DesktopDlnaCast.Core.Casting
Participating classes: DesktopDlnaCast.Core.Abstractions.CastSessionState; DesktopDlnaCast.Core.Abstractions.CastStopReason
Files: src/DesktopDlnaCast.Core/Casting/CastSessionState.cs, src/DesktopDlnaCast.Core/Casting/CastStopReason.cs
</smell>
<smell id="5">
Smell: Feature Concentration
Project: DesktopDlnaCast.Core
Component: DesktopDlnaCast.Core.Models
Designite's finding: The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [CaptureSourceKind]' [AspectRatioMode]' [AudioCaptureBackend]' [MediaVideoProcessorBackend]' [StreamMode]' [QualityProfile]' [AudioCastProfile]. LCC (Lack of Component Cohesion) = 1
Participating classes: DesktopDlnaCast.Core.Models.CaptureSourceKind; DesktopDlnaCast.Core.Models.AspectRatioMode; DesktopDlnaCast.Core.Models.AudioCaptureBackend; DesktopDlnaCast.Core.Models.MediaVideoProcessorBackend; DesktopDlnaCast.Core.Models.StreamMode; DesktopDlnaCast.Core.Models.QualityProfile; DesktopDlnaCast.Core.Models.AudioCastProfile
Files: src/DesktopDlnaCast.Core/Models/MediaCaptureModels.cs, src/DesktopDlnaCast.Core/Models/StreamingModels.cs
</smell>
<smell id="6">
Smell: Feature Concentration
Project: DesktopDlnaCast.Core.Tests
Component: DesktopDlnaCast.Core.Tests.Casting
Designite's finding: The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [AudioCastProfileSelectorTests]' [CastSessionStateMachineTests]' [LiveCastSessionTests' FakeMediaSession' FakeMediaSessionFactory' FakeLivePublisher' FakeRendererClient' FakeCapabilityProbe' FakeMetadataFactory' StaticMediaTestSessionTests' FakeStreamPublisher]' [ListSearchExtensions]. LCC (Lack of Component Cohesion) = 0'33
Participating classes: DesktopDlnaCast.Core.Tests.Casting.AudioCastProfileSelectorTests; DesktopDlnaCast.Core.Tests.Casting.CastSessionStateMachineTests; DesktopDlnaCast.Core.Tests.Casting.LiveCastSessionTests; DesktopDlnaCast.Core.Tests.Casting.FakeMediaSession; DesktopDlnaCast.Core.Tests.Casting.FakeMediaSessionFactory; DesktopDlnaCast.Core.Tests.Casting.FakeLivePublisher; DesktopDlnaCast.Core.Tests.Casting.FakeRendererClient; DesktopDlnaCast.Core.Tests.Casting.FakeCapabilityProbe; DesktopDlnaCast.Core.Tests.Casting.FakeMetadataFactory; DesktopDlnaCast.Core.Tests.Casting.ListSearchExtensions; DesktopDlnaCast.Core.Tests.Casting.StaticMediaTestSessionTests; DesktopDlnaCast.Core.Tests.Casting.FakeStreamPublisher
Files: tests/DesktopDlnaCast.Core.Tests/Casting/AudioCastProfileSelectorTests.cs, tests/DesktopDlnaCast.Core.Tests/Casting/CastSessionStateMachineTests.cs, tests/DesktopDlnaCast.Core.Tests/Casting/LiveCastSessionTests.cs, tests/DesktopDlnaCast.Core.Tests/Casting/StaticMediaTestSessionTests.cs
</smell>
<smell id="7">
Smell: Scattered Functionality
Project: DesktopDlnaCast.IntegrationTests
Component: DesktopDlnaCast.IntegrationTests.MockRenderer
Designite's finding: The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: DesktopDlnaCast.MockRenderer' DesktopDlnaCast.Streaming.Publishing' DesktopDlnaCast.Upnp.Transport' DesktopDlnaCast.MockRenderer.Diagnostics
Participating classes: DesktopDlnaCast.MockRenderer.MockRendererHost; DesktopDlnaCast.Streaming.Publishing.StaticTestClipPublisher; DesktopDlnaCast.Upnp.Transport.AvTransportClient; DesktopDlnaCast.MockRenderer.Diagnostics.MockRendererEventStore; DesktopDlnaCast.Streaming.Publishing.ContinuousMpegTsPublisher
Files: src/DesktopDlnaCast.Streaming/Publishing/ContinuousMpegTsPublisher.cs, src/DesktopDlnaCast.Streaming/Publishing/StaticTestClipPublisher.cs, src/DesktopDlnaCast.Upnp/Transport/AvTransportClient.cs, tools/MockRenderer/Diagnostics/MockRendererEventStore.cs, tools/MockRenderer/MockRendererHost.cs
</smell>
<smell id="8">
Smell: Cyclic Dependency
Project: DesktopDlnaCast.Media.Interop
Component: DesktopDlnaCast.Media.Interop
Designite's finding: The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: DesktopDlnaCast.Media.Interop' DesktopDlnaCast.Media.Interop.Native
Participating classes: DesktopDlnaCast.Media.Interop.NativeMediaCaptureSession; DesktopDlnaCast.Media.Interop.Native.NativeMethods
Files: src/DesktopDlnaCast.Media.Interop/Native/NativeMethods.cs, src/DesktopDlnaCast.Media.Interop/NativeMediaCaptureSession.cs
</smell>
<smell id="9">
Smell: Feature Concentration
Project: DesktopDlnaCast.Media.Interop
Component: DesktopDlnaCast.Media.Interop
Designite's finding: The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [NativeAbi' NativeMediaCaptureSession' NativeMediaCaptureSessionFactory' NativeMediaException]' [WindowsDisplayCaptureSourceProvider' MonitorInfo' NativeRectangle]' [WindowsDisplayPreviewProvider' BitmapInfo' BitmapInfoHeader]. LCC (Lack of Component Cohesion) = 0'3
Participating classes: DesktopDlnaCast.Media.Interop.NativeAbi; DesktopDlnaCast.Media.Interop.NativeMediaCaptureSession; DesktopDlnaCast.Media.Interop.NativeMediaCaptureSessionFactory; DesktopDlnaCast.Media.Interop.NativeMediaException; DesktopDlnaCast.Media.Interop.WindowsDisplayCaptureSourceProvider; DesktopDlnaCast.Media.Interop.MonitorInfo; DesktopDlnaCast.Media.Interop.NativeRectangle; DesktopDlnaCast.Media.Interop.WindowsDisplayPreviewProvider; DesktopDlnaCast.Media.Interop.BitmapInfo; DesktopDlnaCast.Media.Interop.BitmapInfoHeader
Files: src/DesktopDlnaCast.Media.Interop/NativeAbi.cs, src/DesktopDlnaCast.Media.Interop/NativeMediaCaptureSession.cs, src/DesktopDlnaCast.Media.Interop/NativeMediaCaptureSessionFactory.cs, src/DesktopDlnaCast.Media.Interop/NativeMediaException.cs, src/DesktopDlnaCast.Media.Interop/WindowsDisplayCaptureSourceProvider.cs, src/DesktopDlnaCast.Media.Interop/WindowsDisplayPreviewProvider.cs
</smell>
<smell id="10">
Smell: Unstable Dependency
Project: DesktopDlnaCast.Media.Interop
Component: DesktopDlnaCast.Media.Interop.Native
Designite's finding: The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): DesktopDlnaCast.Media.Interop
Participating classes: DesktopDlnaCast.Media.Interop.Native.NativeAbi
Files: src/DesktopDlnaCast.Media.Interop/NativeAbi.cs
</smell>
<smell id="11">
Smell: Scattered Functionality
Project: DesktopDlnaCast.MockRenderer
Component: DesktopDlnaCast.MockRenderer
Designite's finding: The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: DesktopDlnaCast.MockRenderer.Discovery' DesktopDlnaCast.MockRenderer.Diagnostics
Participating classes: DesktopDlnaCast.MockRenderer.Discovery.MockSsdpResponder; DesktopDlnaCast.MockRenderer.Diagnostics.MockRendererEventStore
Files: tools/MockRenderer/Diagnostics/MockRendererEventStore.cs, tools/MockRenderer/Discovery/MockSsdpResponder.cs
</smell>
<smell id="12">
Smell: Scattered Functionality
Project: DesktopDlnaCast.MockRenderer
Component: DesktopDlnaCast.MockRenderer
Designite's finding: The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: DesktopDlnaCast.MockRenderer.Soap' DesktopDlnaCast.MockRenderer.Diagnostics
Participating classes: DesktopDlnaCast.MockRenderer.Soap.MockSoapCodec; DesktopDlnaCast.MockRenderer.Diagnostics.MockRendererEventStore
Files: tools/MockRenderer/Diagnostics/MockRendererEventStore.cs, tools/MockRenderer/Soap/MockSoapCodec.cs
</smell>
<smell id="13">
Smell: Scattered Functionality
Project: DesktopDlnaCast.MockRenderer
Component: DesktopDlnaCast.MockRenderer
Designite's finding: The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: DesktopDlnaCast.MockRenderer.Diagnostics' DesktopDlnaCast.Streaming.Validation
Participating classes: DesktopDlnaCast.MockRenderer.Diagnostics.MockRendererEventStore; DesktopDlnaCast.Streaming.Validation.MpegTsInspector
Files: src/DesktopDlnaCast.Streaming/Validation/MpegTsInspector.cs, tools/MockRenderer/Diagnostics/MockRendererEventStore.cs
</smell>
<smell id="14">
Smell: Cyclic Dependency
Project: DesktopDlnaCast.Upnp
Component: DesktopDlnaCast.Upnp.Description
Designite's finding: The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: DesktopDlnaCast.Upnp.Description' DesktopDlnaCast.Upnp.Discovery
Participating classes: DesktopDlnaCast.Upnp.Description.DeviceDescriptionClient; DesktopDlnaCast.Upnp.Description.DeviceDescriptionParser; DesktopDlnaCast.Upnp.Discovery.SsdpDiscoveryService
Files: src/DesktopDlnaCast.Upnp/Description/DeviceDescriptionClient.cs, src/DesktopDlnaCast.Upnp/Description/DeviceDescriptionParser.cs, src/DesktopDlnaCast.Upnp/Discovery/SsdpDiscoveryService.cs
</smell>
<smell id="15">
Smell: Unstable Dependency
Project: DesktopDlnaCast.Upnp
Component: DesktopDlnaCast.Upnp.Description
Designite's finding: The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): DesktopDlnaCast.Upnp.Http
Participating classes: DesktopDlnaCast.Upnp.Description.BoundedHttpContentReader
Files: src/DesktopDlnaCast.Upnp/Http/BoundedHttpContentReader.cs
</smell>
<smell id="16">
Smell: Unstable Dependency
Project: DesktopDlnaCast.Upnp
Component: DesktopDlnaCast.Upnp.Soap
Designite's finding: The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): DesktopDlnaCast.Upnp.Http
Participating classes: DesktopDlnaCast.Upnp.Soap.BoundedHttpContentReader
Files: src/DesktopDlnaCast.Upnp/Http/BoundedHttpContentReader.cs
</smell>
<smell id="17">
Smell: Feature Concentration
Project: DesktopDlnaCast.Upnp.Tests
Component: DesktopDlnaCast.Upnp.Tests.Discovery
Designite's finding: The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [LanAddressPolicyTests]' [SsdpDiscoveryServiceTests' TestInterfaceProvider' TestSearchTransport' TestDescriptionClient]' [SsdpResponseParserTests]' [UdpSsdpSearchTransportTests]. LCC (Lack of Component Cohesion) = 0'57
Participating classes: DesktopDlnaCast.Upnp.Tests.Discovery.LanAddressPolicyTests; DesktopDlnaCast.Upnp.Tests.Discovery.SsdpDiscoveryServiceTests; DesktopDlnaCast.Upnp.Tests.Discovery.TestInterfaceProvider; DesktopDlnaCast.Upnp.Tests.Discovery.TestSearchTransport; DesktopDlnaCast.Upnp.Tests.Discovery.TestDescriptionClient; DesktopDlnaCast.Upnp.Tests.Discovery.SsdpResponseParserTests; DesktopDlnaCast.Upnp.Tests.Discovery.UdpSsdpSearchTransportTests
Files: tests/DesktopDlnaCast.Upnp.Tests/Discovery/LanAddressPolicyTests.cs, tests/DesktopDlnaCast.Upnp.Tests/Discovery/SsdpDiscoveryServiceTests.cs, tests/DesktopDlnaCast.Upnp.Tests/Discovery/SsdpResponseParserTests.cs, tests/DesktopDlnaCast.Upnp.Tests/Discovery/UdpSsdpSearchTransportTests.cs
</smell>
<smell id="18">
Smell: Scattered Functionality
Project: DesktopDlnaCast.Upnp.Tests
Component: DesktopDlnaCast.Upnp.Tests.Rendering
Designite's finding: The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: DesktopDlnaCast.Upnp.Tests.Soap' DesktopDlnaCast.Upnp.Rendering
Participating classes: DesktopDlnaCast.Upnp.Tests.Soap.UpnpSoapClientTests; DesktopDlnaCast.Upnp.Rendering.RenderingControlClient
Files: src/DesktopDlnaCast.Upnp/Rendering/RenderingControlClient.cs, tests/DesktopDlnaCast.Upnp.Tests/Soap/UpnpSoapClientTests.cs
</smell>
</smells>
<dependency_graph>
DesktopDlnaCast.App (project DesktopDlnaCast.App): Ca 0, Ce 5, I 1.00
  -> DesktopDlnaCast.App.Diagnostics: App, MainWindow use AppLogStore, IAppLogStore
  -> DesktopDlnaCast.App.ViewModels: App, MainWindow use MainViewModel
  -> DesktopDlnaCast.Core.Abstractions: App use IUserSettingsStore
  -> DesktopDlnaCast.Core.Configuration: App use JsonUserSettingsStore
DesktopDlnaCast.App.Commands (project DesktopDlnaCast.App): Ca 1, Ce 0, I 0.00
DesktopDlnaCast.App.Diagnostics (project DesktopDlnaCast.App): Ca 2, Ce 0, I 0.00
DesktopDlnaCast.App.ViewModels (project DesktopDlnaCast.App): Ca 2, Ce 14, I 0.88
  -> DesktopDlnaCast.App.Commands: MainViewModel use AsyncCommand
  -> DesktopDlnaCast.Core.Abstractions: MainViewModel use ICastSession, IDisplayCaptureSourceProvider, IDisplayPreviewProvider, IDlnaDiscoveryService, IDlnaRendererClient, IStaticMediaTestSession, IUserSettingsStore
  -> DesktopDlnaCast.Core.Casting: MainViewModel use CastSessionState, CastSessionStateChangedEventArgs, CastSessionStateMachine, CastStopReason
  -> DesktopDlnaCast.Core.Models: MainViewModel use AspectRatioMode, CaptureSourceKind
Microsoft.Windows.Foundation.UndockedRegFreeWinRTCS (project DesktopDlnaCast.App): Ca 1, Ce 0, I 0.00
Microsoft.Windows.ApplicationModel.WindowsAppRuntime.Common (project DesktopDlnaCast.App): Ca 0, Ce 1, I 1.00
  -> Microsoft.Windows.Foundation.UndockedRegFreeWinRTCS: AutoInitialize use AutoInitialize
WinRT.DLNAScreenCastVtableClasses (project DesktopDlnaCast.App): Ca 0, Ce 0, I 0.00
DesktopDlnaCast.Core.Tests.Casting (project DesktopDlnaCast.Core.Tests): Ca 0, Ce 23, I 1.00
  -> DesktopDlnaCast.Core.Abstractions: LiveCastSessionTests, StaticMediaTestSessionTests use IDlnaRendererClient, ILiveStreamPublisher, IMediaCaptureSession, IMediaCaptureSessionFactory, IRendererCapabilityProbe, IStreamMetadataFactory, IStreamPublisher
  -> DesktopDlnaCast.Core.Casting: AudioCastProfileSelectorTests, CastSessionStateMachineTests, LiveCastSessionTests, StaticMediaTestSessionTests use AudioCastProfileSelector, CastFailureStage, CastSessionState, CastSessionStateChangedEventArgs, CastSessionStateMachine, CastStopReason, InvalidCastStateTransitionException, LiveCastOptions, LiveCastSession, RendererCommandException, StaticMediaTestOptions, StaticMediaTestSession
  -> DesktopDlnaCast.Core.Models: AudioCastProfileSelectorTests, LiveCastSessionTests, StaticMediaTestSessionTests use AudioCastProfile, CaptureSourceKind, MediaVideoProcessorBackend, StreamMode
DesktopDlnaCast.Core.Tests.Configuration (project DesktopDlnaCast.Core.Tests): Ca 0, Ce 2, I 1.00
  -> DesktopDlnaCast.Core.Configuration: JsonUserSettingsStoreTests use JsonUserSettingsStore
  -> DesktopDlnaCast.Core.Models: JsonUserSettingsStoreTests use AspectRatioMode
default (project DesktopDlnaCast.Core.Tests): Ca 0, Ce 0, I 0.00
DesktopDlnaCast.Core.Abstractions (project DesktopDlnaCast.Core): Ca 28, Ce 2, I 0.07
  -> DesktopDlnaCast.Core.Casting: ICastSession, IStaticMediaTestSession use CastSessionState, CastStopReason
DesktopDlnaCast.Core.Casting (project DesktopDlnaCast.Core): Ca 12, Ce 11, I 0.48
  -> DesktopDlnaCast.Core.Abstractions: LiveCastSession, StaticMediaTestSession, UnavailableMediaCaptureSessionFactory use ICastSession, IDlnaRendererClient, ILiveStreamPublisher, IMediaCaptureSession, IMediaCaptureSessionFactory, IRendererCapabilityProbe, IStaticMediaTestSession, IStreamMetadataFactory, IStreamPublisher
  -> DesktopDlnaCast.Core.Models: AudioCastProfileSelector, LiveCastSession use AudioCaptureBackend, AudioCastProfile
DesktopDlnaCast.Core.Configuration (project DesktopDlnaCast.Core): Ca 5, Ce 1, I 0.17
  -> DesktopDlnaCast.Core.Abstractions: JsonUserSettingsStore use IUserSettingsStore
DesktopDlnaCast.Core.DependencyInjection (project DesktopDlnaCast.Core): Ca 0, Ce 11, I 1.00
  -> DesktopDlnaCast.Core.Abstractions: CoreServiceCollectionExtensions use ICastSession, IMediaCaptureSessionFactory, IStaticMediaTestSession
  -> DesktopDlnaCast.Core.Casting: CoreServiceCollectionExtensions use CastSessionStateMachine, LiveCastOptions, LiveCastSession, StaticMediaTestOptions, StaticMediaTestSession, UnavailableMediaCaptureSessionFactory
  -> DesktopDlnaCast.Core.Configuration: CoreServiceCollectionExtensions use DesktopDlnaCastOptions, DesktopDlnaCastOptionsValidator
DesktopDlnaCast.Core.Models (project DesktopDlnaCast.Core): Ca 19, Ce 0, I 0.00
DesktopDlnaCast.IntegrationTests.DependencyInjection (project DesktopDlnaCast.IntegrationTests): Ca 0, Ce 2, I 1.00
  -> DesktopDlnaCast.Core.Casting: ServiceCompositionTests use CastSessionStateMachine
  -> DesktopDlnaCast.Core.Configuration: ServiceCompositionTests use DesktopDlnaCastOptions
DesktopDlnaCast.IntegrationTests.MockRenderer (project DesktopDlnaCast.IntegrationTests): Ca 0, Ce 21, I 1.00
  -> DesktopDlnaCast.Core.Abstractions: StaticMediaDlnaFlowTests use INetworkInterfaceSelector, IStaticMediaTestSession
  -> DesktopDlnaCast.Core.Casting: StaticMediaDlnaFlowTests use CastSessionState
  -> DesktopDlnaCast.Core.Models: StaticMediaDlnaFlowTests use AudioCastProfile
  -> DesktopDlnaCast.MockRenderer: StaticMediaDlnaFlowTests use MockRendererHost, MockRendererOptions, MockRendererRequestMethod
  -> DesktopDlnaCast.MockRenderer.Diagnostics: StaticMediaDlnaFlowTests use MockRendererEventStore
  -> DesktopDlnaCast.Streaming.Configuration: StaticMediaDlnaFlowTests use StreamingOptions
  -> DesktopDlnaCast.Streaming.Publishing: StaticMediaDlnaFlowTests use ContinuousMpegTsPublisher, StaticTestClipPublisher
  -> DesktopDlnaCast.Upnp.Capabilities: StaticMediaDlnaFlowTests use ConnectionManagerClient
  -> DesktopDlnaCast.Upnp.Description: StaticMediaDlnaFlowTests use DeviceDescriptionClient
  -> DesktopDlnaCast.Upnp.Discovery: StaticMediaDlnaFlowTests use ILanNetworkInterfaceProvider, SsdpDiscoveryOptions, SsdpDiscoveryService, UdpSsdpSearchTransport
  -> DesktopDlnaCast.Upnp.Metadata: StaticMediaDlnaFlowTests use DidlLiteWriter
  -> DesktopDlnaCast.Upnp.Soap: StaticMediaDlnaFlowTests use UpnpSoapClient, UpnpSoapException
  -> DesktopDlnaCast.Upnp.Transport: StaticMediaDlnaFlowTests use AvTransportClient
DesktopDlnaCast.IntegrationTests.StreamProbe (project DesktopDlnaCast.IntegrationTests): Ca 0, Ce 3, I 1.00
  -> DesktopDlnaCast.Core.Abstractions: StreamProbeCliTests use INetworkInterfaceSelector
  -> DesktopDlnaCast.Streaming.Configuration: StreamProbeCliTests use StreamingOptions
  -> DesktopDlnaCast.Streaming.Publishing: StreamProbeCliTests use StaticTestClipPublisher
default (project DesktopDlnaCast.IntegrationTests): Ca 0, Ce 0, I 0.00
DesktopDlnaCast.Media.Interop.Tests.NativeCaptureProbe (project DesktopDlnaCast.Media.Interop.Tests): Ca 0, Ce 0, I 0.00
DesktopDlnaCast.Media.Interop.Tests.NativeCastProbe (project DesktopDlnaCast.Media.Interop.Tests): Ca 0, Ce 0, I 0.00
DesktopDlnaCast.Media.Interop.Tests.Native (project DesktopDlnaCast.Media.Interop.Tests): Ca 0, Ce 5, I 1.00
  -> DesktopDlnaCast.Media.Interop: NativeAbiLayoutTests use NativeAbi
  -> DesktopDlnaCast.Media.Interop.Native: NativeAbiLayoutTests use NativeEncoderDiagnostics, NativeResult, NativeSessionStatistics, NativeStreamConfiguration
DesktopDlnaCast.Media.Interop.Tests (project DesktopDlnaCast.Media.Interop.Tests): Ca 0, Ce 3, I 1.00
  -> DesktopDlnaCast.Core.Models: WindowsDisplayCaptureSourceProviderTests use CaptureSourceKind
  -> DesktopDlnaCast.Media.Interop: WindowsDisplayCaptureSourceProviderTests, WindowsDisplayPreviewProviderTests use WindowsDisplayCaptureSourceProvider, WindowsDisplayPreviewProvider
default (project DesktopDlnaCast.Media.Interop.Tests): Ca 0, Ce 0, I 0.00
DesktopDlnaCast.Media.Interop.DependencyInjection (project DesktopDlnaCast.Media.Interop): Ca 0, Ce 6, I 1.00
  -> DesktopDlnaCast.Core.Abstractions: MediaInteropServiceCollectionExtensions use IDisplayCaptureSourceProvider, IDisplayPreviewProvider, IMediaCaptureSessionFactory
  -> DesktopDlnaCast.Media.Interop: MediaInteropServiceCollectionExtensions use NativeMediaCaptureSessionFactory, WindowsDisplayCaptureSourceProvider, WindowsDisplayPreviewProvider
DesktopDlnaCast.Media.Interop (project DesktopDlnaCast.Media.Interop): Ca 6, Ce 14, I 0.70
  -> DesktopDlnaCast.Core.Abstractions: NativeMediaCaptureSession, NativeMediaCaptureSessionFactory, WindowsDisplayCaptureSourceProvider, WindowsDisplayPreviewProvider use IDisplayCaptureSourceProvider, IDisplayPreviewProvider, IMediaCaptureSession, IMediaCaptureSessionFactory
  -> DesktopDlnaCast.Core.Models: NativeMediaCaptureSession, NativeMediaCaptureSessionFactory, WindowsDisplayCaptureSourceProvider, WindowsDisplayPreviewProvider use AudioCaptureBackend, CaptureSourceKind, MediaVideoProcessorBackend, StreamMode
  -> DesktopDlnaCast.Media.Interop.Native: NativeMediaCaptureSession, NativeMediaCaptureSessionFactory use NativeEncoderDiagnostics, NativeMediaSessionHandle, NativeMethods, NativeResult, NativeSessionStatistics, NativeStreamConfiguration
DesktopDlnaCast.Media.Interop.Native (project DesktopDlnaCast.Media.Interop): Ca 3, Ce 1, I 0.25
  -> DesktopDlnaCast.Media.Interop: NativeMethods use NativeAbi
DesktopDlnaCast.MockRenderer.Diagnostics (project DesktopDlnaCast.MockRenderer): Ca 3, Ce 0, I 0.00
DesktopDlnaCast.MockRenderer.Discovery (project DesktopDlnaCast.MockRenderer): Ca 1, Ce 1, I 0.50
  -> DesktopDlnaCast.MockRenderer.Diagnostics: MockSsdpResponder use MockRendererEventStore
DesktopDlnaCast.MockRenderer (project DesktopDlnaCast.MockRenderer): Ca 2, Ce 5, I 0.71
  -> DesktopDlnaCast.MockRenderer.Diagnostics: MockRendererHost use DiagnosticRedactor, MockRendererEventStore
  -> DesktopDlnaCast.MockRenderer.Discovery: MockRendererHost use MockSsdpResponder
  -> DesktopDlnaCast.MockRenderer.Soap: MockRendererHost use MockSoapCodec
  -> DesktopDlnaCast.Streaming.Validation: MockRendererHost use MpegTsInspector
DesktopDlnaCast.MockRenderer.Soap (project DesktopDlnaCast.MockRenderer): Ca 1, Ce 0, I 0.00
DesktopDlnaCast.NativeCaptureProbe (project DesktopDlnaCast.NativeCaptureProbe): Ca 0, Ce 3, I 1.00
  -> DesktopDlnaCast.Core.Models: Program use CaptureSourceKind
  -> DesktopDlnaCast.Media.Interop: Program use NativeMediaCaptureSessionFactory, NativeMediaException
DesktopDlnaCast.NativeCastProbe (project DesktopDlnaCast.NativeCastProbe): Ca 0, Ce 6, I 1.00
  -> DesktopDlnaCast.Core.Abstractions: Program use ICastSession
  -> DesktopDlnaCast.Core.Casting: Program use CastSessionState
  -> DesktopDlnaCast.Core.Models: Program use CaptureSourceKind
  -> DesktopDlnaCast.MockRenderer: Program use MockRendererHost, MockRendererOptions, MockRendererRequestMethod
System.Text.RegularExpressions.Generated (project DesktopDlnaCast.NativeCastProbe): Ca 0, Ce 0, I 0.00
DesktopDlnaCast.Streaming.Tests.Buffering (project DesktopDlnaCast.Streaming.Tests): Ca 0, Ce 2, I 1.00
  -> DesktopDlnaCast.Streaming.Buffering: LiveStreamBufferTests use LiveStreamBuffer, LiveStreamSubscription
DesktopDlnaCast.Streaming.Tests.Network (project DesktopDlnaCast.Streaming.Tests): Ca 0, Ce 2, I 1.00
  -> DesktopDlnaCast.Streaming.Configuration: RouteNetworkInterfaceSelectorTests use StreamingOptions
  -> DesktopDlnaCast.Streaming.Network: RouteNetworkInterfaceSelectorTests use RouteNetworkInterfaceSelector
DesktopDlnaCast.Streaming.Tests.Publishing (project DesktopDlnaCast.Streaming.Tests): Ca 0, Ce 7, I 1.00
  -> DesktopDlnaCast.Core.Abstractions: ContinuousMpegTsPublisherTests, StaticTestClipPublisherTests use INetworkInterfaceSelector
  -> DesktopDlnaCast.Core.Models: ContinuousMpegTsPublisherTests, StaticTestClipPublisherTests use AudioCastProfile, StreamMode
  -> DesktopDlnaCast.Streaming.Configuration: ContinuousMpegTsPublisherTests, StaticTestClipPublisherTests use StreamingOptions
  -> DesktopDlnaCast.Streaming.Publishing: ContinuousMpegTsPublisherTests, StaticTestClipPublisherTests use ContinuousMpegTsPublisher, StaticTestClipPublisher
  -> DesktopDlnaCast.Streaming.Validation: StaticTestClipPublisherTests use MpegTsInspector
DesktopDlnaCast.Streaming.Tests.Security (project DesktopDlnaCast.Streaming.Tests): Ca 0, Ce 0, I 0.00
DesktopDlnaCast.Streaming.Tests.Validation (project DesktopDlnaCast.Streaming.Tests): Ca 0, Ce 2, I 1.00
  -> DesktopDlnaCast.Streaming.Publishing: MpegTsInspectorTests use StaticTestClipPublisher
  -> DesktopDlnaCast.Streaming.Validation: MpegTsInspectorTests use MpegTsInspector
default (project DesktopDlnaCast.Streaming.Tests): Ca 0, Ce 0, I 0.00
DesktopDlnaCast.Streaming.Buffering (project DesktopDlnaCast.Streaming): Ca 2, Ce 0, I 0.00
DesktopDlnaCast.Streaming.Configuration (project DesktopDlnaCast.Streaming): Ca 9, Ce 0, I 0.00
DesktopDlnaCast.Streaming.DependencyInjection (project DesktopDlnaCast.Streaming): Ca 0, Ce 7, I 1.00
  -> DesktopDlnaCast.Core.Abstractions: StreamingServiceCollectionExtensions use ILiveStreamPublisher, INetworkInterfaceSelector, IStreamPublisher
  -> DesktopDlnaCast.Streaming.Configuration: StreamingServiceCollectionExtensions use StreamingOptions
  -> DesktopDlnaCast.Streaming.Network: StreamingServiceCollectionExtensions use RouteNetworkInterfaceSelector
  -> DesktopDlnaCast.Streaming.Publishing: StreamingServiceCollectionExtensions use ContinuousMpegTsPublisher, StaticTestClipPublisher
DesktopDlnaCast.Streaming.Diagnostics (project DesktopDlnaCast.Streaming): Ca 2, Ce 0, I 0.00
DesktopDlnaCast.Streaming.Network (project DesktopDlnaCast.Streaming): Ca 2, Ce 2, I 0.50
  -> DesktopDlnaCast.Core.Abstractions: RouteNetworkInterfaceSelector use INetworkInterfaceSelector
  -> DesktopDlnaCast.Streaming.Configuration: RouteNetworkInterfaceSelector use StreamingOptions
DesktopDlnaCast.Streaming.Publishing (project DesktopDlnaCast.Streaming): Ca 6, Ce 9, I 0.60
  -> DesktopDlnaCast.Core.Abstractions: ContinuousMpegTsPublisher, StaticTestClipPublisher use ILiveStreamPublisher, INetworkInterfaceSelector, IStreamPublisher
  -> DesktopDlnaCast.Core.Models: ContinuousMpegTsPublisher, StaticTestClipPublisher use AudioCastProfile, StreamMode
  -> DesktopDlnaCast.Streaming.Buffering: ContinuousMpegTsPublisher use LiveStreamBuffer, LiveStreamSubscription
  -> DesktopDlnaCast.Streaming.Configuration: ContinuousMpegTsPublisher, StaticTestClipPublisher use StreamingOptions
  -> DesktopDlnaCast.Streaming.Diagnostics: ContinuousMpegTsPublisher, StaticTestClipPublisher use HttpRequestHeaderSanitizer
DesktopDlnaCast.Streaming.Validation (project DesktopDlnaCast.Streaming): Ca 4, Ce 0, I 0.00
DesktopDlnaCast.StreamProbe (project DesktopDlnaCast.StreamProbe): Ca 0, Ce 1, I 1.00
  -> DesktopDlnaCast.Streaming.Validation: StreamProbeEngine use MpegTsInspector
DesktopDlnaCast.Upnp.Tests.Capabilities (project DesktopDlnaCast.Upnp.Tests): Ca 0, Ce 5, I 1.00
  -> DesktopDlnaCast.Upnp.Capabilities: ConnectionManagerClientTests, ProtocolInfoParserTests use ConnectionManagerClient, ProtocolInfoParser
  -> DesktopDlnaCast.Upnp.Soap: ConnectionManagerClientTests use UpnpSoapClient
  -> DesktopDlnaCast.Upnp.Tests: ConnectionManagerClientTests use TestHttpMessageHandler
  -> DesktopDlnaCast.Upnp.Tests.Soap: ConnectionManagerClientTests use UpnpSoapClientTests
DesktopDlnaCast.Upnp.Tests.Description (project DesktopDlnaCast.Upnp.Tests): Ca 0, Ce 4, I 1.00
  -> DesktopDlnaCast.Upnp.Description: DeviceDescriptionClientTests, DeviceDescriptionParserTests use DeviceDescriptionClient, DeviceDescriptionParser, UpnpDescriptionException
  -> DesktopDlnaCast.Upnp.Tests: DeviceDescriptionClientTests use TestHttpMessageHandler
DesktopDlnaCast.Upnp.Tests.Discovery (project DesktopDlnaCast.Upnp.Tests): Ca 0, Ce 10, I 1.00
  -> DesktopDlnaCast.Upnp.Description: SsdpDiscoveryServiceTests use IDeviceDescriptionClient
  -> DesktopDlnaCast.Upnp.Discovery: LanAddressPolicyTests, SsdpDiscoveryServiceTests, SsdpResponseParserTests, UdpSsdpSearchTransportTests use ILanNetworkInterfaceProvider, ISsdpSearchTransport, LanAddressPolicy, SsdpDiscoveryOptions, SsdpDiscoveryService, SsdpResponse, SsdpResponseParser, SsdpUsn, UdpSsdpSearchTransport
DesktopDlnaCast.Upnp.Tests.Metadata (project DesktopDlnaCast.Upnp.Tests): Ca 0, Ce 1, I 1.00
  -> DesktopDlnaCast.Upnp.Metadata: DidlLiteWriterTests use DidlLiteWriter
DesktopDlnaCast.Upnp.Tests.Rendering (project DesktopDlnaCast.Upnp.Tests): Ca 0, Ce 4, I 1.00
  -> DesktopDlnaCast.Upnp.Rendering: RenderingControlClientTests use RenderingControlClient
  -> DesktopDlnaCast.Upnp.Soap: RenderingControlClientTests use UpnpSoapClient
  -> DesktopDlnaCast.Upnp.Tests: RenderingControlClientTests use TestHttpMessageHandler
  -> DesktopDlnaCast.Upnp.Tests.Soap: RenderingControlClientTests use UpnpSoapClientTests
DesktopDlnaCast.Upnp.Tests.Services (project DesktopDlnaCast.Upnp.Tests): Ca 0, Ce 0, I 0.00
DesktopDlnaCast.Upnp.Tests.Soap (project DesktopDlnaCast.Upnp.Tests): Ca 3, Ce 5, I 0.62
  -> DesktopDlnaCast.Upnp.Soap: SoapEnvelopeWriterTests, SoapFaultParserTests, UpnpSoapClientTests use SoapEnvelopeWriter, SoapFaultParser, UpnpSoapClient, UpnpSoapException
  -> DesktopDlnaCast.Upnp.Tests: UpnpSoapClientTests use TestHttpMessageHandler
DesktopDlnaCast.Upnp.Tests (project DesktopDlnaCast.Upnp.Tests): Ca 5, Ce 0, I 0.00
DesktopDlnaCast.Upnp.Tests.Transport (project DesktopDlnaCast.Upnp.Tests): Ca 0, Ce 4, I 1.00
  -> DesktopDlnaCast.Upnp.Soap: AvTransportClientTests use UpnpSoapClient
  -> DesktopDlnaCast.Upnp.Tests: AvTransportClientTests use TestHttpMessageHandler
  -> DesktopDlnaCast.Upnp.Tests.Soap: AvTransportClientTests use UpnpSoapClientTests
  -> DesktopDlnaCast.Upnp.Transport: AvTransportClientTests use AvTransportClient
default (project DesktopDlnaCast.Upnp.Tests): Ca 0, Ce 0, I 0.00
DesktopDlnaCast.Upnp.Capabilities (project DesktopDlnaCast.Upnp): Ca 5, Ce 2, I 0.29
  -> DesktopDlnaCast.Upnp.Soap: ConnectionManagerClient use SoapActionResponseParser, UpnpSoapClient
DesktopDlnaCast.Upnp.Control (project DesktopDlnaCast.Upnp): Ca 1, Ce 8, I 0.89
  -> DesktopDlnaCast.Core.Abstractions: DlnaRendererClient, RendererCapabilityProbe use IDlnaRendererClient, IRendererCapabilityProbe
  -> DesktopDlnaCast.Core.Casting: DlnaRendererClient use RendererCommandException
  -> DesktopDlnaCast.Upnp.Capabilities: RendererCapabilityProbe use ConnectionManagerClient
  -> DesktopDlnaCast.Upnp.Description: RendererControlContextResolver use IDeviceDescriptionClient
  -> DesktopDlnaCast.Upnp.Rendering: DlnaRendererClient use RenderingControlClient
  -> DesktopDlnaCast.Upnp.Soap: DlnaRendererClient use UpnpSoapException
  -> DesktopDlnaCast.Upnp.Transport: DlnaRendererClient use AvTransportClient
DesktopDlnaCast.Upnp.DependencyInjection (project DesktopDlnaCast.Upnp): Ca 0, Ce 21, I 1.00
  -> DesktopDlnaCast.Core.Abstractions: UpnpServiceCollectionExtensions use IDlnaDiscoveryService, IDlnaRendererClient, IRendererCapabilityProbe, IStreamMetadataFactory
  -> DesktopDlnaCast.Upnp.Capabilities: UpnpServiceCollectionExtensions use ConnectionManagerClient
  -> DesktopDlnaCast.Upnp.Control: UpnpServiceCollectionExtensions use DlnaRendererClient, RendererCapabilityProbe, RendererControlContextResolver
  -> DesktopDlnaCast.Upnp.Description: UpnpServiceCollectionExtensions use DeviceDescriptionClient, IDeviceDescriptionClient
  -> DesktopDlnaCast.Upnp.Discovery: UpnpServiceCollectionExtensions use ILanNetworkInterfaceProvider, ISsdpSearchTransport, SsdpDiscoveryOptions, SsdpDiscoveryService, SystemLanNetworkInterfaceProvider, UdpSsdpSearchTransport
  -> DesktopDlnaCast.Upnp.Http: UpnpServiceCollectionExtensions use UpnpHttpTransport
  -> DesktopDlnaCast.Upnp.Metadata: UpnpServiceCollectionExtensions use DidlStreamMetadataFactory
  -> DesktopDlnaCast.Upnp.Rendering: UpnpServiceCollectionExtensions use RenderingControlClient
  -> DesktopDlnaCast.Upnp.Soap: UpnpServiceCollectionExtensions use UpnpSoapClient
  -> DesktopDlnaCast.Upnp.Transport: UpnpServiceCollectionExtensions use AvTransportClient
DesktopDlnaCast.Upnp.Description (project DesktopDlnaCast.Upnp): Ca 7, Ce 2, I 0.22
  -> DesktopDlnaCast.Upnp.Discovery: DeviceDescriptionParser use SsdpUsn
  -> DesktopDlnaCast.Upnp.Http: DeviceDescriptionClient use BoundedHttpContentReader
DesktopDlnaCast.Upnp.Discovery (project DesktopDlnaCast.Upnp): Ca 7, Ce 2, I 0.22
  -> DesktopDlnaCast.Core.Abstractions: SsdpDiscoveryService use IDlnaDiscoveryService
  -> DesktopDlnaCast.Upnp.Description: SsdpDiscoveryService use IDeviceDescriptionClient
DesktopDlnaCast.Upnp.Http (project DesktopDlnaCast.Upnp): Ca 3, Ce 1, I 0.25
  -> DesktopDlnaCast.Core.Configuration: UpnpHttpTransport use DesktopDlnaCastOptions
DesktopDlnaCast.Upnp.Metadata (project DesktopDlnaCast.Upnp): Ca 3, Ce 1, I 0.25
  -> DesktopDlnaCast.Core.Abstractions: DidlStreamMetadataFactory use IStreamMetadataFactory
DesktopDlnaCast.Upnp.Rendering (project DesktopDlnaCast.Upnp): Ca 3, Ce 2, I 0.40
  -> DesktopDlnaCast.Upnp.Soap: RenderingControlClient use SoapActionResponseParser, UpnpSoapClient
DesktopDlnaCast.Upnp.Soap (project DesktopDlnaCast.Upnp): Ca 12, Ce 1, I 0.08
  -> DesktopDlnaCast.Upnp.Http: UpnpSoapClient use BoundedHttpContentReader
DesktopDlnaCast.Upnp.Transport (project DesktopDlnaCast.Upnp): Ca 4, Ce 2, I 0.33
  -> DesktopDlnaCast.Upnp.Soap: AvTransportClient use SoapActionResponseParser, UpnpSoapClient
68 namespaces, 128 dependencies: average degree 3.76
</dependency_graph>
The solution is DesktopDlnaCast.sln. It has test projects, and all tests pass.
Refactor the code so that the smells above are removed.
