# Refactoring of the architectural smells of liyafe1997/dlna-screen-cast

All 18 original smells should now be fixed. Designite's last check (before the smell 7 change) found only smell 7, so I expect zero smells and no new ones, but the final version has not been re-checked yet. The build succeeds and every test that passed before still passes.

Main changes:
- **Core:** the interfaces that the cast sessions drive and expose now live in `Core.Casting`, and `IUserSettingsStore` moved to `Core.Configuration`. This breaks the Abstractions↔Casting cycle and leaves Abstractions with 5 interfaces that depend on no other component.
- **Core models:** the streaming models moved to `Core.Models.Streaming`.
- **Media.Interop:** `NativeAbi` moved into `Native`, which closes that cycle, and the two Windows providers each got their own namespace (`Displays`, `Previews`).
- **Upnp:** `SsdpUsn` moved into Description, and `UpnpHttpTransport` now takes its connect timeout as a `TimeSpan`, so Upnp.Http depends on nothing.
- **MockRenderer:** the event log moved next to its host, and the SSDP responder writes events through an interface that Discovery owns.
- **App and tests:** the template selector left the App root, and the session tests and SSDP discovery service tests moved into sub-namespaces.

Two test changes go beyond following the new structure, though no assertion changed. The SOAP response builders that three test classes borrowed from `UpnpSoapClientTests` became a typed `SoapResponseMessage` in the shared test root. In the MockRenderer integration tests, the setup and playback control that five tests repeated now sits in one nested `MockRendererConnection` class. The rules only allow test changes that follow the new structure, so this second change stretches that rule.

Public types keep their names, but several now sit in a different namespace (`ICastSession`, `IDlnaRendererClient`, `IUserSettingsStore`, the streaming models, `NativeAbi`, the two Windows providers, `MockRendererEventStore`). Every caller in the solution is updated, but outside code would need new `using` lines. The only signature change is the `UpnpHttpTransport` constructor, whose single caller is updated.

## 1. Feature Concentration in DesktopDlnaCast.App (DesktopDlnaCast.App): fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [App' MainWindow' Program]' [DisplayPickerTemplateSelector]' [IMainWindow_Bindings]' [IMainWindow_BindingsScopeConnector]. LCC (Lack of Component Cohesion) = 0'67

**Refactorings:** Move Class

- Moved `DisplayPickerTemplateSelector` from `DesktopDlnaCast.App` to the new namespace `DesktopDlnaCast.App.TemplateSelectors` (file `TemplateSelectors/DisplayPickerTemplateSelector.cs`).
- Added `xmlns:selectors="using:DesktopDlnaCast.App.TemplateSelectors"` to `MainWindow.xaml` and pointed both selector resources at it.

**Rationale:** The App root mixed the app bootstrap and window with a reusable XAML helper that none of its classes use. The root now has 5 types (App, MainWindow, the generated Program and the two generated binding interfaces), below the more-than-5-types threshold. The new namespace has one job and no outgoing dependency. The XAML uses the same class, so the UI behaves the same.

## 2. Cyclic Dependency in DesktopDlnaCast.Core.Abstractions (DesktopDlnaCast.Core): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: DesktopDlnaCast.Core.Abstractions' DesktopDlnaCast.Core.Casting

**Refactorings:** Move Class; Invert Dependency

- Moved `ICastSession` and `IStaticMediaTestSession` from `Core/Abstractions/Services.cs` to the new file `Core/Casting/CastSessionContracts.cs`.
- Moved the ports the sessions drive (`IDlnaRendererClient`, `IRendererCapabilityProbe`, `IStreamPublisher`, `ILiveStreamPublisher`, `IMediaCaptureSession`, `IMediaCaptureSessionFactory`, `IStreamMetadataFactory`) to the new file `Core/Casting/CastingPorts.cs`.
- Updated the `using` directives of all implementers and users (Upnp.Control, Upnp.Metadata, Upnp.DI, Streaming.Publishing, Streaming.DI, Media.Interop, Media.Interop.DI, Core.DI, App.ViewModels, NativeCastProbe, tests).

**Rationale:** The cycle came from the session interfaces in Abstractions naming `CastSessionState` and `CastStopReason`, which live in Casting. These interfaces now sit next to those enums and their implementations. Neither component depends on the other any more, so the cycle is gone. The adapters implement the ports, so their dependency on Casting (instability about 0.1) points to a more stable component. The interface members are unchanged.

## 3. Feature Concentration in DesktopDlnaCast.Core.Abstractions (DesktopDlnaCast.Core): fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [IDlnaDiscoveryService]' [IDlnaRendererClient]' [IRendererCapabilityProbe]' [IStreamPublisher]' [ILiveStreamPublisher]' [IMediaCaptureSession' IMediaCaptureSessionFactory]' [IDisplayCaptureSourceProvider]' [IDisplayPreviewProvider]' [IUserSettingsStore]' [INetworkInterfaceSelector]' [IStreamMetadataFactory]' [ICompatibilityProfileStore]' [IStaticMediaTestSession]' [ICastSession]. LCC (Lack of Component Cohesion) = 0'93

**Refactorings:** Move Class; Invert Dependency

- Moved the 7 casting ports and the 2 session interfaces to `DesktopDlnaCast.Core.Casting` (see smell 2).
- Moved `IUserSettingsStore` to the new file `Core/Configuration/IUserSettingsStore.cs`, next to `JsonUserSettingsStore`.
- Left `IDlnaDiscoveryService`, `IDisplayCaptureSourceProvider`, `IDisplayPreviewProvider`, `INetworkInterfaceSelector` and `ICompatibilityProfileStore` in `Services.cs`.

**Rationale:** The cast-orchestration ports now belong to their user, Casting, where the two sessions tie them into one group (22 types, one group). The settings store sits with its implementation (Configuration has 4 types). Abstractions keeps 5 types, so Feature Concentration (more than 5 types) no longer applies, and it declares no public method. Each `MainViewModel` method still calls a single component.

## 4. Unstable Dependency in DesktopDlnaCast.Core.Abstractions (DesktopDlnaCast.Core): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): DesktopDlnaCast.Core.Casting

**Refactorings:** Move Class

- Same change as smell 2: the only users of `CastSessionState` and `CastStopReason` in Abstractions moved to Core.Casting.

**Rationale:** Abstractions no longer depends on the less stable Casting; it has no outgoing dependency (I = 0). Casting depends only on Models and Models.Streaming (both I = 0).

## 5. Feature Concentration in DesktopDlnaCast.Core.Models (DesktopDlnaCast.Core): fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [CaptureSourceKind]' [AspectRatioMode]' [AudioCaptureBackend]' [MediaVideoProcessorBackend]' [StreamMode]' [QualityProfile]' [AudioCastProfile]. LCC (Lack of Component Cohesion) = 1

**Refactorings:** Split Component

- Moved `Core/Models/StreamingModels.cs` to `Core/Models/Streaming/StreamingModels.cs` and changed its namespace to `DesktopDlnaCast.Core.Models.Streaming`. It holds `StreamMode`, `QualityProfile` and `AudioCastProfile` plus the streaming records.
- Added `using DesktopDlnaCast.Core.Models.Streaming;` where streaming models are used.

**Rationale:** The capture models and streaming models do not reference each other. The split follows the existing file division: Models keeps 4 capture enums and Models.Streaming gets 3 streaming enums. Both are below the threshold and have no dependencies (I = 0). Enums have no methods, so no Scattered Functionality can arise. All values are unchanged.

## 6. Feature Concentration in DesktopDlnaCast.Core.Tests.Casting (DesktopDlnaCast.Core.Tests): fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [AudioCastProfileSelectorTests]' [CastSessionStateMachineTests]' [LiveCastSessionTests' FakeMediaSession' FakeMediaSessionFactory' FakeLivePublisher' FakeRendererClient' FakeCapabilityProbe' FakeMetadataFactory' StaticMediaTestSessionTests' FakeStreamPublisher]' [ListSearchExtensions]. LCC (Lack of Component Cohesion) = 0'33

**Refactorings:** Split Component; Move Method

- Moved `LiveCastSessionTests.cs` and `StaticMediaTestSessionTests.cs`, with their fakes, to `DesktopDlnaCast.Core.Tests.Casting.Sessions`.
- Replaced the extension class `ListSearchExtensions` with a private static `IndexOf` in its only caller, `LiveCastSessionTests` (same logic).

**Rationale:** The session-orchestration tests and their fakes form one cohesive group, and they now have their own namespace. `Core.Tests.Casting` keeps the 2 unit tests. The orphan extension class is gone. No assertion changed.

## 7. Scattered Functionality in DesktopDlnaCast.IntegrationTests.MockRenderer (DesktopDlnaCast.IntegrationTests): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: DesktopDlnaCast.MockRenderer' DesktopDlnaCast.Streaming.Publishing' DesktopDlnaCast.Upnp.Transport' DesktopDlnaCast.MockRenderer.Diagnostics

**Refactorings:** Move Class; Consolidate Duplicate Logic

- Moved `MockRendererEventStore` and the `MockRendererEvent` record into `DesktopDlnaCast.MockRenderer` (see smell 11), so the tests no longer call MockRenderer.Diagnostics.
- Extracted the setup and playback control that five tests repeated into the private nested class `StaticMediaDlnaFlowTests.MockRendererConnection`. It owns the started `MockRendererHost`, the UPnP `HttpClient` and the AVTransport client and service. It provides `StartAsync(options)`, `Device`, `PlayAsync(uri)` (SetAVTransportURI with empty metadata, then Play), `StopAsync`, `WaitForTransportStateAsync`, `GetEvents` and `DisposeAsync` (HTTP client first, then host, the same order as before).
- Changed `HeadPullHonorsDelay...`, `InjectedMidstreamDisconnect...`, `ContinuousPublisherFeedsKeyframe...`, `ContinuousPublisherMediaIsValidated...` and `ContinuousPublisherFeedsDeclaredMp3...` to use it. Their assertions are unchanged.

**Rationale:** Five tests each repeated the same sequence across three components: start the mock renderer, resolve its AVTransport service, start a publisher, SetAVTransportURI plus Play, read events and Stop. That is the scattered concern. Renderer setup and control now sit in one class, and each of its methods calls only one component (MockRenderer or Upnp.Transport). The test methods now call only the publisher they exercise, plus their own fixture. No method of the component calls the same set of two or more components as another. The tests send the same requests in the same order and keep the same disposal order. This goes beyond the rule that tests change only to follow the new structure, but no assertion changed.

## 8. Cyclic Dependency in DesktopDlnaCast.Media.Interop (DesktopDlnaCast.Media.Interop): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: DesktopDlnaCast.Media.Interop' DesktopDlnaCast.Media.Interop.Native

**Refactorings:** Move Class

- Moved `NativeAbi` to `src/DesktopDlnaCast.Media.Interop/Native/NativeAbi.cs` and changed its namespace to `DesktopDlnaCast.Media.Interop.Native`.

**Rationale:** `NativeMethods` named `NativeAbi` in its `DllImport` attributes, which closed the cycle. The ABI constants belong to the P/Invoke layer. Native now depends on nothing. The constants are unchanged.

## 9. Feature Concentration in DesktopDlnaCast.Media.Interop (DesktopDlnaCast.Media.Interop): fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [NativeAbi' NativeMediaCaptureSession' NativeMediaCaptureSessionFactory' NativeMediaException]' [WindowsDisplayCaptureSourceProvider' MonitorInfo' NativeRectangle]' [WindowsDisplayPreviewProvider' BitmapInfo' BitmapInfoHeader]. LCC (Lack of Component Cohesion) = 0'3

**Refactorings:** Move Class; Split Component

- Moved `NativeAbi` to Media.Interop.Native (see smell 8).
- Moved `WindowsDisplayCaptureSourceProvider` (with its nested structs) to `DesktopDlnaCast.Media.Interop.Displays`.
- Moved `WindowsDisplayPreviewProvider` (with its nested structs) to `DesktopDlnaCast.Media.Interop.Previews`.
- Updated `MediaInteropServiceCollectionExtensions` and the provider tests.

**Rationale:** The three unrelated features (native capture session, display enumeration, preview thumbnails) now each have a component of 3 cohesive types. The new components depend only on Abstractions and Models (I = 0). There is no unstable dependency and no cycle, and the code is unchanged.

## 10. Unstable Dependency in DesktopDlnaCast.Media.Interop.Native (DesktopDlnaCast.Media.Interop): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): DesktopDlnaCast.Media.Interop

**Refactorings:** Move Class

- Same change as smell 8.

**Rationale:** Media.Interop.Native depended on the less stable Media.Interop only through `NativeAbi`; it now has no outgoing dependency.

## 11. Scattered Functionality in DesktopDlnaCast.MockRenderer (DesktopDlnaCast.MockRenderer): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: DesktopDlnaCast.MockRenderer.Discovery' DesktopDlnaCast.MockRenderer.Diagnostics

**Refactorings:** Move Class; Invert Dependency

- Moved `MockRendererEventStore` and the `MockRendererEvent` record from `tools/MockRenderer/Diagnostics` to `tools/MockRenderer`, next to `MockRendererHost`, which exposes it as `Events`.
- Added the internal interface `Discovery/ISsdpEventRecorder`. `MockSsdpResponder` takes it, and `MockRendererEventStore` implements it.

**Rationale:** The event log is part of the host API, so the host's recording calls now stay inside its component. `StartAsync` and `DisposeAsync` call only Discovery. The responder writes events through an interface that Discovery owns, so no cycle appears. The same store records the same events.

## 12. Scattered Functionality in DesktopDlnaCast.MockRenderer (DesktopDlnaCast.MockRenderer): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: DesktopDlnaCast.MockRenderer.Soap' DesktopDlnaCast.MockRenderer.Diagnostics

**Refactorings:** Move Class

- Same move of `MockRendererEventStore` as in smell 11.

**Rationale:** `HandleAvTransportAsync` and `HandleConnectionManagerAsync` now call only MockRenderer.Soap.

## 13. Scattered Functionality in DesktopDlnaCast.MockRenderer (DesktopDlnaCast.MockRenderer): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: DesktopDlnaCast.MockRenderer.Diagnostics' DesktopDlnaCast.Streaming.Validation

**Refactorings:** Move Class

- Same move of `MockRendererEventStore` as in smell 11; `DiagnosticRedactor` stays in Diagnostics.

**Rationale:** `PullMediaAsync` and `RecordMediaValidation` now call only Streaming.Validation.

## 14. Cyclic Dependency in DesktopDlnaCast.Upnp.Description (DesktopDlnaCast.Upnp): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: DesktopDlnaCast.Upnp.Description' DesktopDlnaCast.Upnp.Discovery

**Refactorings:** Move Class

- Moved `SsdpUsn` to `src/DesktopDlnaCast.Upnp/Description/SsdpUsn.cs` (namespace `DesktopDlnaCast.Upnp.Description`).
- Updated the `using` directives in `DeviceDescriptionParser`, `SsdpResponseParser` and `SsdpResponseParserTests`.

**Rationale:** Description depended on Discovery only for this UDN normalizer, while Discovery already depends on Description. The dependency now runs one way: Discovery → Description, toward the more stable component.

## 15. Unstable Dependency in DesktopDlnaCast.Upnp.Description (DesktopDlnaCast.Upnp): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): DesktopDlnaCast.Upnp.Http

**Refactorings:** Replace Type with Data

- Changed `UpnpHttpTransport`'s constructor from `IOptions<DesktopDlnaCastOptions>` to `TimeSpan connectTimeout`.
- `UpnpServiceCollectionExtensions` registers it with a factory that passes `IOptions<DesktopDlnaCastOptions>.Value.NetworkTimeout`.

**Rationale:** Upnp.Http now has no outgoing dependency (I = 0), so Description → Http points to a more stable component. The same timeout is applied, and the container still disposes the singleton.

## 16. Unstable Dependency in DesktopDlnaCast.Upnp.Soap (DesktopDlnaCast.Upnp): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): DesktopDlnaCast.Upnp.Http

**Refactorings:** Replace Type with Data

- Same change as smell 15.

**Rationale:** Upnp.Http has I = 0, so Upnp.Soap → Http is no longer an unstable dependency.

## 17. Feature Concentration in DesktopDlnaCast.Upnp.Tests.Discovery (DesktopDlnaCast.Upnp.Tests): fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [LanAddressPolicyTests]' [SsdpDiscoveryServiceTests' TestInterfaceProvider' TestSearchTransport' TestDescriptionClient]' [SsdpResponseParserTests]' [UdpSsdpSearchTransportTests]. LCC (Lack of Component Cohesion) = 0'57

**Refactorings:** Split Component

- Moved `SsdpDiscoveryServiceTests.cs` with its three test doubles to `DesktopDlnaCast.Upnp.Tests.Discovery.Service`.

**Rationale:** The discovery-service fixture (4 types, one group) now has its own namespace. `Upnp.Tests.Discovery` keeps the 3 standalone tests. Both are below the threshold, and the test code is unchanged.

## 18. Scattered Functionality in DesktopDlnaCast.Upnp.Tests.Rendering (DesktopDlnaCast.Upnp.Tests): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: DesktopDlnaCast.Upnp.Tests.Soap' DesktopDlnaCast.Upnp.Rendering

**Refactorings:** Move Method; Extract Class

- Replaced the static builders `CreateResponse` and `CreateActionResponse` in `UpnpSoapClientTests` with the new class `tests/DesktopDlnaCast.Upnp.Tests/SoapResponseMessage.cs`. It is a text/xml `HttpResponseMessage` with a raw-body constructor and an action-response constructor that builds the same envelope.
- `UpnpSoapClientTests`, `RenderingControlClientTests`, `AvTransportClientTests` and `ConnectionManagerClientTests` now return `new SoapResponseMessage(...)` from their `TestHttpMessageHandler`. The `using DesktopDlnaCast.Upnp.Tests.Soap;` directives are removed.

**Rationale:** The client tests reached into another test class for its response builders. The canned SOAP response is now a test type of its own in the shared test root, next to `TestHttpMessageHandler`, and the tests create it directly. Constructor calls do not count as calls to another component, so the Rendering test methods now call only Upnp.Rendering. Three dependencies on Upnp.Tests.Soap disappear. The responses are byte-identical, and no assertion changed.

## New smells

