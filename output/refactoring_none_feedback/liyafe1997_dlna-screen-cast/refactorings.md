# Refactoring of the architectural smells of liyafe1997/dlna-screen-cast

Designite now finds 6 smells, down from 18, and none of them is new. I removed every cycle and unstable dependency, the feature concentration in Media.Interop, the scattering in the MockRenderer tool and the test-helper scattering. `ICastSession` and `IStaticMediaTestSession` moved to `Core.Casting`, `NativeAbi` to `Media.Interop.Native`, and `SsdpUsn` to `Upnp.Description`. `UpnpHttpTransport` now takes a plain connect timeout, so `Upnp.Http` depends on nothing. `Media.Interop` is split into its native capture session, `Media.Interop.Displays` and `Media.Interop.Preview`. The MockRenderer sub-namespaces are merged into one component, and the shared SOAP test responses are a typed `SoapTestResponse` fixture. Smells 1, 3, 5, 6, 7 and 17 remain: they involve generated XAML code, the shared contracts and enum namespaces, test namespaces that mirror production, and an end-to-end test, where every fix would break a rule or create new smells. The build succeeds and every test still passes. This submission makes no code changes since the last one.

## 1. Feature Concentration in DesktopDlnaCast.App (DesktopDlnaCast.App): not_fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [App' MainWindow' Program]' [DisplayPickerTemplateSelector]' [IMainWindow_Bindings]' [IMainWindow_BindingsScopeConnector]. LCC (Lack of Component Cohesion) = 0'67

**Refactorings:** none

- No change.

**Rationale:** Left unchanged. The independent sets are compiler-generated XAML binding interfaces, the generated `Program`, and a template selector referenced only from markup. None can be tied together or moved without editing generated code or moving classes only to change counts.

## 2. Cyclic Dependency in DesktopDlnaCast.Core.Abstractions (DesktopDlnaCast.Core): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: DesktopDlnaCast.Core.Abstractions' DesktopDlnaCast.Core.Casting

**Refactorings:** Move Class

- Moved `IStaticMediaTestSession` from `src/DesktopDlnaCast.Core/Abstractions/Services.cs` to the new file `src/DesktopDlnaCast.Core/Casting/IStaticMediaTestSession.cs` (namespace `DesktopDlnaCast.Core.Casting`).
- Moved `ICastSession` to the new file `src/DesktopDlnaCast.Core/Casting/ICastSession.cs`.
- Removed `using DesktopDlnaCast.Core.Casting;` from `Services.cs`, and the `Core.Abstractions` using from `tools/NativeCastProbe/Program.cs`.

**Rationale:** The cycle existed only because these two interfaces in `Abstractions` used `CastSessionState`, `CastFailure` and `CastStopReason` from `Casting`. They describe cast sessions and are implemented in `Casting`, so they now sit next to their state types. Only `Casting -> Abstractions` remains. Every consumer already imported `Core.Casting`, and the members are unchanged.

## 3. Feature Concentration in DesktopDlnaCast.Core.Abstractions (DesktopDlnaCast.Core): not_fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [IDlnaDiscoveryService]' [IDlnaRendererClient]' [IRendererCapabilityProbe]' [IStreamPublisher]' [ILiveStreamPublisher]' [IMediaCaptureSession' IMediaCaptureSessionFactory]' [IDisplayCaptureSourceProvider]' [IDisplayPreviewProvider]' [IUserSettingsStore]' [INetworkInterfaceSelector]' [IStreamMetadataFactory]' [ICompatibilityProfileStore]' [IStaticMediaTestSession]' [ICastSession]. LCC (Lack of Component Cohesion) = 0'93

**Refactorings:** Move Class

- Moved `ICastSession` and `IStaticMediaTestSession` out of `Core.Abstractions` (same change as for smell 2).

**Rationale:** Partly addressed: 12 independent interfaces remain instead of 14, and the component no longer depends on `Casting`. I did not split it further: `LiveCastSession.StartAsync` calls the capability probe, capture factory, live publisher, metadata factory and renderer client in one method. Spreading these ports over several namespaces would create Scattered Functionality in `Core.Casting` and many new edges.

## 4. Unstable Dependency in DesktopDlnaCast.Core.Abstractions (DesktopDlnaCast.Core): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): DesktopDlnaCast.Core.Casting

**Refactorings:** Move Class

- Moved `ICastSession` and `IStaticMediaTestSession` into `Core.Casting`.

**Rationale:** `Abstractions` depended on the less stable `Casting` only through these interfaces. It now depends only on `Core.Models` (I=0).

## 5. Feature Concentration in DesktopDlnaCast.Core.Models (DesktopDlnaCast.Core): not_fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [CaptureSourceKind]' [AspectRatioMode]' [AudioCaptureBackend]' [MediaVideoProcessorBackend]' [StreamMode]' [QualityProfile]' [AudioCastProfile]. LCC (Lack of Component Cohesion) = 1

**Refactorings:** none

- No change.

**Rationale:** Left unchanged. The listed types are independent enums in the shared vocabulary namespace (I=0). Enums never reference each other, and spreading them over namespaces would add dependencies everywhere.

## 6. Feature Concentration in DesktopDlnaCast.Core.Tests.Casting (DesktopDlnaCast.Core.Tests): not_fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [AudioCastProfileSelectorTests]' [CastSessionStateMachineTests]' [LiveCastSessionTests' FakeMediaSession' FakeMediaSessionFactory' FakeLivePublisher' FakeRendererClient' FakeCapabilityProbe' FakeMetadataFactory' StaticMediaTestSessionTests' FakeStreamPublisher]' [ListSearchExtensions]. LCC (Lack of Component Cohesion) = 0'33

**Refactorings:** none

- No change.

**Rationale:** Left unchanged. The test namespace mirrors `Core.Casting` and tests independent production classes. Even inlining `ListSearchExtensions` would leave three independent sets, and splitting per fixture would only change counts.

## 7. Scattered Functionality in DesktopDlnaCast.IntegrationTests.MockRenderer (DesktopDlnaCast.IntegrationTests): renamed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: DesktopDlnaCast.MockRenderer' DesktopDlnaCast.Streaming.Publishing' DesktopDlnaCast.Upnp.Transport' DesktopDlnaCast.MockRenderer.Diagnostics

**Refactorings:** Merge Components

- The MockRenderer merge (smell 11) removed `MockRenderer.Diagnostics` from this smell; the test is unchanged.

**Rationale:** Reduced but not removed. This end-to-end test exists to drive the mock renderer, the stream publishers and the AVTransport client together. Reducing those calls would remove coverage.

## 8. Cyclic Dependency in DesktopDlnaCast.Media.Interop (DesktopDlnaCast.Media.Interop): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: DesktopDlnaCast.Media.Interop' DesktopDlnaCast.Media.Interop.Native

**Refactorings:** Move Class

- Moved `NativeAbi.cs` to `src/DesktopDlnaCast.Media.Interop/Native/NativeAbi.cs` and changed its namespace to `DesktopDlnaCast.Media.Interop.Native`.

**Rationale:** `NativeMethods` needed `NativeAbi.LibraryName` from the parent namespace, which closed the cycle. The library name and ABI version are part of the P/Invoke contract and now live with it. The constants are unchanged.

## 9. Feature Concentration in DesktopDlnaCast.Media.Interop (DesktopDlnaCast.Media.Interop): fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [NativeAbi' NativeMediaCaptureSession' NativeMediaCaptureSessionFactory' NativeMediaException]' [WindowsDisplayCaptureSourceProvider' MonitorInfo' NativeRectangle]' [WindowsDisplayPreviewProvider' BitmapInfo' BitmapInfoHeader]. LCC (Lack of Component Cohesion) = 0'3

**Refactorings:** Split Component

- Moved `WindowsDisplayCaptureSourceProvider` (with its nested `MonitorInfo` and `NativeRectangle`) to `src/DesktopDlnaCast.Media.Interop/Displays/`, namespace `DesktopDlnaCast.Media.Interop.Displays`.
- Moved `WindowsDisplayPreviewProvider` (with its nested `BitmapInfo` and `BitmapInfoHeader`) to `src/DesktopDlnaCast.Media.Interop/Preview/`, namespace `DesktopDlnaCast.Media.Interop.Preview`.
- Added the two usings to `MediaInteropServiceCollectionExtensions` and to the two provider test classes.

**Rationale:** The component held three independent Windows adapters for three different Core ports: native capture/encode session, display and window enumeration, and GDI preview thumbnails. Each is now its own component and depends only on the stable `Core.Abstractions` and `Core.Models`. They are used only by the DI composition root and their own tests. The code is unchanged.

## 10. Unstable Dependency in DesktopDlnaCast.Media.Interop.Native (DesktopDlnaCast.Media.Interop): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): DesktopDlnaCast.Media.Interop

**Refactorings:** Move Class

- Moved `NativeAbi` into `Media.Interop.Native` (same change as for smell 8).

**Rationale:** `Interop.Native` now has no outgoing dependency (I=0).

## 11. Scattered Functionality in DesktopDlnaCast.MockRenderer (DesktopDlnaCast.MockRenderer): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: DesktopDlnaCast.MockRenderer.Discovery' DesktopDlnaCast.MockRenderer.Diagnostics

**Refactorings:** Merge Components

- Moved `MockSsdpResponder`, `MockRendererEventStore`, `MockRendererEvent` and `DiagnosticRedactor` from `tools/MockRenderer/Discovery/` and `tools/MockRenderer/Diagnostics/` to `tools/MockRenderer/`, namespace `DesktopDlnaCast.MockRenderer`.
- Removed the obsolete sub-namespace usings from `MockRendererHost`, `MockSsdpResponder`, `tools/NativeCastProbe/Program.cs` and `StaticMediaDlnaFlowTests`.

**Rationale:** The mock renderer is one test-double concern. `MockRendererHost` drives the SSDP responder, the SOAP codec and the event log; the merged component is one connected set. Behaviour and type names are unchanged.

## 12. Scattered Functionality in DesktopDlnaCast.MockRenderer (DesktopDlnaCast.MockRenderer): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: DesktopDlnaCast.MockRenderer.Soap' DesktopDlnaCast.MockRenderer.Diagnostics

**Refactorings:** Merge Components

- Moved `MockSoapCodec` and `MockSoapRequest` from `tools/MockRenderer/Soap/` to `tools/MockRenderer/`, namespace `DesktopDlnaCast.MockRenderer`.

**Rationale:** SOAP decoding and event recording now live in the component that uses them, so the concern is no longer spread over sub-namespaces.

## 13. Scattered Functionality in DesktopDlnaCast.MockRenderer (DesktopDlnaCast.MockRenderer): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: DesktopDlnaCast.MockRenderer.Diagnostics' DesktopDlnaCast.Streaming.Validation

**Refactorings:** Merge Components

- Merged `MockRenderer.Diagnostics` into `DesktopDlnaCast.MockRenderer` (see smell 11).

**Rationale:** The host's media-pull logic now uses only `Streaming.Validation.MpegTsInspector` from outside; event recording is local. MPEG-TS validation stays in `Streaming` instead of being copied.

## 14. Cyclic Dependency in DesktopDlnaCast.Upnp.Description (DesktopDlnaCast.Upnp): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: DesktopDlnaCast.Upnp.Description' DesktopDlnaCast.Upnp.Discovery

**Refactorings:** Move Class

- Moved `SsdpUsn` from `Upnp/Discovery/` to `src/DesktopDlnaCast.Upnp/Description/SsdpUsn.cs`, namespace `DesktopDlnaCast.Upnp.Description`.
- Removed the `Upnp.Discovery` using from `DeviceDescriptionParser`.
- Added a `Upnp.Description` using to `SsdpResponseParser` and `SsdpResponseParserTests`.

**Rationale:** UDN validation is a device-identity rule used by both components. It moved to `Description`, which `Discovery` already depends on, so only `Discovery -> Description` remains.

## 15. Unstable Dependency in DesktopDlnaCast.Upnp.Description (DesktopDlnaCast.Upnp): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): DesktopDlnaCast.Upnp.Http

**Refactorings:** Replace Type with Data

- Changed `UpnpHttpTransport(IOptions<DesktopDlnaCastOptions>)` to `UpnpHttpTransport(TimeSpan connectTimeout)`.
- `UpnpServiceCollectionExtensions` now registers `new UpnpHttpTransport(provider.GetRequiredService<IOptions<DesktopDlnaCastOptions>>().Value.NetworkTimeout)`. This is the only caller.

**Rationale:** `Upnp.Http` now has I=0, so `Description -> Http` points to a more stable component. The options lookup moved to the composition root (I=1). The same `NetworkTimeout` still sets `ConnectTimeout`.

## 16. Unstable Dependency in DesktopDlnaCast.Upnp.Soap (DesktopDlnaCast.Upnp): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): DesktopDlnaCast.Upnp.Http

**Refactorings:** Replace Type with Data

- Same change as for smell 15.

**Rationale:** With `Upnp.Http` at I=0, `Soap -> Http` points to a more stable component.

## 17. Feature Concentration in DesktopDlnaCast.Upnp.Tests.Discovery (DesktopDlnaCast.Upnp.Tests): not_fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [LanAddressPolicyTests]' [SsdpDiscoveryServiceTests' TestInterfaceProvider' TestSearchTransport' TestDescriptionClient]' [SsdpResponseParserTests]' [UdpSsdpSearchTransportTests]. LCC (Lack of Component Cohesion) = 0'57

**Refactorings:** none

- No change; `SsdpResponseParserTests` only gained a using for the moved `SsdpUsn`.

**Rationale:** Left unchanged for the same reason as smell 6. These fixtures for independent `Upnp.Discovery` classes mirror the production namespace.

## 18. Scattered Functionality in DesktopDlnaCast.Upnp.Tests.Rendering (DesktopDlnaCast.Upnp.Tests): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: DesktopDlnaCast.Upnp.Tests.Soap' DesktopDlnaCast.Upnp.Rendering

**Refactorings:** Move Method; Extract Class

- Removed the static helpers `CreateResponse` and `CreateActionResponse` from the test class `UpnpSoapClientTests`.
- Added `tests/DesktopDlnaCast.Upnp.Tests/SoapTestResponse.cs`: an `HttpResponseMessage` subclass with a `(HttpStatusCode, string body)` constructor and an `(action, UpnpServiceType, content)` constructor for 200 OK action envelopes.
- The Soap, Rendering, Capabilities and Transport tests now create `new SoapTestResponse(...)`; I removed their `Tests.Soap` usings and unused `System.Net` usings.

**Rationale:** These test components no longer use another component's test class as a helper library; the canned SOAP response is its own typed fixture. The generated responses are identical and no assertion changed.

## New smells

