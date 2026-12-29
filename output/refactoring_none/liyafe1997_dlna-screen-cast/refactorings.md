# Refactoring of the architectural smells of liyafe1997/dlna-screen-cast

I fixed all three cycles, all three unstable dependencies and the test-helper scattering. Each fix moves a type, or the knowledge it carried, to the component it belongs to. `ICastSession` and `IStaticMediaTestSession` now live in `Core.Casting`, so `Core.Abstractions` no longer depends on `Casting`. `NativeAbi` moved into `Media.Interop.Native`, and `SsdpUsn` moved into `Upnp.Description`. `UpnpHttpTransport` now takes a plain connect timeout instead of `IOptions<DesktopDlnaCastOptions>`, so `Upnp.Http` depends on nothing and is the most stable namespace. The shared SOAP response builders moved from the test class `UpnpSoapClientTests` into the shared `TestHttpMessageHandler`. The solution builds and every test still passes. The Feature Concentration smells on `App`, `Models`, `Media.Interop` and the test namespaces are unchanged, `Core.Abstractions` is only reduced, and the MockRenderer Scattered Functionality smells are unchanged. Removing them would mean splitting namespaces only to change counts, rewriting generated code, or redesigning tool and test code.

## 1. Feature Concentration in DesktopDlnaCast.App (DesktopDlnaCast.App): not_fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [App' MainWindow' Program]' [DisplayPickerTemplateSelector]' [IMainWindow_Bindings]' [IMainWindow_BindingsScopeConnector]. LCC (Lack of Component Cohesion) = 0'67

**Refactorings:** none

- No change.

**Rationale:** Left unchanged. Several of the classes are compiler-generated (`IMainWindow_Bindings`, `IMainWindow_BindingsScopeConnector` from XAML compilation). The `Program` classes belong to separate tool projects and are attributed to this namespace by the analyser. `DisplayPickerTemplateSelector` is a XAML template selector referenced only from markup. None of these is a real design problem I can fix without editing generated code or moving classes only to change counts.

## 2. Cyclic Dependency in DesktopDlnaCast.Core.Abstractions (DesktopDlnaCast.Core): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: DesktopDlnaCast.Core.Abstractions' DesktopDlnaCast.Core.Casting

**Refactorings:** Move Class

- Moved `IStaticMediaTestSession` from `src/DesktopDlnaCast.Core/Abstractions/Services.cs` to the new file `src/DesktopDlnaCast.Core/Casting/IStaticMediaTestSession.cs` (namespace `DesktopDlnaCast.Core.Casting`).
- Moved `ICastSession` to the new file `src/DesktopDlnaCast.Core/Casting/ICastSession.cs` (namespace `DesktopDlnaCast.Core.Casting`).
- Removed `using DesktopDlnaCast.Core.Casting;` from `Services.cs`, and the `Core.Abstractions` using from `tools/NativeCastProbe/Program.cs`, which no longer needs it.

**Rationale:** The cycle existed because two session interfaces in `Abstractions` used `CastSessionState`, `CastFailure` and `CastStopReason` from `Casting`. These interfaces describe cast sessions and are implemented by `LiveCastSession` and `StaticMediaTestSession` in `Casting`, so they now live next to their state types. `Abstractions` no longer depends on `Casting`; only `Casting -> Abstractions` remains. Every consumer (`MainViewModel`, `CoreServiceCollectionExtensions`, `StaticMediaDlnaFlowTests`, NativeCastProbe) already imported `Core.Casting`, so no new dependency appears. The interface members are unchanged, so behaviour is the same.

## 3. Feature Concentration in DesktopDlnaCast.Core.Abstractions (DesktopDlnaCast.Core): not_fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [IDlnaDiscoveryService]' [IDlnaRendererClient]' [IRendererCapabilityProbe]' [IStreamPublisher]' [ILiveStreamPublisher]' [IMediaCaptureSession' IMediaCaptureSessionFactory]' [IDisplayCaptureSourceProvider]' [IDisplayPreviewProvider]' [IUserSettingsStore]' [INetworkInterfaceSelector]' [IStreamMetadataFactory]' [ICompatibilityProfileStore]' [IStaticMediaTestSession]' [ICastSession]. LCC (Lack of Component Cohesion) = 0'93

**Refactorings:** Move Class

- Moved `ICastSession` and `IStaticMediaTestSession` out of `Core.Abstractions` into `Core.Casting`, next to their implementations (same change as for smell 2).

**Rationale:** Partly addressed. The component now has 12 independent interfaces instead of 14, and it no longer depends on `Casting`. What remains is a shared contracts namespace: each interface is a port for a different adapter (UPnP, streaming, media interop, settings). Splitting it into one namespace per interface would only change counts and would spread the contracts that every adapter references. I left the rest unchanged so as not to create many tiny components.

## 4. Unstable Dependency in DesktopDlnaCast.Core.Abstractions (DesktopDlnaCast.Core): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): DesktopDlnaCast.Core.Casting

**Refactorings:** Move Class

- Moved `ICastSession` and `IStaticMediaTestSession`, the only users of `CastSessionState`, `CastStopReason` and `CastFailure` in `Abstractions`, into `Core.Casting`.

**Rationale:** `Abstractions` (I=0.07) depended on the less stable `Casting` (I=0.48) only through these two interfaces. With the interfaces moved, `Abstractions` depends only on `Core.Models` (I=0), which is more stable than itself, so the unstable dependency is gone.

## 5. Feature Concentration in DesktopDlnaCast.Core.Models (DesktopDlnaCast.Core): not_fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [CaptureSourceKind]' [AspectRatioMode]' [AudioCaptureBackend]' [MediaVideoProcessorBackend]' [StreamMode]' [QualityProfile]' [AudioCastProfile]. LCC (Lack of Component Cohesion) = 1

**Refactorings:** none

- No change.

**Rationale:** Left unchanged. The smell lists seven independent enums (`CaptureSourceKind`, `AspectRatioMode`, `StreamMode`, `AudioCastProfile`, etc.). `Core.Models` is the shared vocabulary of the solution (Ca 19, I=0). Enums never reference each other, so any group of them gives LCC=1. Scattering them into many namespaces would add dependencies and only change counts.

## 6. Feature Concentration in DesktopDlnaCast.Core.Tests.Casting (DesktopDlnaCast.Core.Tests): not_fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [AudioCastProfileSelectorTests]' [CastSessionStateMachineTests]' [LiveCastSessionTests' FakeMediaSession' FakeMediaSessionFactory' FakeLivePublisher' FakeRendererClient' FakeCapabilityProbe' FakeMetadataFactory' StaticMediaTestSessionTests' FakeStreamPublisher]' [ListSearchExtensions]. LCC (Lack of Component Cohesion) = 0'33

**Refactorings:** none

- No change.

**Rationale:** Left unchanged. `Core.Tests.Casting` holds tests for independent classes of `Core.Casting` (selector, state machine, sessions) plus their fakes. Splitting a test namespace into one namespace per fixture would only change counts and would not match the production structure the tests mirror.

## 7. Scattered Functionality in DesktopDlnaCast.IntegrationTests.MockRenderer (DesktopDlnaCast.IntegrationTests): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: DesktopDlnaCast.MockRenderer' DesktopDlnaCast.Streaming.Publishing' DesktopDlnaCast.Upnp.Transport' DesktopDlnaCast.MockRenderer.Diagnostics

**Refactorings:** none

- No change.

**Rationale:** Left unchanged. `StaticMediaDlnaFlowTests` is an end-to-end integration test. Its purpose is to wire the mock renderer, the stream publishers and the UPnP clients together and observe the whole flow. Using several components is the point of that test, so reducing it would remove coverage.

## 8. Cyclic Dependency in DesktopDlnaCast.Media.Interop (DesktopDlnaCast.Media.Interop): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: DesktopDlnaCast.Media.Interop' DesktopDlnaCast.Media.Interop.Native

**Refactorings:** Move Class

- Moved `src/DesktopDlnaCast.Media.Interop/NativeAbi.cs` to `src/DesktopDlnaCast.Media.Interop/Native/NativeAbi.cs` and changed its namespace to `DesktopDlnaCast.Media.Interop.Native`.

**Rationale:** The cycle existed because `Native.NativeMethods` read `NativeAbi.LibraryName` from the parent namespace. `NativeAbi` holds the native library name and ABI version, which is part of the P/Invoke contract, so it belongs in `Native`. `NativeMediaCaptureSession`, its factory and `NativeAbiLayoutTests` already import `Media.Interop.Native`, so they compile unchanged. Only `Interop -> Interop.Native` remains, and the constant values are unchanged.

## 9. Feature Concentration in DesktopDlnaCast.Media.Interop (DesktopDlnaCast.Media.Interop): not_fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [NativeAbi' NativeMediaCaptureSession' NativeMediaCaptureSessionFactory' NativeMediaException]' [WindowsDisplayCaptureSourceProvider' MonitorInfo' NativeRectangle]' [WindowsDisplayPreviewProvider' BitmapInfo' BitmapInfoHeader]. LCC (Lack of Component Cohesion) = 0'3

**Refactorings:** none

- No dedicated change. Moving `NativeAbi` into `Native` (smell 8) does not change the set of independent classes.

**Rationale:** Left unchanged. The three groups (native capture session, Win32 display/window enumeration, GDI preview capture) are three Windows adapters for `Core.Abstractions` ports in one interop assembly. Moving the two display providers into their own namespace would still leave two unrelated classes there, which only moves the Feature Concentration smell. One namespace per class would only change counts. Tying them together with an artificial shared helper would be refactoring for the tool's sake.

## 10. Unstable Dependency in DesktopDlnaCast.Media.Interop.Native (DesktopDlnaCast.Media.Interop): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): DesktopDlnaCast.Media.Interop

**Refactorings:** Move Class

- Moved `NativeAbi` into `DesktopDlnaCast.Media.Interop.Native` (same change as for smell 8).

**Rationale:** `Interop.Native` depended on the less stable `Media.Interop` only for `NativeAbi`. With `NativeAbi` inside `Native`, the component has no outgoing dependency (I=0), so it cannot depend on anything less stable.

## 11. Scattered Functionality in DesktopDlnaCast.MockRenderer (DesktopDlnaCast.MockRenderer): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: DesktopDlnaCast.MockRenderer.Discovery' DesktopDlnaCast.MockRenderer.Diagnostics

**Refactorings:** none

- No change.

**Rationale:** Left unchanged. `MockRendererEventStore` is the diagnostics log of the mock renderer tool, used by `MockSsdpResponder` and `MockRendererHost` to record events for test assertions. Recording diagnostics is a cross-cutting concern by design. Removing these calls would remove the tool's machine-readable assertion feature, and wrapping them would only hide the dependency.

## 12. Scattered Functionality in DesktopDlnaCast.MockRenderer (DesktopDlnaCast.MockRenderer): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: DesktopDlnaCast.MockRenderer.Soap' DesktopDlnaCast.MockRenderer.Diagnostics

**Refactorings:** none

- No change.

**Rationale:** Left unchanged for the same reason as smell 11. `MockRendererHost` decodes SOAP with `MockSoapCodec` and records the decoded action in the event store. That is the intended assertion interface of the test tool, not duplicated responsibility.

## 13. Scattered Functionality in DesktopDlnaCast.MockRenderer (DesktopDlnaCast.MockRenderer): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: DesktopDlnaCast.MockRenderer.Diagnostics' DesktopDlnaCast.Streaming.Validation

**Refactorings:** none

- No change.

**Rationale:** Left unchanged for the same reason as smell 11. The mock renderer validates pulled media with `Streaming.Validation.MpegTsInspector` and records the result in its event store. Removing either dependency would remove a feature of the test tool or copy the inspector code.

## 14. Cyclic Dependency in DesktopDlnaCast.Upnp.Description (DesktopDlnaCast.Upnp): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: DesktopDlnaCast.Upnp.Description' DesktopDlnaCast.Upnp.Discovery

**Refactorings:** Move Class

- Moved `SsdpUsn` from `src/DesktopDlnaCast.Upnp/Discovery/` to `src/DesktopDlnaCast.Upnp/Description/SsdpUsn.cs` and changed its namespace to `DesktopDlnaCast.Upnp.Description`.
- Removed `using DesktopDlnaCast.Upnp.Discovery;` from `DeviceDescriptionParser`.
- Added `using DesktopDlnaCast.Upnp.Description;` to `SsdpResponseParser` and `SsdpResponseParserTests`.

**Rationale:** The cycle existed because `Description.DeviceDescriptionParser` used `Discovery.SsdpUsn` to normalise the UDN, while `Discovery.SsdpDiscoveryService` uses `Description.IDeviceDescriptionClient`. UDN validation is a device-identity rule that both use, and `Discovery` already depends on `Description`, so the helper moved down. The only remaining direction is `Discovery -> Description`, and no new component edge appears: `Upnp.Tests.Discovery` already depended on `Description`. The code is unchanged.

## 15. Unstable Dependency in DesktopDlnaCast.Upnp.Description (DesktopDlnaCast.Upnp): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): DesktopDlnaCast.Upnp.Http

**Refactorings:** Replace Type with Data

- Changed the constructor `UpnpHttpTransport(IOptions<DesktopDlnaCastOptions>)` to `UpnpHttpTransport(TimeSpan connectTimeout)` and removed its `Core.Configuration` and `Microsoft.Extensions.Options` usings.
- In `UpnpServiceCollectionExtensions`, the registration now creates the transport with `new UpnpHttpTransport(provider.GetRequiredService<IOptions<DesktopDlnaCastOptions>>().Value.NetworkTimeout)`. This is the only caller.

**Rationale:** `Upnp.Http` was less stable than its dependents `Description` and `Soap` only because `UpnpHttpTransport` depended on `Core.Configuration`. It now receives the single value it needs, so `Upnp.Http` has no outgoing dependency (I=0) and `Description -> Http` points to a more stable component. The configuration lookup moved to the composition root `Upnp.DependencyInjection` (already I=1.00), which now also depends on the stable `Core.Configuration`; that edge creates no smell. Behaviour is the same: the same `NetworkTimeout` value sets `ConnectTimeout`, and the container still creates and disposes the singleton.

## 16. Unstable Dependency in DesktopDlnaCast.Upnp.Soap (DesktopDlnaCast.Upnp): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): DesktopDlnaCast.Upnp.Http

**Refactorings:** Replace Type with Data

- Same change as for smell 15: `UpnpHttpTransport` takes a `TimeSpan` instead of `IOptions<DesktopDlnaCastOptions>`, and the options lookup moved to `UpnpServiceCollectionExtensions`.

**Rationale:** `Soap` (I=0.08) depended on the less stable `Http` (I=0.25) for `BoundedHttpContentReader`. With `Http` free of outgoing dependencies, its instability is 0, so `Soap -> Http` now points to a more stable component.

## 17. Feature Concentration in DesktopDlnaCast.Upnp.Tests.Discovery (DesktopDlnaCast.Upnp.Tests): not_fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [LanAddressPolicyTests]' [SsdpDiscoveryServiceTests' TestInterfaceProvider' TestSearchTransport' TestDescriptionClient]' [SsdpResponseParserTests]' [UdpSsdpSearchTransportTests]. LCC (Lack of Component Cohesion) = 0'57

**Refactorings:** none

- No change; `SsdpResponseParserTests` only gained a using for the moved `SsdpUsn`.

**Rationale:** Left unchanged for the same reason as smell 6. These test fixtures for independent `Upnp.Discovery` classes mirror the production namespace, and splitting them would only change counts.

## 18. Scattered Functionality in DesktopDlnaCast.Upnp.Tests.Rendering (DesktopDlnaCast.Upnp.Tests): renamed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: DesktopDlnaCast.Upnp.Tests.Soap' DesktopDlnaCast.Upnp.Rendering

**Refactorings:** Move Method

- Moved the static helpers `CreateResponse` and `CreateActionResponse` from the test class `DesktopDlnaCast.Upnp.Tests.Soap.UpnpSoapClientTests` to the shared test double `DesktopDlnaCast.Upnp.Tests.TestHttpMessageHandler`.
- Updated `RenderingControlClientTests`, `ConnectionManagerClientTests`, `AvTransportClientTests` and `UpnpSoapClientTests` to call `TestHttpMessageHandler.CreateResponse` and `TestHttpMessageHandler.CreateActionResponse`, and removed their `using DesktopDlnaCast.Upnp.Tests.Soap;`.

**Rationale:** The Rendering, Capabilities and Transport tests used the SOAP client's test class as a helper library, so testing the rendering client also pulled in the `Tests.Soap` component. The canned HTTP/SOAP responses are now part of the shared HTTP test double that every one of these tests already uses. The dependencies `Tests.Rendering`, `Tests.Capabilities`, `Tests.Transport -> Tests.Soap` are gone, and no new component edge was added. I put the helpers on the existing class instead of a new one so the root test namespace does not get a second, unrelated class. Assertions and the generated responses are identical.

## New smells

- Scattered Functionality in DesktopDlnaCast.Upnp.Tests.Soap (DesktopDlnaCast.Upnp.Tests): The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: DesktopDlnaCast.Upnp.Tests' DesktopDlnaCast.Upnp.Soap
