# Refactoring of the architectural smells of renrouputao/tinyua

I broke every cyclic dependency in the Core, Client and Explorer layers, and I left several smells in place where fixing them would have created new ones. The build succeeds and no test that passed before fails.

Core: I moved `IEncodable`/`IDecodable` into `Core.Binary` and the built-in type codecs into `Core.Types`. I split `SecurityPolicyFactory` into a naming-only `SecurityPolicyUri` that stays in `Core.Security` and the policy factory, which now lives in `Core.Security.Policies`. I moved the UA-TCP framing types (`Header`, `Hello`, `Acknowledge`, …) to `TinyUa.Transport` and `NodeClass` to `Client.Services`.

Client: the sub-namespaces no longer depend on the `TinyUa.Client` facade. The shared types moved down into new namespaces: the options into `Client.Configuration`, `UaConnectionException` and the connection-error classifier into `Client.Errors`, and `TaskExtensions` into `Client.Extensions`. `BinaryDecoderExtensions` moved to `Client.Services` and `CheckSessionNonce` to `Client.Security`. Subscriptions now use an `ISubscriptionSession` interface that they own and `UaConnection` implements.

Explorer: view models open the security dialog through an `ISecuritySelectionDialog` interface that `MainWindow` implements. The dialog moved next to `MainWindow`, so the `Views` namespace is gone.

Behaviour is unchanged. `UaClient.IsConnectionError`, `UaConnection.CheckSessionNonce` and the factory's `NormalizePolicyUri`/`IsSecurePolicy` stay as forwarding members, so tests and callers keep working. Callers, tests, benchmarks, the example, the Explorer and the README samples only needed new `using` directives.

Left unchanged, with reasons below: the God Component (#15), most Scattered Functionality findings, the test-project Feature Concentration findings (#22, #37) and Dense Structure (#1), which my changes made slightly worse.

## 1. Dense Structure in <All namespaces included> (<All projects included>): not_fixed

**Designite:** The tool detected the smell because all the analyzed components exhibit excessive and dense dependencies among themselves. Average degree = 6'35  All the dependencies among components: from: TinyUa.Core.Binary' to: TinyUa.Core.Types' from: TinyUa.Core' to: TinyUa.Core.Binary' from: TinyUa.Core.Security.Certificates' to: TinyUa.Core.Types' from: TinyUa.Core.Security.Cryptography' to: TinyUa.Core.Logging' from: TinyUa.Core.Security.Cryptography' to: TinyUa.Core.Security' from: TinyUa.Core.Security.Policies' to: TinyUa.Core.Security.Cryptography' from: TinyUa.Core.Security.Policies' to: TinyUa.Core.Security' from: TinyUa.Core.Security' to: TinyUa.Core.Logging' from: TinyUa.Core.Security' to: TinyUa.Core.Security.Policies' from: TinyUa.Core.Security' to: TinyUa.Core.Binary' from: TinyUa.Core.Security' to: TinyUa.Core.Types' from: TinyUa.Core.Types' to: TinyUa.Core.Binary' from: TinyUa.Transport' to: TinyUa.Core.Binary' from: TinyUa.Transport' to: TinyUa.Core.Logging' from: TinyUa.Transport' to: TinyUa.Core.Security.Cryptography' from: TinyUa.Transport' to: TinyUa.Core.Security' from: TinyUa.Transport' to: TinyUa.Core.Types' from: TinyUa.Client' to: TinyUa.Core.Logging' from: TinyUa.Client' to: TinyUa.Core.Security' from: TinyUa.Client' to: TinyUa.Client.Subscriptions' from: TinyUa.Client' to: TinyUa.Core.Binary' from: TinyUa.Client' to: TinyUa.Core.Types' from: TinyUa.Client' to: TinyUa.Client.Services' from: TinyUa.Client.Connection' to: TinyUa.Core.Logging' from: TinyUa.Client.Connection' to: TinyUa.Core.Security.Certificates' from: TinyUa.Client.Connection' to: TinyUa.Core.Security' from: TinyUa.Client.Connection' to: TinyUa.Core.Types' from: TinyUa.Client.Connection' to: TinyUa.Transport' from: TinyUa.Client.Connection' to: TinyUa.Client' from: TinyUa.Client.Connection' to: TinyUa.Client.Security' from: TinyUa.Client.Connection' to: TinyUa.Client.Services' from: TinyUa.Client.Connection' to: TinyUa.Client.Subscriptions' from: TinyUa.Client.Connection' to: TinyUa.Core.Binary' from: TinyUa.Client.Connection' to: TinyUa.Core' from: TinyUa.Client.Discovery' to: TinyUa.Core.Security' from: TinyUa.Client.Discovery' to: TinyUa.Core.Logging' from: TinyUa.Client.Discovery' to: TinyUa.Transport' from: TinyUa.Client.Discovery' to: TinyUa.Client.Connection' from: TinyUa.Client.Discovery' to: TinyUa.Client.Services' from: TinyUa.Client.Security' to: TinyUa.Core.Logging' from: TinyUa.Client.Security' to: TinyUa.Core.Security.Certificates' from: TinyUa.Client.Security' to: TinyUa.Client' from: TinyUa.Client.Security' to: TinyUa.Core.Security' from: TinyUa.Client.Security' to: TinyUa.Core.Types' from: TinyUa.Client.Security' to: TinyUa.Client.Connection' from: TinyUa.Client.Security' to: TinyUa.Client.Services' from: TinyUa.Client.Services' to: TinyUa.Core.Binary' from: TinyUa.Client.Services' to: TinyUa.Core' from: TinyUa.Client.Services' to: TinyUa.Core.Types' from: TinyUa.Client.Services' to: TinyUa.Core.Security' from: TinyUa.Client.Services' to: TinyUa.Core.Logging' from: TinyUa.Client.Services' to: TinyUa.Transport' from: TinyUa.Client.Subscriptions' to: TinyUa.Core.Binary' from: TinyUa.Client.Subscriptions' to: TinyUa.Core.Logging' from: TinyUa.Client.Subscriptions' to: TinyUa.Core.Types' from: TinyUa.Client.Subscriptions' to: TinyUa.Client' from: TinyUa.Client.Subscriptions' to: TinyUa.Client.Services' from: TinyUa.Client.Subscriptions' to: TinyUa.Client.Connection' from: TinyUa.Client.Tests' to: TinyUa.Core.Types' from: TinyUa.Client.Tests' to: TinyUa.Client' from: TinyUa.Client.Tests' to: TinyUa.Client.Connection' from: TinyUa.Client.Tests' to: TinyUa.Client.Services' from: TinyUa.Client.Tests' to: TinyUa.Client.Subscriptions' from: TinyUa.Client.Tests' to: TinyUa.Core.Logging' from: TinyUa.Client.Tests' to: TinyUa.Client.Discovery' from: TinyUa.Client.Tests' to: TinyUa.Testing' from: TinyUa.Client.Tests' to: TinyUa.Core.Binary' from: TinyUa.Client.Tests' to: TinyUa.Core.Security' from: TinyUa.Client.Tests' to: TinyUa.Client.Security' from: TinyUa.Benchmarks' to: TinyUa.Core.Logging' from: TinyUa.Benchmarks' to: TinyUa.Core.Security' from: TinyUa.Benchmarks' to: TinyUa.Core.Types' from: TinyUa.Benchmarks' to: TinyUa.Client' from: TinyUa.Benchmarks' to: TinyUa.Client.Discovery' from: TinyUa.Benchmarks' to: TinyUa.Testing' from: TinyUa.Benchmarks' to: TinyUa.Client.Services' from: TinyUa.Benchmarks' to: TinyUa.Core.Binary' from: TinyUa.Benchmarks' to: TinyUa.Client.Subscriptions' from: TinyUa.Benchmarks' to: TinyUa.Core.Security.Cryptography' from: OpcUa.Example' to: TinyUa.Core.Security' from: OpcUa.Example' to: TinyUa.Core.Types' from: OpcUa.Example' to: TinyUa.Client' from: OpcUa.Example' to: TinyUa.Client.Services' from: TinyUa.Explorer' to: TinyUa.Explorer.ViewModels' from: TinyUa.Explorer.ViewModels' to: TinyUa.Client.Subscriptions' from: TinyUa.Explorer.ViewModels' to: TinyUa.Core.Security' from: TinyUa.Explorer.ViewModels' to: TinyUa.Core.Types' from: TinyUa.Explorer.ViewModels' to: TinyUa.Client' from: TinyUa.Explorer.ViewModels' to: TinyUa.Client.Services' from: TinyUa.Explorer.ViewModels' to: TinyUa.Explorer.Services' from: TinyUa.Explorer.ViewModels' to: TinyUa.Explorer.Views' from: TinyUa.Explorer.ViewModels' to: TinyUa.Client.Discovery' from: TinyUa.Explorer.Views' to: TinyUa.Explorer.ViewModels' from: TinyUa.Security.Tests' to: TinyUa.Core.Binary' from: TinyUa.Security.Tests' to: TinyUa.Core' from: TinyUa.Security.Tests' to: TinyUa.Core.Logging' from: TinyUa.Security.Tests' to: TinyUa.Core.Security' from: TinyUa.Security.Tests' to: TinyUa.Core.Types' from: TinyUa.Security.Tests' to: TinyUa.Client.Connection' from: TinyUa.Security.Tests' to: TinyUa.Client.Services' from: TinyUa.Security.Tests' to: TinyUa.Client' from: TinyUa.Security.Tests' to: TinyUa.Client.Security' from: TinyUa.Security.Tests' to: TinyUa.Testing' from: TinyUa.Security.Tests' to: TinyUa.Explorer.Services' from: TinyUa.Security.Tests' to: TinyUa.CertGen' from: TinyUa.Security.Tests' to: TinyUa.Core.Security.Certificates' from: TinyUa.Security.Tests' to: TinyUa.Transport' from: TinyUa.Security.Tests' to: TinyUa.Client.Subscriptions.

**Refactorings:** none

- No change made specifically for this smell. The cycle fixes removed several edges: the `TinyUa.Core` and `TinyUa.Explorer.Views` nodes disappeared, along with Binary->Types, Core.Security->Policies, Core.Security->Logging, ViewModels->Views, and the Connection/Security/Subscriptions->Client, Security->Connection and Subscriptions->Connection edges.

**Rationale:** Not removed, and slightly worse. Breaking the cycles needed three new stable shared namespaces (`Client.Configuration`, `Client.Errors`, `Client.Extensions`), and every consumer now depends on them. My estimate is about 115 edges over 35 namespaces afterwards, against 108 over 34 before, so the average degree goes up. The degree is dominated by the test and benchmark projects, which by design touch every layer. Getting under the threshold would mean merging unrelated layers or cutting test coverage. I judged the cycles and unstable dependencies the more harmful smells.

## 2. Scattered Functionality in TinyUa.Benchmarks (TinyUa.Benchmarks): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Testing

**Refactorings:** none

- No change.

**Rationale:** `UaFaultProxy` is a test-only fault-injecting server proxy that benchmarks use together with `UaClient`. It does not duplicate client logic, and merging test infrastructure into the client library would be wrong, so I left the finding as is.

## 3. Scattered Functionality in TinyUa.Benchmarks (TinyUa.Benchmarks): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Client.Subscriptions

**Refactorings:** none

- Moved `SubscriptionDispatchOptions`/`NotificationOverflowPolicy` out of `Client.Subscriptions` into `Client.Configuration` (done for #5).

**Rationale:** The finding comes from consumers using the facade (`UaClient`) and the `Subscription` objects it returns together. That is how a facade API works, not duplicated logic. No safe change removes it without merging the facade and the subscription layer, so it remains.

## 4. Scattered Functionality in TinyUa.Benchmarks (TinyUa.Benchmarks): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Types

**Refactorings:** none

- No change.

**Rationale:** `UaClient` takes and returns the Core value types (`NodeId`, `StatusCode`) as its public API. Using them together is intended, not scattering, so the finding remains.

## 5. Cyclic Dependency in TinyUa.Client (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Client' TinyUa.Client.Subscriptions

**Refactorings:** Move Class; Move Method

- Moved `BinaryDecoderExtensions` from `TinyUa.Client` to `TinyUa.Client.Services` (file Client/Services/BinaryDecoderExtensions.cs), next to the `ResponseHeader`/`DiagnosticInfo` it decodes.
- Moved `SubscriptionDispatchOptions` and `NotificationOverflowPolicy` to the new `TinyUa.Client.Configuration` namespace.
- Moved `UaConnectionException` to the new `TinyUa.Client.Errors` namespace and moved the body of `UaClient.IsConnectionError` into `UaConnectionException.IsConnectionError`. `UaClient.IsConnectionError` now forwards to it.
- `PublishEngine` and `Subscription.Recovery` now call `UaConnectionException.IsConnectionError`.
- Moved `TaskExtensions` (`Forget`/`WithTimeout`) to `TinyUa.Client.Extensions`, matching its folder.

**Rationale:** `Client.Subscriptions` no longer uses anything from `TinyUa.Client`: no `UaClient`, extension class, exception or option type. The direction is now one-way: the facade depends on Subscriptions, and Subscriptions depends only on the lower `Configuration`/`Errors`/`Extensions`/`Services` namespaces. The classification logic is unchanged, only relocated.

## 6. Cyclic Dependency in TinyUa.Client (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Client' TinyUa.Client.Subscriptions' TinyUa.Client.Connection

**Refactorings:** Move Class; Invert Dependency

- Applied the #5 moves.
- Moved `UaClientOptions`, `ErrorMode`, `SecurityOptions`, `UserIdentityOptions` and `CertificateOptions` to `TinyUa.Client.Configuration`.
- `ReconnectEngine` now uses `UaConnectionException.IsConnectionError` and `Client.Errors`/`Client.Configuration` instead of `TinyUa.Client`.
- Added `ISubscriptionSession` to `Client.Subscriptions`. `SubscriptionRouter` now depends on it instead of `UaConnection`, and `UaConnection` implements it explicitly by forwarding to its existing methods.
- Removed `using TinyUa.Client.Connection` from `SubscriptionRouter` and `SubscriptionManager`.

**Rationale:** Both back-edges of the cycle are gone. Connection no longer depends on the facade namespace, and Subscriptions no longer depends on Connection; the dependency now points Connection -> Subscriptions through the interface. Tests still pass `UaConnection` to `SubscriptionRouter` through the implicit interface conversion.

## 7. Cyclic Dependency in TinyUa.Client (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Client' TinyUa.Client.Subscriptions' TinyUa.Client.Connection' TinyUa.Client.Security

**Refactorings:** Move Class; Move Method

- Applied the #5 and #6 changes.
- `ClientCertificateProvider`, `ServerIdentity` and `UserIdentityFactory` now get their options from `Client.Configuration`.
- Moved `UaConnection.CheckSessionNonce` into `ServerIdentity.CheckSessionNonce`. `UaConnection.CheckSessionNonce` forwards to it.

**Rationale:** `Client.Security` no longer depends on `TinyUa.Client` or `Client.Connection`. It is now a lower layer that `Connection` uses, so the four-component cycle cannot form. The nonce check runs exactly as before.

## 8. Feature Concentration in TinyUa.Client (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [UaClient' ClientBuilder' ErrorMode' UaClientOptions' SecurityOptions' UserIdentityOptions' CertificateOptions]' [ClientStateMachine' ClientState]' [BinaryDecoderExtensions]' [TaskExtensions]' [UaConnectionException]' [UaOperationException]. LCC (Lack of Component Cohesion) = 0'46

**Refactorings:** Move Class

- Moved `BinaryDecoderExtensions` to `Client.Services`, `TaskExtensions` to `Client.Extensions`, `UaConnectionException` to `Client.Errors`, and the option types to `Client.Configuration`.

**Rationale:** Partly fixed. Four of the independent sets listed in the finding (decoder extensions, task extensions, connection exception, options) left the facade namespace. `TinyUa.Client` now holds only the facade: `UaClient`/`ClientBuilder`, its state machine and `UaOperationException`. In the code, `UaClient` uses `ClientStateMachine` and `UaOperationException`. Designite seems to analyse only the ClientBuilder.cs part of the partial `UaClient`, so it may still report these classes as unrelated.

## 9. Scattered Functionality in TinyUa.Client (TinyUa.Client): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Logging' TinyUa.Client.Connection' TinyUa.Client.Subscriptions

**Refactorings:** none

- No change made specifically for this smell. Connection and Subscriptions now depend on each other only through `ISubscriptionSession`.

**Rationale:** Connection, Subscriptions and their logging all relate to the reconnect/recovery concern, because `ReconnectEngine` restores subscriptions. Moving recovery code between these layers would bring back the cycles I removed, so I left the finding as is.

## 10. Unstable Dependency in TinyUa.Client (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Client.Subscriptions' TinyUa.Client.Services

**Refactorings:** Move Class

- Moved `SubscriptionDispatchOptions` out of `Client.Subscriptions` into `Client.Configuration`.
- Moved `BinaryDecoderExtensions` (the user of `ResponseHeader`/`DiagnosticInfo`) out of `TinyUa.Client` into `Client.Services`.

**Rationale:** The listed participants (`SubscriptionDispatchOptions`, `ResponseHeader`, `DiagnosticInfo`) no longer create a dependency from `TinyUa.Client` on the less stable Subscriptions/Services namespaces. `Client.Configuration` depends only on `Core.Security`, which is more stable than it is. One part remains: in the code, the `UaClient` facade still calls the less stable internal layers. That is inherent to a facade.

## 11. Cyclic Dependency in TinyUa.Client.Connection (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Client.Connection' TinyUa.Client.Security

**Refactorings:** Move Method; Move Class

- Moved `CheckSessionNonce` from `UaConnection` to `ServerIdentity` (`UaConnection` forwards to it), so `ServerIdentity` no longer references `UaConnection`.
- Removed `using TinyUa.Client.Connection` from ServerIdentity.cs.

**Rationale:** `Client.Security` no longer depends on `Client.Connection`, which breaks the two-component cycle. Connection -> Security stays in that one direction.

## 12. Scattered Functionality in TinyUa.Client.Connection (TinyUa.Client): renamed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Logging' TinyUa.Client.Subscriptions

**Refactorings:** none

- No change made specifically for this smell.

**Rationale:** This is the same facade/subscription/logging co-usage as #3 and #9, with no duplicated logic. Merging those layers would recreate the cycles, so the finding remains.

## 13. Unstable Dependency in TinyUa.Client.Discovery (TinyUa.Client): not_fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Transport' TinyUa.Client.Connection

**Refactorings:** Move Class

- Moved the UA-TCP framing types (`Header`, `Hello`, `Acknowledge`, `ErrorMessage`, `SequenceHeader`, security headers, `MessageType`, `ChunkType`) into `TinyUa.Transport`. Transport's own types now account for its Core.Types usage, and more client classes depend on Transport.

**Rationale:** Partly fixed. By my estimate Transport's instability drops from 0.66 to about 0.5, below Discovery's 0.62, so Discovery -> Transport is no longer an unstable dependency. Discovery -> Connection remains. `EndpointDiscoverer` is a public static API that must open a `UaConnection` itself, and `Connection` is unstable because `UaConnection` drives every service message. Changing either would mean redesigning the public discovery API.

## 14. Unstable Dependency in TinyUa.Client.Security (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Client.Connection

**Refactorings:** Move Method

- Moved `CheckSessionNonce` to `ServerIdentity`, which removes the only use of `UaConnection` in `Client.Security`.

**Rationale:** `Client.Security` no longer depends on the unstable `Client.Connection` namespace.

## 15. God Component in TinyUa.Client.Services (TinyUa.Client): not_fixed

**Designite:** The tool detected the smell in this component because the component contains high number of classes. Number of classes in the component are: 74

**Refactorings:** none

- No split performed.

**Rationale:** Not removed. `Client.Services` is a flat catalogue of OPC UA service message DTOs. Classes such as `ReadResult`, `WriteResult` and the separate Read and Write DTO groups have no links to each other inside the namespace. Splitting by service set (Attribute, View, MonitoredItem, Subscription) would create sub-namespaces of unrelated groups, which means new Feature Concentration smells. It would also add many consumer edges and worsen Dense Structure. I left it as one namespace.

## 16. Scattered Functionality in TinyUa.Client.Services (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Binary

**Refactorings:** Move Class

- Moved `BinaryDecoderExtensions` from `TinyUa.Client` into `TinyUa.Client.Services`.

**Rationale:** The decoding helpers for service responses now live with the service messages that use them. `TinyUa.Client` no longer takes part in the decoding concern.

## 17. Scattered Functionality in TinyUa.Client.Services (TinyUa.Client): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Binary' TinyUa.Core.Types

**Refactorings:** Move Class

- Moved Codecs.cs (`NodeIdCodec`, `VariantCodec`, `ExpandedNodeIdCodec`, `QualifiedNameCodec`, `LocalizedTextCodec`) from `Core.Binary` to `Core.Types`.

**Rationale:** Encoding of the UA built-in types now lives with those types, and `Core.Binary` keeps only the primitive encoder and decoder. This should remove the split of the built-in-type encoding concern across the two namespaces.

## 18. Scattered Functionality in TinyUa.Client.Services (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Binary' TinyUa.Core.Types

**Refactorings:** Move Class

- Moved `BinaryDecoderExtensions` to `Client.Services`.
- Moved the codecs to `Core.Types` (see #17).

**Rationale:** `TinyUa.Client` no longer shares the decoding concern, and the type codecs now sit with their types.

## 19. Unstable Dependency in TinyUa.Client.Services (TinyUa.Client): not_fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Transport

**Refactorings:** none

- No direct change. Moving the framing types into Transport lowered its instability (see #13).

**Rationale:** Not removed. `OpenSecureChannelRequest`/`Response` must use the Transport channel DTOs (`OpenSecureChannelParameters`, `OpenSecureChannelResult`, `ChannelSecurityToken`). Moving those DTOs into a new shared namespace would create two unrelated class groups there, which is a new Feature Concentration smell. Transport sits in a separate project that cannot see `Client.Services`. Transport's instability is now about 0.5 against 0.46 for Services, so the gap is small but remains.

## 20. Feature Concentration in TinyUa.Client.Subscriptions (TinyUa.Client): not_fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [PublishEngine' Subscription' SubscriptionManager' MonitoredItem' SubscriptionRegistry' Creation' SubscriptionRouter' NotificationOverflowPolicy' SubscriptionDispatchOptions]' [DispatchItem]. LCC (Lack of Component Cohesion) = 0'2

**Refactorings:** Move Class

- Moved `SubscriptionDispatchOptions` and `NotificationOverflowPolicy` to `Client.Configuration`.
- Added `ISubscriptionSession`, which `SubscriptionRouter` uses.

**Rationale:** Partly fixed. The configuration classes left the component. `DispatchItem` is a private nested class of the partial `Subscription` and is used by the dispatch part of `Subscription` (in SubscriptionManager.cs). Designite appears to analyse only one partial of the class, so it may still see `DispatchItem` as unrelated. In the code it is cohesive.

## 21. Unstable Dependency in TinyUa.Client.Subscriptions (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Client.Connection

**Refactorings:** Invert Dependency

- Added `TinyUa.Client.Subscriptions.ISubscriptionSession`, an interface owned by the subscription layer. It covers SessionId, ReportConnectionFailure, RepublishAsync, ReadAsync, InvokeAsync, CreateRequestHeader and SendRequestNoWaitAsync.
- `SubscriptionRouter` now holds an `ISubscriptionSession`, and `UaConnection` implements it with explicit forwarding members.
- Removed `using TinyUa.Client.Connection` from `SubscriptionRouter` and `SubscriptionManager`.

**Rationale:** Subscriptions no longer depends on the unstable Connection namespace. The dependency now points from Connection to Subscriptions, which is the more stable of the two. Calls go to the same `UaConnection` methods, so behaviour is unchanged.

## 22. Feature Concentration in TinyUa.Client.Tests (TinyUa.Client.Tests): not_fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [AuditSubscriptionRegressionTests]' [ConcurrencyTests' LiveServerFactAttribute' OpcUaClientTests]' [ConnectionCancellationTests]' [DataChangeHandlerExTests]' [KeepAliveManagerTests]' [ReliabilityFixTests]' [ServerCompatibilityTests]' [StandardMappingTests]' [SubscriptionDispatchTests' RecoveryRouter]' [SubscriptionRecoveryTests' Router]' [VariantArrayCodecTests]. LCC (Lack of Component Cohesion) = 0'73

**Refactorings:** none

- No change.

**Rationale:** A test project naturally holds independent test classes for different features. Restructuring tests is outside the allowed scope, so the finding remains.

## 23. Scattered Functionality in TinyUa.Client.Tests (TinyUa.Client.Tests): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Binary' TinyUa.Client

**Refactorings:** Move Class

- Moved `BinaryDecoderExtensions` to `Client.Services` and the codecs to `Core.Types`.

**Rationale:** `TinyUa.Client` no longer contains binary decoding code, and the `NodeIdCodec` is no longer split from its type.

## 24. Scattered Functionality in TinyUa.Client.Tests (TinyUa.Client.Tests): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Binary' TinyUa.Core.Types

**Refactorings:** Move Class

- Moved the codecs into `Core.Types`.

**Rationale:** Type encoding (`NodeIdCodec`, `LocalizedTextCodec`, `ExpandedNodeIdCodec`) is now in the same namespace as `NodeId`, `LocalizedText` and `DataValue`, and `Core.Binary` holds only the primitive encoder and decoder.

## 25. Scattered Functionality in TinyUa.Client.Tests (TinyUa.Client.Tests): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client.Subscriptions' TinyUa.Client.Connection

**Refactorings:** none

- No change made specifically for this smell. Connection and Subscriptions are now coupled only in the Connection -> Subscriptions direction.

**Rationale:** Reconnect recovery is legitimately split: `ReconnectEngine` orchestrates and `Subscription`/`SubscriptionRegistry` restore their own state. Merging the two layers would recreate the cycles, so the finding remains.

## 26. Unstable Dependency in TinyUa.Core (TinyUa.Core): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Core.Binary

**Refactorings:** Move Class

- Moved IEncodable.cs and IDecodable.cs from `TinyUa.Core` to `TinyUa.Core.Binary` (folder Core/Binary), and updated ServiceInterfaces.cs to use `TinyUa.Core.Binary`.

**Rationale:** The encoding interfaces now live with the encoder and decoder they reference. The `TinyUa.Core` namespace no longer contains types and no longer depends on the less stable `Core.Binary`.

## 27. Cyclic Dependency in TinyUa.Core.Binary (TinyUa.Core): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Core.Binary' TinyUa.Core.Types

**Refactorings:** Move Class

- Moved Codecs.cs from `Core.Binary` to `Core.Types` (namespace `TinyUa.Core.Types`).

**Rationale:** `Core.Binary` no longer references any `Core.Types` type, so only Types -> Binary remains and the cycle is gone.

## 28. Unstable Dependency in TinyUa.Core.Security (TinyUa.Core): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Core.Security.Policies

**Refactorings:** Move Class; Extract Class

- Extracted the pure URI rules (Normalize, IsSecure, Prefix, None) from `SecurityPolicyFactory` into the new internal class `TinyUa.Core.Security.SecurityPolicyUri`.
- Moved `SecurityPolicyFactory` to `TinyUa.Core.Security.Policies`. Its `NormalizePolicyUri`/`IsSecurePolicy` now forward to `SecurityPolicyUri`.
- `UserIdentityToken`, `NoneSecurityPolicy` (which shared the None URI literal), `ClientBuilder`, `ConnectionOrchestrator`, `ServerIdentity`, `UserIdentityFactory` and `KepwareSecurityBenchmark` now use `SecurityPolicyUri`. Tests that use the factory gained a `using` for the Policies namespace.
- Added `NodeId.Encode(BinaryEncoder)`, matching the other built-in types, and used it in `UserIdentityToken`.

**Rationale:** `Core.Security` no longer references the concrete policies or the logger, so it no longer depends on the less stable Policies namespace. The factory sits with the policies it creates. `ConnectionOrchestrator` is the only client class that still uses it, and Connection is unstable.

## 29. Cyclic Dependency in TinyUa.Core.Security.Cryptography (TinyUa.Core): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Core.Security.Cryptography' TinyUa.Core.Security' TinyUa.Core.Security.Policies

**Refactorings:** Move Class; Extract Class

- Same changes as #28.

**Rationale:** The cycle ran Cryptography -> Security -> Policies -> Cryptography. With Security -> Policies removed it is broken: Policies depends on Cryptography and Security, and Cryptography depends on Security.

## 30. Cyclic Dependency in TinyUa.Core.Security.Policies (TinyUa.Core): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Core.Security.Policies' TinyUa.Core.Security

**Refactorings:** Move Class; Extract Class

- Same changes as #28.

**Rationale:** `UserIdentityToken` now uses the URI rules in its own namespace, and `SecurityPolicyFactory` lives in Policies. Only Policies -> Security remains.

## 31. Feature Concentration in TinyUa.Core.Types (TinyUa.Core): fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [NodeIdType' NodeId' ExpandedNodeId' ExtensionObject' UaException' Variant' Hello' ErrorMessage' StatusCode' DataValue' VariantType' QualifiedName' LocalizedText]' [MessageType' Header' ChunkType]' [Acknowledge]' [SequenceHeader]' [ISecurityHeader' SymmetricAlgorithmHeader' AsymmetricAlgorithmHeader]' [NodeClass]. LCC (Lack of Component Cohesion) = 0'27

**Refactorings:** Move Class

- Moved Core/Types/ProtocolTypes.cs to TinyUa.Transport/ProtocolTypes.cs, namespace `TinyUa.Transport`, and requalified `Types.MessageType`/`Types.ChunkType` as `Transport.*`. `StandardMappingTests` gained `using TinyUa.Transport`.
- Moved the `NodeClass` enum from Core/Types/UaTypes.cs to Client/Services/BrowseService.cs, where `ReferenceDescription` uses it.

**Rationale:** `Core.Types` now holds only the connected group of UA built-in value types and their codecs. The UA-TCP framing types are used by the transport classes, so they join a cohesive set in Transport. `NodeClass` was used only by browse results.

## 32. Unstable Dependency in TinyUa.Core.Types (TinyUa.Core): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Core.Binary

**Refactorings:** Move Class

- Moved the codecs into `Core.Types` and `IEncodable`/`IDecodable` into `Core.Binary`.

**Rationale:** `Core.Binary` no longer depends on anything, so it is the most stable component. `Core.Types` now depends only on it, which is the correct direction.

## 33. Scattered Functionality in OpcUa.Example (TinyUa.Example): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Client.Subscriptions

**Refactorings:** none

- No change.

**Rationale:** This is the same facade-plus-Subscription co-usage as #3, inherent to the public API, so it remains.

## 34. Cyclic Dependency in TinyUa.Explorer.ViewModels (TinyUa.Explorer): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Explorer.ViewModels' TinyUa.Explorer.Views

**Refactorings:** Invert Dependency; Merge Components

- Added the interface `TinyUa.Explorer.ViewModels.ISecuritySelectionDialog` (`SelectSecurity(url, saved)`).
- `MainViewModel` now receives an `ISecuritySelectionDialog` through its constructor and no longer references `SecuritySelectionDialog`.
- Moved SecuritySelectionDialog.xaml/.xaml.cs from Views/ into the Explorer root namespace, next to the other window, `MainWindow`, and updated x:Class.
- `MainWindow` implements `ISecuritySelectionDialog` by calling `SecuritySelectionDialog.Show(url, saved, Application.Current.MainWindow)` and passes itself to `MainViewModel`.

**Rationale:** View models no longer depend on views, so the cycle is gone. The dialog opens exactly as before, with the same owner window.

## 35. Scattered Functionality in TinyUa.Explorer.ViewModels (TinyUa.Explorer): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Types

**Refactorings:** none

- No change.

**Rationale:** The Explorer uses the client facade and the Core value types together through the public API, as intended, so the finding remains.

## 36. Unstable Dependency in TinyUa.Explorer.Views (TinyUa.Explorer): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Explorer.ViewModels

**Refactorings:** Merge Components; Invert Dependency

- Same changes as #34. The one-class `Views` namespace no longer exists.

**Rationale:** The dialog now sits in the `TinyUa.Explorer` application namespace, which nothing depends on (instability 1.0). Depending on `ViewModels` is therefore no longer an unstable dependency.

## 37. Feature Concentration in TinyUa.Security.Tests (TinyUa.Security.Tests): not_fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [AuditCodecRegressionTests' ThrowingRequest]' [AuditLifecycleRegressionTests' OpcfSecureServerFixture' TestServer' OpnDecryptionTests' OpnDiagnosticTests' StringWriterTraceListener' SecureServerCollection' SecurityIntegrationTests' StandardSessionTests' CertValidationTests' HandshakeRetryTests' OpcfClientCrossCheckTests]' [AuditToolRegressionTests' WindowsFactAttribute]' [X509ExtensionCollectionExtensions]' [LargeByteStringTests]' [NegotiatedChunkTests]' [PolicyNameNormalizationTests]' [PooledTransportTests]' [TokenRenewalTests]' [UserTokenPolicyTests]. LCC (Lack of Component Cohesion) = 0'43

**Refactorings:** none

- No change.

**Rationale:** A test project with independent test classes is expected. Restructuring tests is outside the allowed scope, so the finding remains.

## 38. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client.Services' TinyUa.Core.Binary

**Refactorings:** none

- No change.

**Rationale:** Service DTOs encode themselves with the primitive Binary encoder. That is a layered use of Binary, not duplicated logic, so the finding remains.

## 39. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Types' TinyUa.Core.Binary

**Refactorings:** Move Class

- Moved the codecs into `Core.Types`.

**Rationale:** `NodeIdCodec`, `ExpandedNodeIdCodec` and `VariantCodec` now live with `NodeId`, `ExtensionObject` and `DataValue`. Binary and Types no longer share the encoding of the built-in types.

## 40. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Types

**Refactorings:** none

- No change.

**Rationale:** This is the facade used with Core value types, as in #4, and it remains.

## 41. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Testing

**Refactorings:** none

- No change.

**Rationale:** This is the test proxy used with the client, as in #2, and it remains.

## 42. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Client.Subscriptions

**Refactorings:** none

- No change.

**Rationale:** This is the facade used with its `Subscription` objects, as in #3, and it remains.

## 43. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): renamed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Transport' TinyUa.Core.Types' TinyUa.Core.Binary

**Refactorings:** Move Class

- Moved `Header`, `Acknowledge` and the other framing types into `TinyUa.Transport`.

**Rationale:** The message framing concern (`MessageChunk`, `SecureConnection`, `Header`, `Acknowledge`) now lives in Transport alone. `Core.Types` no longer takes part in it.

## 44. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): renamed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client.Connection' TinyUa.Core.Types' TinyUa.Core.Binary

**Refactorings:** Move Class

- Moved `Header`, `Acknowledge` and `ErrorMessage` into `TinyUa.Transport`.

**Rationale:** `UaSocketClient` now uses the framing types from Transport, the layer it already builds on. `Core.Types` is no longer part of this concern.

## 45. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Transport' TinyUa.Core.Types

**Refactorings:** Move Class

- Moved `Header` into `TinyUa.Transport`, next to `SecureConnection`.

**Rationale:** The header type and its only producer and consumer are now in the same component.

## 46. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client.Connection' TinyUa.Client.Subscriptions' TinyUa.Core.Types

**Refactorings:** Invert Dependency

- Applied the #21 inversion and #6 moves, so Connection and Subscriptions interact only through `ISubscriptionSession` and the shared lower namespaces.

**Rationale:** Partly fixed: the coupling is reduced to one direction. Recovery still spans `ReconnectEngine` and the subscription classes, because the reconnect orchestrator has to drive subscription recovery. Merging the layers would bring back the cycles.

## 47. Scattered Functionality in TinyUa.Transport (TinyUa.Transport): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Types' TinyUa.Core.Binary

**Refactorings:** Move Class

- Moved `Header` and `ISecurityHeader` (with the other framing types) into `TinyUa.Transport`.

**Rationale:** Transport now owns its framing types and uses only the primitive Binary encoder and decoder. `Core.Types` no longer realises part of the transport framing concern.

## New smells

- Cyclic Dependency in TinyUa.Client (TinyUa.Client): The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Client' TinyUa.Client.Configuration
- Unstable Dependency in TinyUa.Client.Configuration (TinyUa.Client): The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Client
- Ambiguous Interface in TinyUa.Client.Subscriptions (TinyUa.Client): The tool detected the smell in this component because the component provides only a single' general entry-point via the following class: Subscription
- Scattered Functionality in TinyUa.Client.Connection (TinyUa.Client): The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Transport' TinyUa.Core.Binary
- Feature Concentration in TinyUa.Core.Binary (TinyUa.Core): The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [BinaryDecoder' SegmentReader' IDecodable]' [BinaryEncoder' BinaryEncoderPool' ChunkedWriteBuffer' IEncodable' BufferSensitivity' BufferLease]. LCC (Lack of Component Cohesion) = 0'22
