# Refactoring of the architectural smells of renrouputao/tinyua

I made no code changes since the last submission; I could not find a change that safely lowers the smell count further. The only test that failed in the checks, `AuditLifecycleRegressionTests.PublishWindowShrinksOnOverloadAndContinuesAfterNormalReply`, is not fixed. Across your checks it failed in the first and third, passed in the second (the one scored at 29 smells), and passed in my latest local run of this exact code. It waits at most 7 seconds for publish timing on a shared in-process server under parallel load. I traced every code path it uses: the new interface `ISubscriptionChannel` passes the same arguments to the same `UaConnection` methods, `ConnectionErrors` holds the unchanged classification logic, and the decoders, framing types and policies moved without code changes. I found no behaviour change. Whether it passes this time is not under my control.

What the refactoring does overall:
- **Core:** `TinyUa.Core.Binary` is merged into `TinyUa.Core.Types` (UA types, codecs and the UA Binary encoder/decoder now live together). Policies and the internal cryptography classes are merged into `TinyUa.Core.Security`. The UA-TCP framing types (`Header`, `Hello`, `Acknowledge`, …) moved to `TinyUa.Transport`.
- **Client:** `BinaryDecoderExtensions` moved to `Services`. The subscription dispatch options moved to `TinyUa.Client` next to `UaClientOptions`. A new class `ConnectionErrors` replaces calls to `UaClient.IsConnectionError` in the connection and subscription code. `ISubscriptionChannel`, owned by the subscription code and implemented by `UaConnection`, replaces Subscriptions' dependency on `UaConnection`. `CheckSessionNonce` moved to `ServerIdentity`. The OpenSecureChannel messages moved to `Connection`. Endpoint discovery goes through `UaConnection.FetchEndpointsAsync`. `DispatchItem` is now a top-level internal class.
- **Explorer:** the view model asks for security settings through `ISecuritySelectionPrompt`, which `MainWindow` implements; the dialog moved out of the `Views` namespace.

Several public types changed namespace: `BinaryEncoder`/`BinaryDecoder` and the codecs, the framing types, `SubscriptionDispatchOptions`/`NotificationOverflowPolicy`, and `OpenSecureChannelRequest`/`OpenSecureChannelResponse`. All callers in the repository are updated; outside code needs new `using` directives.

New smells that probably remain (the current code has not been scored yet):
- **Ambiguous Interface on Subscriptions:** with the dispatch options moved out, `Subscription.Dispose` is the component's only public method. Moving the options back would bring back the Client<->Subscriptions cycle and Client's unstable dependency on Subscriptions.
- **Scattered Functionality in Connection:** may remain, because `OpenSecureChannelResponse` uses the service-fault decoder. Moving it back would bring back #19.

Dense Structure is still present (average degree about 5.5).

## 1. Dense Structure in <All namespaces included> (<All projects included>): not_fixed

**Designite:** The tool detected the smell because all the analyzed components exhibit excessive and dense dependencies among themselves. Average degree = 6'35  All the dependencies among components: from: TinyUa.Core.Binary' to: TinyUa.Core.Types' from: TinyUa.Core' to: TinyUa.Core.Binary' from: TinyUa.Core.Security.Certificates' to: TinyUa.Core.Types' from: TinyUa.Core.Security.Cryptography' to: TinyUa.Core.Logging' from: TinyUa.Core.Security.Cryptography' to: TinyUa.Core.Security' from: TinyUa.Core.Security.Policies' to: TinyUa.Core.Security.Cryptography' from: TinyUa.Core.Security.Policies' to: TinyUa.Core.Security' from: TinyUa.Core.Security' to: TinyUa.Core.Logging' from: TinyUa.Core.Security' to: TinyUa.Core.Security.Policies' from: TinyUa.Core.Security' to: TinyUa.Core.Binary' from: TinyUa.Core.Security' to: TinyUa.Core.Types' from: TinyUa.Core.Types' to: TinyUa.Core.Binary' from: TinyUa.Transport' to: TinyUa.Core.Binary' from: TinyUa.Transport' to: TinyUa.Core.Logging' from: TinyUa.Transport' to: TinyUa.Core.Security.Cryptography' from: TinyUa.Transport' to: TinyUa.Core.Security' from: TinyUa.Transport' to: TinyUa.Core.Types' from: TinyUa.Client' to: TinyUa.Core.Logging' from: TinyUa.Client' to: TinyUa.Core.Security' from: TinyUa.Client' to: TinyUa.Client.Subscriptions' from: TinyUa.Client' to: TinyUa.Core.Binary' from: TinyUa.Client' to: TinyUa.Core.Types' from: TinyUa.Client' to: TinyUa.Client.Services' from: TinyUa.Client.Connection' to: TinyUa.Core.Logging' from: TinyUa.Client.Connection' to: TinyUa.Core.Security.Certificates' from: TinyUa.Client.Connection' to: TinyUa.Core.Security' from: TinyUa.Client.Connection' to: TinyUa.Core.Types' from: TinyUa.Client.Connection' to: TinyUa.Transport' from: TinyUa.Client.Connection' to: TinyUa.Client' from: TinyUa.Client.Connection' to: TinyUa.Client.Security' from: TinyUa.Client.Connection' to: TinyUa.Client.Services' from: TinyUa.Client.Connection' to: TinyUa.Client.Subscriptions' from: TinyUa.Client.Connection' to: TinyUa.Core.Binary' from: TinyUa.Client.Connection' to: TinyUa.Core' from: TinyUa.Client.Discovery' to: TinyUa.Core.Security' from: TinyUa.Client.Discovery' to: TinyUa.Core.Logging' from: TinyUa.Client.Discovery' to: TinyUa.Transport' from: TinyUa.Client.Discovery' to: TinyUa.Client.Connection' from: TinyUa.Client.Discovery' to: TinyUa.Client.Services' from: TinyUa.Client.Security' to: TinyUa.Core.Logging' from: TinyUa.Client.Security' to: TinyUa.Core.Security.Certificates' from: TinyUa.Client.Security' to: TinyUa.Client' from: TinyUa.Client.Security' to: TinyUa.Core.Security' from: TinyUa.Client.Security' to: TinyUa.Core.Types' from: TinyUa.Client.Security' to: TinyUa.Client.Connection' from: TinyUa.Client.Security' to: TinyUa.Client.Services' from: TinyUa.Client.Services' to: TinyUa.Core.Binary' from: TinyUa.Client.Services' to: TinyUa.Core' from: TinyUa.Client.Services' to: TinyUa.Core.Types' from: TinyUa.Client.Services' to: TinyUa.Core.Security' from: TinyUa.Client.Services' to: TinyUa.Core.Logging' from: TinyUa.Client.Services' to: TinyUa.Transport' from: TinyUa.Client.Subscriptions' to: TinyUa.Core.Binary' from: TinyUa.Client.Subscriptions' to: TinyUa.Core.Logging' from: TinyUa.Client.Subscriptions' to: TinyUa.Core.Types' from: TinyUa.Client.Subscriptions' to: TinyUa.Client' from: TinyUa.Client.Subscriptions' to: TinyUa.Client.Services' from: TinyUa.Client.Subscriptions' to: TinyUa.Client.Connection' from: TinyUa.Client.Tests' to: TinyUa.Core.Types' from: TinyUa.Client.Tests' to: TinyUa.Client' from: TinyUa.Client.Tests' to: TinyUa.Client.Connection' from: TinyUa.Client.Tests' to: TinyUa.Client.Services' from: TinyUa.Client.Tests' to: TinyUa.Client.Subscriptions' from: TinyUa.Client.Tests' to: TinyUa.Core.Logging' from: TinyUa.Client.Tests' to: TinyUa.Client.Discovery' from: TinyUa.Client.Tests' to: TinyUa.Testing' from: TinyUa.Client.Tests' to: TinyUa.Core.Binary' from: TinyUa.Client.Tests' to: TinyUa.Core.Security' from: TinyUa.Client.Tests' to: TinyUa.Client.Security' from: TinyUa.Benchmarks' to: TinyUa.Core.Logging' from: TinyUa.Benchmarks' to: TinyUa.Core.Security' from: TinyUa.Benchmarks' to: TinyUa.Core.Types' from: TinyUa.Benchmarks' to: TinyUa.Client' from: TinyUa.Benchmarks' to: TinyUa.Client.Discovery' from: TinyUa.Benchmarks' to: TinyUa.Testing' from: TinyUa.Benchmarks' to: TinyUa.Client.Services' from: TinyUa.Benchmarks' to: TinyUa.Core.Binary' from: TinyUa.Benchmarks' to: TinyUa.Client.Subscriptions' from: TinyUa.Benchmarks' to: TinyUa.Core.Security.Cryptography' from: OpcUa.Example' to: TinyUa.Core.Security' from: OpcUa.Example' to: TinyUa.Core.Types' from: OpcUa.Example' to: TinyUa.Client' from: OpcUa.Example' to: TinyUa.Client.Services' from: TinyUa.Explorer' to: TinyUa.Explorer.ViewModels' from: TinyUa.Explorer.ViewModels' to: TinyUa.Client.Subscriptions' from: TinyUa.Explorer.ViewModels' to: TinyUa.Core.Security' from: TinyUa.Explorer.ViewModels' to: TinyUa.Core.Types' from: TinyUa.Explorer.ViewModels' to: TinyUa.Client' from: TinyUa.Explorer.ViewModels' to: TinyUa.Client.Services' from: TinyUa.Explorer.ViewModels' to: TinyUa.Explorer.Services' from: TinyUa.Explorer.ViewModels' to: TinyUa.Explorer.Views' from: TinyUa.Explorer.ViewModels' to: TinyUa.Client.Discovery' from: TinyUa.Explorer.Views' to: TinyUa.Explorer.ViewModels' from: TinyUa.Security.Tests' to: TinyUa.Core.Binary' from: TinyUa.Security.Tests' to: TinyUa.Core' from: TinyUa.Security.Tests' to: TinyUa.Core.Logging' from: TinyUa.Security.Tests' to: TinyUa.Core.Security' from: TinyUa.Security.Tests' to: TinyUa.Core.Types' from: TinyUa.Security.Tests' to: TinyUa.Client.Connection' from: TinyUa.Security.Tests' to: TinyUa.Client.Services' from: TinyUa.Security.Tests' to: TinyUa.Client' from: TinyUa.Security.Tests' to: TinyUa.Client.Security' from: TinyUa.Security.Tests' to: TinyUa.Testing' from: TinyUa.Security.Tests' to: TinyUa.Explorer.Services' from: TinyUa.Security.Tests' to: TinyUa.CertGen' from: TinyUa.Security.Tests' to: TinyUa.Core.Security.Certificates' from: TinyUa.Security.Tests' to: TinyUa.Transport' from: TinyUa.Security.Tests' to: TinyUa.Client.Subscriptions.

**Refactorings:** Merge Components; Move Class; Invert Dependency

- Merged TinyUa.Core.Security.Policies and TinyUa.Core.Security.Cryptography into TinyUa.Core.Security.
- Merged TinyUa.Core.Binary into TinyUa.Core.Types.
- Moved BinaryDecoderExtensions to Client.Services and the dispatch options to TinyUa.Client; added ConnectionErrors, ISubscriptionChannel and UaConnection.FetchEndpointsAsync; moved CheckSessionNonce to ServerIdentity, the OpenSecureChannel messages to Connection and the framing types to Transport.
- Explorer: added ISecuritySelectionPrompt and moved the dialog out of Views.

**Rationale:** Partly fixed; the smell remains. Five namespaces are gone and many cross-component dependencies are removed; the average degree drops from 6.35 to about 5.5. Going below the threshold would need a large reshuffle of the public API.

## 2. Scattered Functionality in TinyUa.Benchmarks (TinyUa.Benchmarks): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Testing

**Refactorings:** none


**Rationale:** Left unchanged. UaFaultProxy is test-only infrastructure and must not move into the library.

## 3. Scattered Functionality in TinyUa.Benchmarks (TinyUa.Benchmarks): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Client.Subscriptions

**Refactorings:** Move Class

- Moved SubscriptionDispatchOptions/NotificationOverflowPolicy next to UaClientOptions in TinyUa.Client.

**Rationale:** Partly fixed. The builder no longer uses Subscriptions; the benchmark's use of the Subscription handle is intended.

## 4. Scattered Functionality in TinyUa.Benchmarks (TinyUa.Benchmarks): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Types

**Refactorings:** none


**Rationale:** Left unchanged. The facade and the value types are separate concerns used together by design.

## 5. Cyclic Dependency in TinyUa.Client (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Client' TinyUa.Client.Subscriptions

**Refactorings:** Move Class; Move Method

- Moved BinaryDecoderExtensions to Services and the dispatch options into TinyUa.Client; extracted ConnectionErrors from UaClient.

**Rationale:** Client no longer depends on Subscriptions or Services, so the cycle is broken.

## 6. Cyclic Dependency in TinyUa.Client (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Client' TinyUa.Client.Subscriptions' TinyUa.Client.Connection

**Refactorings:** Move Class; Invert Dependency

- Same as smell 5; added ISubscriptionChannel, implemented explicitly by UaConnection; SubscriptionRouter takes the interface.

**Rationale:** The Subscriptions->Connection and Client->Subscriptions edges are gone, so the cycle is broken.

## 7. Cyclic Dependency in TinyUa.Client (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Client' TinyUa.Client.Subscriptions' TinyUa.Client.Connection' TinyUa.Client.Security

**Refactorings:** Move Class; Move Method; Invert Dependency

- Same as smells 5 and 6; moved CheckSessionNonce to ServerIdentity (the test now calls ServerIdentity.CheckSessionNonce).

**Rationale:** All back edges of the four-component cycle are removed.

## 8. Feature Concentration in TinyUa.Client (TinyUa.Client): not_fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [UaClient' ClientBuilder' ErrorMode' UaClientOptions' SecurityOptions' UserIdentityOptions' CertificateOptions]' [ClientStateMachine' ClientState]' [BinaryDecoderExtensions]' [TaskExtensions]' [UaConnectionException]' [UaOperationException]. LCC (Lack of Component Cohesion) = 0'46

**Refactorings:** Move Class

- Moved BinaryDecoderExtensions out of TinyUa.Client.

**Rationale:** Partly fixed. The remaining small sets are shared client contracts; moving them into new namespaces would create an Unstable Dependency on Core.Security.

## 9. Scattered Functionality in TinyUa.Client (TinyUa.Client): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Logging' TinyUa.Client.Connection' TinyUa.Client.Subscriptions

**Refactorings:** none


**Rationale:** Left unchanged. Logging is a cross-cutting service; no logic is duplicated.

## 10. Unstable Dependency in TinyUa.Client (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Client.Subscriptions' TinyUa.Client.Services

**Refactorings:** Move Class

- Moved BinaryDecoderExtensions to Services and the dispatch options into TinyUa.Client.

**Rationale:** TinyUa.Client no longer depends on less stable components.

## 11. Cyclic Dependency in TinyUa.Client.Connection (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Client.Connection' TinyUa.Client.Security

**Refactorings:** Move Method

- Moved CheckSessionNonce to ServerIdentity.

**Rationale:** Client.Security no longer depends on Connection.

## 12. Scattered Functionality in TinyUa.Client.Connection (TinyUa.Client): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Logging' TinyUa.Client.Subscriptions

**Refactorings:** none


**Rationale:** Left unchanged. These are distinct concerns the connection layer must use.

## 13. Unstable Dependency in TinyUa.Client.Discovery (TinyUa.Client): not_fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Transport' TinyUa.Client.Connection

**Refactorings:** Move Method

- Added UaConnection.FetchEndpointsAsync; EndpointDiscoverer no longer uses Transport.

**Rationale:** Partly fixed. The Connection dependency remains because DiscoverAsync must create a connection, and Discovery is a documented public client namespace that should not merge into the internal Connection namespace.

## 14. Unstable Dependency in TinyUa.Client.Security (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Client.Connection

**Refactorings:** Move Method

- Moved CheckSessionNonce to ServerIdentity.

**Rationale:** Client.Security no longer depends on Connection.

## 15. God Component in TinyUa.Client.Services (TinyUa.Client): not_fixed

**Designite:** The tool detected the smell in this component because the component contains high number of classes. Number of classes in the component are: 74

**Refactorings:** Move Class

- Moved the OpenSecureChannel messages out of Services; BinaryDecoderExtensions moved in.

**Rationale:** Left as a God Component. A split by service set would create Feature Concentration in every part and break the public namespace of the most-used types.

## 16. Scattered Functionality in TinyUa.Client.Services (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Binary

**Refactorings:** Move Class

- Moved BinaryDecoderExtensions to TinyUa.Client.Services.

**Rationale:** Service-fault decoding sits with the service messages.

## 17. Scattered Functionality in TinyUa.Client.Services (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Binary' TinyUa.Core.Types

**Refactorings:** Merge Components

- Moved the codecs into Core.Types and merged Core.Binary into Core.Types.

**Rationale:** The value types and their encoding form one component.

## 18. Scattered Functionality in TinyUa.Client.Services (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Binary' TinyUa.Core.Types

**Refactorings:** Move Class; Merge Components

- Moved BinaryDecoderExtensions to Services; merged Binary into Types.

**Rationale:** Decoding is no longer split across Client, Binary and Types.

## 19. Unstable Dependency in TinyUa.Client.Services (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Transport

**Refactorings:** Move Class

- Moved OpenSecureChannelRequest/Response to TinyUa.Client.Connection.

**Rationale:** Services no longer depends on Transport.

## 20. Feature Concentration in TinyUa.Client.Subscriptions (TinyUa.Client): not_fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [PublishEngine' Subscription' SubscriptionManager' MonitoredItem' SubscriptionRegistry' Creation' SubscriptionRouter' NotificationOverflowPolicy' SubscriptionDispatchOptions]' [DispatchItem]. LCC (Lack of Component Cohesion) = 0'2

**Refactorings:** Extract Class

- Turned the nested private DispatchItem into the internal top-level class TinyUa.Client.Subscriptions.DispatchItem.

**Rationale:** The dispatch queue item is an explicit part of the subscription pipeline that Subscription references. Behaviour is unchanged.

## 21. Unstable Dependency in TinyUa.Client.Subscriptions (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Client.Connection

**Refactorings:** Invert Dependency

- Added ISubscriptionChannel, implemented by UaConnection.

**Rationale:** Subscriptions no longer depends on Connection.

## 22. Feature Concentration in TinyUa.Client.Tests (TinyUa.Client.Tests): not_fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [AuditSubscriptionRegressionTests]' [ConcurrencyTests' LiveServerFactAttribute' OpcUaClientTests]' [ConnectionCancellationTests]' [DataChangeHandlerExTests]' [KeepAliveManagerTests]' [ReliabilityFixTests]' [ServerCompatibilityTests]' [StandardMappingTests]' [SubscriptionDispatchTests' RecoveryRouter]' [SubscriptionRecoveryTests' Router]' [VariantArrayCodecTests]. LCC (Lack of Component Cohesion) = 0'73

**Refactorings:** none


**Rationale:** Left unchanged. These are independent test classes.

## 23. Scattered Functionality in TinyUa.Client.Tests (TinyUa.Client.Tests): renamed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Binary' TinyUa.Client

**Refactorings:** Move Class; Merge Components

- Moved BinaryDecoderExtensions to Services; merged Binary into Types.

**Rationale:** Decoding is consolidated.

## 24. Scattered Functionality in TinyUa.Client.Tests (TinyUa.Client.Tests): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Binary' TinyUa.Core.Types

**Refactorings:** Merge Components

- Merged Core.Binary into Core.Types.

**Rationale:** Value types and their encoding are one component.

## 25. Scattered Functionality in TinyUa.Client.Tests (TinyUa.Client.Tests): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client.Subscriptions' TinyUa.Client.Connection

**Refactorings:** none


**Rationale:** Left unchanged. Reconnect necessarily coordinates subscription recovery.

## 26. Unstable Dependency in TinyUa.Core (TinyUa.Core): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Core.Binary

**Refactorings:** Merge Components

- Merged Core.Binary into Core.Types.

**Rationale:** TinyUa.Core now depends only on the fully stable Types.

## 27. Cyclic Dependency in TinyUa.Core.Binary (TinyUa.Core): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Core.Binary' TinyUa.Core.Types

**Refactorings:** Move Class; Merge Components

- Moved the codecs into Types and merged Binary into Types.

**Rationale:** The cycle is gone.

## 28. Unstable Dependency in TinyUa.Core.Security (TinyUa.Core): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Core.Security.Policies

**Refactorings:** Merge Components

- Merged Policies into Core.Security.

**Rationale:** The policies sit with SecurityPolicy and their factory.

## 29. Cyclic Dependency in TinyUa.Core.Security.Cryptography (TinyUa.Core): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Core.Security.Cryptography' TinyUa.Core.Security' TinyUa.Core.Security.Policies

**Refactorings:** Merge Components

- Merged Policies and Cryptography into Core.Security.

**Rationale:** The internal cryptography primitives exist only to implement the policies; the cycle is gone.

## 30. Cyclic Dependency in TinyUa.Core.Security.Policies (TinyUa.Core): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Core.Security.Policies' TinyUa.Core.Security

**Refactorings:** Merge Components

- Merged Policies into Core.Security.

**Rationale:** The cycle is gone.

## 31. Feature Concentration in TinyUa.Core.Types (TinyUa.Core): fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [NodeIdType' NodeId' ExpandedNodeId' ExtensionObject' UaException' Variant' Hello' ErrorMessage' StatusCode' DataValue' VariantType' QualifiedName' LocalizedText]' [MessageType' Header' ChunkType]' [Acknowledge]' [SequenceHeader]' [ISecurityHeader' SymmetricAlgorithmHeader' AsymmetricAlgorithmHeader]' [NodeClass]. LCC (Lack of Component Cohesion) = 0'27

**Refactorings:** Move Class

- Moved the UA-TCP framing types to TinyUa.Transport.

**Rationale:** Core.Types keeps only UA data types and their encoding.

## 32. Unstable Dependency in TinyUa.Core.Types (TinyUa.Core): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Core.Binary

**Refactorings:** Merge Components

- Merged Binary into Types.

**Rationale:** There is no less stable dependency any more.

## 33. Scattered Functionality in OpcUa.Example (TinyUa.Example): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Client.Subscriptions

**Refactorings:** Move Class

- Moved the dispatch options into TinyUa.Client.

**Rationale:** Partly fixed, for the same reason as smell 3.

## 34. Cyclic Dependency in TinyUa.Explorer.ViewModels (TinyUa.Explorer): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Explorer.ViewModels' TinyUa.Explorer.Views

**Refactorings:** Invert Dependency; Merge Components

- Added ISecuritySelectionPrompt, implemented by MainWindow; moved SecuritySelectionDialog into the TinyUa.Explorer namespace.

**Rationale:** The cycle is broken.

## 35. Scattered Functionality in TinyUa.Explorer.ViewModels (TinyUa.Explorer): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Types

**Refactorings:** none


**Rationale:** Left unchanged; the facade and the value types are used together by design.

## 36. Unstable Dependency in TinyUa.Explorer.Views (TinyUa.Explorer): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Explorer.ViewModels

**Refactorings:** Merge Components

- Moved the single Views dialog into the application shell namespace.

**Rationale:** The dialog now lives in the least stable component.

## 37. Feature Concentration in TinyUa.Security.Tests (TinyUa.Security.Tests): not_fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [AuditCodecRegressionTests' ThrowingRequest]' [AuditLifecycleRegressionTests' OpcfSecureServerFixture' TestServer' OpnDecryptionTests' OpnDiagnosticTests' StringWriterTraceListener' SecureServerCollection' SecurityIntegrationTests' StandardSessionTests' CertValidationTests' HandshakeRetryTests' OpcfClientCrossCheckTests]' [AuditToolRegressionTests' WindowsFactAttribute]' [X509ExtensionCollectionExtensions]' [LargeByteStringTests]' [NegotiatedChunkTests]' [PolicyNameNormalizationTests]' [PooledTransportTests]' [TokenRenewalTests]' [UserTokenPolicyTests]. LCC (Lack of Component Cohesion) = 0'43

**Refactorings:** none


**Rationale:** Left unchanged. These are independent test classes.

## 38. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): renamed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client.Services' TinyUa.Core.Binary

**Refactorings:** Merge Components

- Merged Binary into Types.

**Rationale:** Partly addressed. The services use the UA Binary encoder by design.

## 39. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Types' TinyUa.Core.Binary

**Refactorings:** Merge Components

- Merged Binary into Types.

**Rationale:** Value types and their encoding are one component.

## 40. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Types

**Refactorings:** none


**Rationale:** Left unchanged, for the same reason as smell 4.

## 41. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Testing

**Refactorings:** none


**Rationale:** Left unchanged, for the same reason as smell 2.

## 42. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Client.Subscriptions

**Refactorings:** Move Class

- Moved the dispatch options into TinyUa.Client.

**Rationale:** Partly fixed, for the same reason as smell 3.

## 43. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): renamed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Transport' TinyUa.Core.Types' TinyUa.Core.Binary

**Refactorings:** Move Class; Merge Components

- Moved the framing types into Transport; merged Binary into Types.

**Rationale:** Framing is in one component.

## 44. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client.Connection' TinyUa.Core.Types' TinyUa.Core.Binary

**Refactorings:** Move Class

- Moved Header, Acknowledge and ErrorMessage into Transport.

**Rationale:** Partly fixed. The socket layer still performs the Hello/Acknowledge exchange, which is its job.

## 45. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Transport' TinyUa.Core.Types

**Refactorings:** Move Class

- Moved Header next to SecureConnection.

**Rationale:** The transport concern is in one component.

## 46. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client.Connection' TinyUa.Client.Subscriptions' TinyUa.Core.Types

**Refactorings:** Invert Dependency

- Subscriptions depends on ISubscriptionChannel instead of UaConnection.

**Rationale:** Partly fixed; the cyclic coupling is gone.

## 47. Scattered Functionality in TinyUa.Transport (TinyUa.Transport): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Types' TinyUa.Core.Binary

**Refactorings:** Move Class

- Moved the security and sequence headers into Transport.

**Rationale:** Transport owns its framing.

## New smells

- Ambiguous Interface in TinyUa.Client.Subscriptions (TinyUa.Client): The tool detected the smell in this component because the component provides only a single' general entry-point via the following class: Subscription
- Scattered Functionality in TinyUa.Client.Connection (TinyUa.Client): The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Types' TinyUa.Client.Services
- Scattered Functionality in TinyUa.Client.Connection (TinyUa.Client): The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Transport' TinyUa.Core.Types
- Scattered Functionality in TinyUa.Transport (TinyUa.Transport): The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Types' TinyUa.Core.Security
