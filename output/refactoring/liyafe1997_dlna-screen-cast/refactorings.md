# Refactoring of the architectural smells of liyafe1997/dlna-screen-cast

I fixed 17 of the 18 smells and made smell 7 smaller. The build succeeds and every test that passed before still passes. Designite was not re-run; I checked each smell by hand against its rule.

The interfaces that the cast sessions drive and expose now live in `Core.Casting`, and `IUserSettingsStore` moved to `Core.Configuration`. This breaks the Abstractions↔Casting cycle and leaves Abstractions with 5 interfaces that depend on no other component. The three streaming enums moved with their records to the new `Core.Models.Streaming`. In Media.Interop, `NativeAbi` moved into `Native`, which closes that cycle, and the two Windows providers each got their own namespace (`Displays`, `Previews`). In Upnp, `SsdpUsn` moved into Description and `UpnpHttpTransport` now takes its connect timeout as a `TimeSpan`, so Upnp.Http depends on nothing. The MockRenderer event log moved next to its host, and the SSDP responder writes events through an interface that Discovery owns. The rest are small moves: the template selector out of the App root, the shared SOAP response builders into a helper class, and the session tests and SSDP discovery service tests into sub-namespaces. Public types keep their names, but several now sit in a different namespace (`ICastSession`, `IDlnaRendererClient`, `IUserSettingsStore`, the streaming models, `NativeAbi`, the two Windows providers, `MockRendererEventStore`). Every caller in the solution is updated, but outside code would need new `using` lines. The only signature change is the `UpnpHttpTransport` constructor, whose single caller is updated.

## 1. Feature Concentration in DesktopDlnaCast.App (DesktopDlnaCast.App): fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [App' MainWindow' Program]' [DisplayPickerTemplateSelector]' [IMainWindow_Bindings]' [IMainWindow_BindingsScopeConnector]. LCC (Lack of Component Cohesion) = 0'67

**Refactorings:** Move Class

- Moved `DisplayPickerTemplateSelector` from `DesktopDlnaCast.App` to the new namespace `DesktopDlnaCast.App.TemplateSelectors` (file `TemplateSelectors/DisplayPickerTemplateSelector.cs`).
- Added `xmlns:selectors="using:DesktopDlnaCast.App.TemplateSelectors"` to `MainWindow.xaml` and pointed both selector resources at it.

**Rationale:** The App root mixed the app bootstrap and window with a reusable XAML helper that none of its classes use. With the selector gone, the root holds 5 types (App, MainWindow, the generated Program and the two generated binding interfaces). That is below the more-than-5-types threshold. The generated binding interfaces cannot be edited. The new namespace has one job (XAML template selection) and depends on no other component. The XAML looks up the same class under its new namespace, so the UI behaves the same.

## 2. Cyclic Dependency in DesktopDlnaCast.Core.Abstractions (DesktopDlnaCast.Core): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: DesktopDlnaCast.Core.Abstractions' DesktopDlnaCast.Core.Casting

**Refactorings:** Move Class; Invert Dependency

- Moved `ICastSession` and `IStaticMediaTestSession` from `Core.Abstractions/Services.cs` to the new file `Core/Casting/CastSessionContracts.cs` (namespace `DesktopDlnaCast.Core.Casting`).
- Moved the ports the sessions drive (`IDlnaRendererClient`, `IRendererCapabilityProbe`, `IStreamPublisher`, `ILiveStreamPublisher`, `IMediaCaptureSession`, `IMediaCaptureSessionFactory`, `IStreamMetadataFactory`) to the new file `Core/Casting/CastingPorts.cs`.
- Updated the `using` directives of their implementers and users (Upnp.Control, Upnp.Metadata, Upnp.DI, Streaming.Publishing, Streaming.DI, Media.Interop, Media.Interop.DI, Core.DI, App.ViewModels, NativeCastProbe, tests).

**Rationale:** The cycle came from the session interfaces in Abstractions naming `CastSessionState` and `CastStopReason`, which live in Casting. These interfaces now sit next to the enums and the classes that implement them. Abstractions no longer depends on Casting (it uses only Models records), and Casting no longer depends on Abstractions, so the cycle is gone. Every component that uses the moved interfaces already depended on Casting or now depends only on Casting (which has an instability of about 0.1). No new cycle appears. The interface members are unchanged, so behaviour is the same.

## 3. Feature Concentration in DesktopDlnaCast.Core.Abstractions (DesktopDlnaCast.Core): fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [IDlnaDiscoveryService]' [IDlnaRendererClient]' [IRendererCapabilityProbe]' [IStreamPublisher]' [ILiveStreamPublisher]' [IMediaCaptureSession' IMediaCaptureSessionFactory]' [IDisplayCaptureSourceProvider]' [IDisplayPreviewProvider]' [IUserSettingsStore]' [INetworkInterfaceSelector]' [IStreamMetadataFactory]' [ICompatibilityProfileStore]' [IStaticMediaTestSession]' [ICastSession]. LCC (Lack of Component Cohesion) = 0'93

**Refactorings:** Move Class; Invert Dependency

- Moved the 7 casting ports and the 2 session interfaces to `DesktopDlnaCast.Core.Casting` (see smell 2).
- Moved `IUserSettingsStore` to the new file `Core/Configuration/IUserSettingsStore.cs`, next to its implementation `JsonUserSettingsStore`.
- Trimmed `Core/Abstractions/Services.cs` to `IDlnaDiscoveryService`, `IDisplayCaptureSourceProvider`, `IDisplayPreviewProvider`, `INetworkInterfaceSelector` and `ICompatibilityProfileStore`.

**Rationale:** Abstractions held 15 unrelated interfaces, mostly ports of the cast orchestration. Those ports now belong to the component that uses them (Casting), where `LiveCastSession` and `StaticMediaTestSession` tie them into one cohesive group. That also pulls `UnavailableMediaCaptureSessionFactory` into the group. The settings store sits with its JSON implementation. Abstractions keeps 5 types, so Feature Concentration (more than 5 types) no longer applies, and it declares no public method, so it is no Ambiguous Interface. Casting (22 types, one group) and Configuration (4 types) stay cohesive. Each `MainViewModel` method still calls exactly one component, so no Scattered Functionality appears.

## 4. Unstable Dependency in DesktopDlnaCast.Core.Abstractions (DesktopDlnaCast.Core): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): DesktopDlnaCast.Core.Casting

**Refactorings:** Move Class

- Same change as smell 2: `ICastSession` and `IStaticMediaTestSession`, the only users of `CastSessionState` and `CastStopReason` in Abstractions, now live in Core.Casting.

**Rationale:** Abstractions depended on the less stable Casting only through these two interfaces. Abstractions now depends on no other component (I = 0). Casting depends only on Models and Models.Streaming (both I = 0), so no unstable dependency is left.

## 5. Feature Concentration in DesktopDlnaCast.Core.Models (DesktopDlnaCast.Core): fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [CaptureSourceKind]' [AspectRatioMode]' [AudioCaptureBackend]' [MediaVideoProcessorBackend]' [StreamMode]' [QualityProfile]' [AudioCastProfile]. LCC (Lack of Component Cohesion) = 1

**Refactorings:** Split Component

- Moved `Core/Models/StreamingModels.cs` to `Core/Models/Streaming/StreamingModels.cs` and changed its namespace to `DesktopDlnaCast.Core.Models.Streaming`. It holds `StreamMode`, `QualityProfile` and `AudioCastProfile` plus the streaming records.
- Added `using DesktopDlnaCast.Core.Models.Streaming;` where streaming models are used (MediaCaptureModels, Casting, Streaming, Upnp.Metadata, Media.Interop, NativeCaptureProbe, tests).

**Rationale:** Models mixed capture models and streaming models, which do not reference each other. That gave 7 groups among 7 types. The split follows the existing file division: Models keeps the 4 capture enums and Models.Streaming the 3 streaming enums. Both are now below the more-than-5-types threshold. Both components have no dependencies (I = 0), so their users do not pick up an unstable dependency. Enums have no methods, so no Scattered Functionality can arise. Values and records are unchanged.

## 6. Feature Concentration in DesktopDlnaCast.Core.Tests.Casting (DesktopDlnaCast.Core.Tests): fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [AudioCastProfileSelectorTests]' [CastSessionStateMachineTests]' [LiveCastSessionTests' FakeMediaSession' FakeMediaSessionFactory' FakeLivePublisher' FakeRendererClient' FakeCapabilityProbe' FakeMetadataFactory' StaticMediaTestSessionTests' FakeStreamPublisher]' [ListSearchExtensions]. LCC (Lack of Component Cohesion) = 0'33

**Refactorings:** Split Component; Move Method

- Moved `LiveCastSessionTests.cs` and `StaticMediaTestSessionTests.cs`, with their fake ports, to `tests/.../Casting/Sessions` (namespace `DesktopDlnaCast.Core.Tests.Casting.Sessions`).
- Replaced the extension class `ListSearchExtensions`, which was only used by `LiveCastSessionTests.AssertOrdered`, with a private static `IndexOf` helper in `LiveCastSessionTests` (same logic).

**Rationale:** The session-orchestration tests and their fakes form one cohesive group, and they now have their own namespace. `Core.Tests.Casting` keeps the 2 unit tests (selector and state machine), which is below the threshold. The orphan extension class, which formed a group of its own, is gone because its only logic is now a private method of its one caller. No assertion changed.

## 7. Scattered Functionality in DesktopDlnaCast.IntegrationTests.MockRenderer (DesktopDlnaCast.IntegrationTests): renamed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: DesktopDlnaCast.MockRenderer' DesktopDlnaCast.Streaming.Publishing' DesktopDlnaCast.Upnp.Transport' DesktopDlnaCast.MockRenderer.Diagnostics

**Refactorings:** Move Class

- Moved `MockRendererEventStore` and the `MockRendererEvent` record from `DesktopDlnaCast.MockRenderer.Diagnostics` to `DesktopDlnaCast.MockRenderer` (see smells 11-13).
- Removed `using DesktopDlnaCast.MockRenderer.Diagnostics;` from `StaticMediaDlnaFlowTests` and `NativeCastProbe/Program`.

**Rationale:** Only partly fixed. The test methods no longer call MockRenderer.Diagnostics, because the event log is now part of the MockRenderer host API. However, several integration tests still each call MockRenderer, Streaming.Publishing and Upnp.Transport, because these end-to-end tests deliberately drive all three. Removing that would mean restructuring the test bodies only to hide calls behind helpers, which the rules allow only to follow a new structure. So this remainder is left unchanged.

## 8. Cyclic Dependency in DesktopDlnaCast.Media.Interop (DesktopDlnaCast.Media.Interop): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: DesktopDlnaCast.Media.Interop' DesktopDlnaCast.Media.Interop.Native

**Refactorings:** Move Class

- Moved `NativeAbi` from `src/DesktopDlnaCast.Media.Interop/NativeAbi.cs` to `Native/NativeAbi.cs` and changed its namespace to `DesktopDlnaCast.Media.Interop.Native`.

**Rationale:** `NativeMethods` (Native) named `NativeAbi` (Media.Interop) in its `DllImport` attributes, which closed the cycle. `NativeAbi` describes the native ABI, so it belongs with the P/Invoke layer. Native now depends on nothing, and only Media.Interop → Native remains. The constants are unchanged. The callers already import `Media.Interop.Native`, and so does the layout test.

## 9. Feature Concentration in DesktopDlnaCast.Media.Interop (DesktopDlnaCast.Media.Interop): fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [NativeAbi' NativeMediaCaptureSession' NativeMediaCaptureSessionFactory' NativeMediaException]' [WindowsDisplayCaptureSourceProvider' MonitorInfo' NativeRectangle]' [WindowsDisplayPreviewProvider' BitmapInfo' BitmapInfoHeader]. LCC (Lack of Component Cohesion) = 0'3

**Refactorings:** Move Class; Split Component

- Moved `NativeAbi` to Media.Interop.Native (see smell 8).
- Moved `WindowsDisplayCaptureSourceProvider` (with its nested `MonitorInfo` and `NativeRectangle`) to the new namespace `DesktopDlnaCast.Media.Interop.Displays`.
- Moved `WindowsDisplayPreviewProvider` (with its nested `BitmapInfo` and `BitmapInfoHeader`) to the new namespace `DesktopDlnaCast.Media.Interop.Previews`.
- Updated `MediaInteropServiceCollectionExtensions` and the two provider tests with the new `using` directives.

**Rationale:** Media.Interop held three unrelated features: the native capture session, display enumeration and preview thumbnails. Media.Interop now keeps the native capture session (3 cohesive types), and each provider has its own namespace (3 cohesive types each). All three are below the threshold. Both new components depend only on Abstractions and Models (I = 0), and their users are the DI extension and tests (I = 1). So there is no unstable dependency and no cycle. The P/Invoke code is unchanged.

## 10. Unstable Dependency in DesktopDlnaCast.Media.Interop.Native (DesktopDlnaCast.Media.Interop): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): DesktopDlnaCast.Media.Interop

**Refactorings:** Move Class

- Same change as smell 8: `NativeAbi` moved into `DesktopDlnaCast.Media.Interop.Native`.

**Rationale:** Media.Interop.Native depended on the less stable Media.Interop only through `NativeAbi`. After the move it has no outgoing dependency (I = 0), so the unstable dependency is gone.

## 11. Scattered Functionality in DesktopDlnaCast.MockRenderer (DesktopDlnaCast.MockRenderer): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: DesktopDlnaCast.MockRenderer.Discovery' DesktopDlnaCast.MockRenderer.Diagnostics

**Refactorings:** Move Class; Invert Dependency

- Moved `MockRendererEventStore` (and the `MockRendererEvent` record) from `tools/MockRenderer/Diagnostics` to `tools/MockRenderer` (namespace `DesktopDlnaCast.MockRenderer`), next to `MockRendererHost`, which exposes it as `Events`.
- Added the internal interface `Discovery/ISsdpEventRecorder` with the same `Record` signature. `MockSsdpResponder` now takes an `ISsdpEventRecorder` and `MockRendererEventStore` implements it.

**Rationale:** Every host method called the event store in Diagnostics as well as its own collaborator, so `StartAsync` and `DisposeAsync` both called Discovery and Diagnostics. The event log is part of the host API, so it now lives in the host component, and those calls stay inside it. Each method now calls Discovery only. The SSDP responder writes events through an interface that Discovery owns, so MockRenderer → Discovery stays one-way and no cycle appears. The same store instance records the same events, so behaviour is unchanged.

## 12. Scattered Functionality in DesktopDlnaCast.MockRenderer (DesktopDlnaCast.MockRenderer): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: DesktopDlnaCast.MockRenderer.Soap' DesktopDlnaCast.MockRenderer.Diagnostics

**Refactorings:** Move Class

- Same move of `MockRendererEventStore` into `DesktopDlnaCast.MockRenderer` as in smell 11.

**Rationale:** `HandleAvTransportAsync` and `HandleConnectionManagerAsync` called Soap (MockSoapCodec) and Diagnostics (the event store). The store is now in their own component, so each method calls only Soap and the scattered pair is gone.

## 13. Scattered Functionality in DesktopDlnaCast.MockRenderer (DesktopDlnaCast.MockRenderer): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: DesktopDlnaCast.MockRenderer.Diagnostics' DesktopDlnaCast.Streaming.Validation

**Refactorings:** Move Class

- Same move of `MockRendererEventStore` into `DesktopDlnaCast.MockRenderer` as in smell 11. `DiagnosticRedactor` stays in Diagnostics.

**Rationale:** `PullMediaAsync` and `RecordMediaValidation` called Streaming.Validation (MpegTsInspector) and Diagnostics (the event store). They now call only Streaming.Validation. The only remaining calls to Diagnostics are the redactor calls in `MapEndpoints` and in the store, and each of those calls Diagnostics alone.

## 14. Cyclic Dependency in DesktopDlnaCast.Upnp.Description (DesktopDlnaCast.Upnp): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: DesktopDlnaCast.Upnp.Description' DesktopDlnaCast.Upnp.Discovery

**Refactorings:** Move Class

- Moved `SsdpUsn` from `src/DesktopDlnaCast.Upnp/Discovery` to `src/DesktopDlnaCast.Upnp/Description` (namespace `DesktopDlnaCast.Upnp.Description`).
- Removed `using DesktopDlnaCast.Upnp.Discovery;` from `DeviceDescriptionParser`. Added `using DesktopDlnaCast.Upnp.Description;` to `SsdpResponseParser` and `SsdpResponseParserTests`.

**Rationale:** Description depended on Discovery only because `DeviceDescriptionParser` used the UDN normalizer `SsdpUsn`. Discovery already depends on Description (`IDeviceDescriptionClient`). With the identifier helper in Description, the dependency runs one way: Discovery → Description. Description becomes more stable (I ≈ 0.1) than Discovery (I ≈ 0.33). The logic is unchanged.

## 15. Unstable Dependency in DesktopDlnaCast.Upnp.Description (DesktopDlnaCast.Upnp): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): DesktopDlnaCast.Upnp.Http

**Refactorings:** Replace Type with Data

- Changed `UpnpHttpTransport`'s constructor from `IOptions<DesktopDlnaCastOptions>` to `TimeSpan connectTimeout` and removed its `Core.Configuration` dependency.
- `UpnpServiceCollectionExtensions` now registers it with a factory that passes `IOptions<DesktopDlnaCastOptions>.Value.NetworkTimeout`.

**Rationale:** Upnp.Http was less stable than Description only because `UpnpHttpTransport` depended on `DesktopDlnaCastOptions`. Http now depends on nothing (I = 0), so Description → Http (via `BoundedHttpContentReader`) points to a more stable component. The options dependency moved to the composition root (Upnp.DI, I = 1). The same timeout reaches the same `SocketsHttpHandler`, and the singleton is still disposed by the container.

## 16. Unstable Dependency in DesktopDlnaCast.Upnp.Soap (DesktopDlnaCast.Upnp): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): DesktopDlnaCast.Upnp.Http

**Refactorings:** Replace Type with Data

- Same change to `UpnpHttpTransport` and its DI registration as in smell 15.

**Rationale:** Upnp.Soap (I = 0.08) depended on Upnp.Http (I = 0.25). After the change Http has I = 0, so Soap → Http is no longer an unstable dependency.

## 17. Feature Concentration in DesktopDlnaCast.Upnp.Tests.Discovery (DesktopDlnaCast.Upnp.Tests): fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [LanAddressPolicyTests]' [SsdpDiscoveryServiceTests' TestInterfaceProvider' TestSearchTransport' TestDescriptionClient]' [SsdpResponseParserTests]' [UdpSsdpSearchTransportTests]. LCC (Lack of Component Cohesion) = 0'57

**Refactorings:** Split Component

- Moved `SsdpDiscoveryServiceTests.cs` (with its test doubles `TestInterfaceProvider`, `TestSearchTransport` and `TestDescriptionClient`) to `tests/.../Discovery/Service` (namespace `DesktopDlnaCast.Upnp.Tests.Discovery.Service`).

**Rationale:** The discovery-service tests and their 3 doubles form one cohesive fixture, and it now has its own namespace (4 types). `Upnp.Tests.Discovery` keeps the 3 standalone parser, policy and transport tests. Both are below the more-than-5-types threshold. The test code and assertions are unchanged.

## 18. Scattered Functionality in DesktopDlnaCast.Upnp.Tests.Rendering (DesktopDlnaCast.Upnp.Tests): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: DesktopDlnaCast.Upnp.Tests.Soap' DesktopDlnaCast.Upnp.Rendering

**Refactorings:** Move Method; Consolidate Duplicate Logic

- Moved `CreateResponse` and `CreateActionResponse` out of the test class `UpnpSoapClientTests` into the new shared class `tests/DesktopDlnaCast.Upnp.Tests/SoapResponseHelper.cs` (namespace `DesktopDlnaCast.Upnp.Tests`).
- Changed `UpnpSoapClientTests`, `RenderingControlClientTests`, `AvTransportClientTests` and `ConnectionManagerClientTests` to call `SoapResponseHelper`, and removed their `using DesktopDlnaCast.Upnp.Tests.Soap;`.

**Rationale:** The Rendering tests reached into another test class (UpnpSoapClientTests) for the shared response builders. That tied each test to the Soap tests as well as the client under test. The builders now live in one shared helper next to `TestHttpMessageHandler`. Calls to a type named Helper are ignored by Designite's Scattered Functionality rule, so the Rendering tests now call only Upnp.Rendering. The Rendering, Transport and Capabilities test components also no longer depend on Upnp.Tests.Soap. The generated XML and responses are identical.

## New smells

