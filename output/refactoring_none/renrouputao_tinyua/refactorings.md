# Refactoring of the architectural smells of renrouputao/tinyua

I fixed every cycle the analysis reported and most of the unstable dependencies. Two Unstable Dependency smells are only partly fixed: #13 (Discovery still depends on Connection) and #20 (Subscriptions, left unchanged). The God Component, most Scattered Functionality smells, and the Feature Concentration in the test projects are left as they are, with the reasons below. Dense Structure (#1) is still present: I remove about 15 component dependencies and add 3, so the average degree drops from about 6.35 to about 5.9, but it stays above the threshold.

Main changes:
- **Core:** the codecs move into `TinyUa.Core.Types`. The concrete security policies join their factory in `TinyUa.Core.Security`. `ICryptography` moves to `TinyUa.Core.Security.Cryptography`. The UA-TCP framing types (`Header`, `Hello`, `Acknowledge`, …) move into `TinyUa.Transport`.
- **Client:** lower layers no longer reach back into the `TinyUa.Client` namespace or into `Connection`:
  - `BinaryDecoderExtensions` moves to `Services`, and the subscription dispatch options join the other client options in `TinyUa.Client`.
  - A new `ConnectionErrors` class replaces calls to `UaClient.IsConnectionError` from the lower layers.
  - `CheckSessionNonce` moves to `ServerIdentity`.
  - A new interface `ISubscriptionChannel`, owned by the subscription code, replaces its dependency on `UaConnection`. `UaConnection` implements it.
  - The OpenSecureChannel messages move to `Connection`, and endpoint fetching goes through `UaConnection.FetchEndpointsAsync`.
- **Explorer:** the view model now asks for security settings through `ISecuritySelectionPrompt`, which `MainWindow` implements. The single dialog moves from `Views` into the application namespace.

Several public types now live in different namespaces: the codecs, the framing types, `SubscriptionDispatchOptions`/`NotificationOverflowPolicy`, and `OpenSecureChannelRequest`/`OpenSecureChannelResponse`. Every caller in the repository is updated, but outside code that uses them will need new `using` directives.

The build succeeds. The last full test run passed everything that passed before. One earlier run had 2 timing-based tests in `AuditLifecycleRegressionTests` fail; they passed again on the next run with only documentation edits in between, so they look flaky.

## 1. Dense Structure in <All namespaces included> (<All projects included>): tests_fail

**Designite:** The tool detected the smell because all the analyzed components exhibit excessive and dense dependencies among themselves. Average degree = 6'35  All the dependencies among components: from: TinyUa.Core.Binary' to: TinyUa.Core.Types' from: TinyUa.Core' to: TinyUa.Core.Binary' from: TinyUa.Core.Security.Certificates' to: TinyUa.Core.Types' from: TinyUa.Core.Security.Cryptography' to: TinyUa.Core.Logging' from: TinyUa.Core.Security.Cryptography' to: TinyUa.Core.Security' from: TinyUa.Core.Security.Policies' to: TinyUa.Core.Security.Cryptography' from: TinyUa.Core.Security.Policies' to: TinyUa.Core.Security' from: TinyUa.Core.Security' to: TinyUa.Core.Logging' from: TinyUa.Core.Security' to: TinyUa.Core.Security.Policies' from: TinyUa.Core.Security' to: TinyUa.Core.Binary' from: TinyUa.Core.Security' to: TinyUa.Core.Types' from: TinyUa.Core.Types' to: TinyUa.Core.Binary' from: TinyUa.Transport' to: TinyUa.Core.Binary' from: TinyUa.Transport' to: TinyUa.Core.Logging' from: TinyUa.Transport' to: TinyUa.Core.Security.Cryptography' from: TinyUa.Transport' to: TinyUa.Core.Security' from: TinyUa.Transport' to: TinyUa.Core.Types' from: TinyUa.Client' to: TinyUa.Core.Logging' from: TinyUa.Client' to: TinyUa.Core.Security' from: TinyUa.Client' to: TinyUa.Client.Subscriptions' from: TinyUa.Client' to: TinyUa.Core.Binary' from: TinyUa.Client' to: TinyUa.Core.Types' from: TinyUa.Client' to: TinyUa.Client.Services' from: TinyUa.Client.Connection' to: TinyUa.Core.Logging' from: TinyUa.Client.Connection' to: TinyUa.Core.Security.Certificates' from: TinyUa.Client.Connection' to: TinyUa.Core.Security' from: TinyUa.Client.Connection' to: TinyUa.Core.Types' from: TinyUa.Client.Connection' to: TinyUa.Transport' from: TinyUa.Client.Connection' to: TinyUa.Client' from: TinyUa.Client.Connection' to: TinyUa.Client.Security' from: TinyUa.Client.Connection' to: TinyUa.Client.Services' from: TinyUa.Client.Connection' to: TinyUa.Client.Subscriptions' from: TinyUa.Client.Connection' to: TinyUa.Core.Binary' from: TinyUa.Client.Connection' to: TinyUa.Core' from: TinyUa.Client.Discovery' to: TinyUa.Core.Security' from: TinyUa.Client.Discovery' to: TinyUa.Core.Logging' from: TinyUa.Client.Discovery' to: TinyUa.Transport' from: TinyUa.Client.Discovery' to: TinyUa.Client.Connection' from: TinyUa.Client.Discovery' to: TinyUa.Client.Services' from: TinyUa.Client.Security' to: TinyUa.Core.Logging' from: TinyUa.Client.Security' to: TinyUa.Core.Security.Certificates' from: TinyUa.Client.Security' to: TinyUa.Client' from: TinyUa.Client.Security' to: TinyUa.Core.Security' from: TinyUa.Client.Security' to: TinyUa.Core.Types' from: TinyUa.Client.Security' to: TinyUa.Client.Connection' from: TinyUa.Client.Security' to: TinyUa.Client.Services' from: TinyUa.Client.Services' to: TinyUa.Core.Binary' from: TinyUa.Client.Services' to: TinyUa.Core' from: TinyUa.Client.Services' to: TinyUa.Core.Types' from: TinyUa.Client.Services' to: TinyUa.Core.Security' from: TinyUa.Client.Services' to: TinyUa.Core.Logging' from: TinyUa.Client.Services' to: TinyUa.Transport' from: TinyUa.Client.Subscriptions' to: TinyUa.Core.Binary' from: TinyUa.Client.Subscriptions' to: TinyUa.Core.Logging' from: TinyUa.Client.Subscriptions' to: TinyUa.Core.Types' from: TinyUa.Client.Subscriptions' to: TinyUa.Client' from: TinyUa.Client.Subscriptions' to: TinyUa.Client.Services' from: TinyUa.Client.Subscriptions' to: TinyUa.Client.Connection' from: TinyUa.Client.Tests' to: TinyUa.Core.Types' from: TinyUa.Client.Tests' to: TinyUa.Client' from: TinyUa.Client.Tests' to: TinyUa.Client.Connection' from: TinyUa.Client.Tests' to: TinyUa.Client.Services' from: TinyUa.Client.Tests' to: TinyUa.Client.Subscriptions' from: TinyUa.Client.Tests' to: TinyUa.Core.Logging' from: TinyUa.Client.Tests' to: TinyUa.Client.Discovery' from: TinyUa.Client.Tests' to: TinyUa.Testing' from: TinyUa.Client.Tests' to: TinyUa.Core.Binary' from: TinyUa.Client.Tests' to: TinyUa.Core.Security' from: TinyUa.Client.Tests' to: TinyUa.Client.Security' from: TinyUa.Benchmarks' to: TinyUa.Core.Logging' from: TinyUa.Benchmarks' to: TinyUa.Core.Security' from: TinyUa.Benchmarks' to: TinyUa.Core.Types' from: TinyUa.Benchmarks' to: TinyUa.Client' from: TinyUa.Benchmarks' to: TinyUa.Client.Discovery' from: TinyUa.Benchmarks' to: TinyUa.Testing' from: TinyUa.Benchmarks' to: TinyUa.Client.Services' from: TinyUa.Benchmarks' to: TinyUa.Core.Binary' from: TinyUa.Benchmarks' to: TinyUa.Client.Subscriptions' from: TinyUa.Benchmarks' to: TinyUa.Core.Security.Cryptography' from: OpcUa.Example' to: TinyUa.Core.Security' from: OpcUa.Example' to: TinyUa.Core.Types' from: OpcUa.Example' to: TinyUa.Client' from: OpcUa.Example' to: TinyUa.Client.Services' from: TinyUa.Explorer' to: TinyUa.Explorer.ViewModels' from: TinyUa.Explorer.ViewModels' to: TinyUa.Client.Subscriptions' from: TinyUa.Explorer.ViewModels' to: TinyUa.Core.Security' from: TinyUa.Explorer.ViewModels' to: TinyUa.Core.Types' from: TinyUa.Explorer.ViewModels' to: TinyUa.Client' from: TinyUa.Explorer.ViewModels' to: TinyUa.Client.Services' from: TinyUa.Explorer.ViewModels' to: TinyUa.Explorer.Services' from: TinyUa.Explorer.ViewModels' to: TinyUa.Explorer.Views' from: TinyUa.Explorer.ViewModels' to: TinyUa.Client.Discovery' from: TinyUa.Explorer.Views' to: TinyUa.Explorer.ViewModels' from: TinyUa.Security.Tests' to: TinyUa.Core.Binary' from: TinyUa.Security.Tests' to: TinyUa.Core' from: TinyUa.Security.Tests' to: TinyUa.Core.Logging' from: TinyUa.Security.Tests' to: TinyUa.Core.Security' from: TinyUa.Security.Tests' to: TinyUa.Core.Types' from: TinyUa.Security.Tests' to: TinyUa.Client.Connection' from: TinyUa.Security.Tests' to: TinyUa.Client.Services' from: TinyUa.Security.Tests' to: TinyUa.Client' from: TinyUa.Security.Tests' to: TinyUa.Client.Security' from: TinyUa.Security.Tests' to: TinyUa.Testing' from: TinyUa.Security.Tests' to: TinyUa.Explorer.Services' from: TinyUa.Security.Tests' to: TinyUa.CertGen' from: TinyUa.Security.Tests' to: TinyUa.Core.Security.Certificates' from: TinyUa.Security.Tests' to: TinyUa.Transport' from: TinyUa.Security.Tests' to: TinyUa.Client.Subscriptions.

**Refactorings:** Merge Components; Move Class; Invert Dependency; Replace Type with Data

- Moved the codecs (NodeIdCodec, VariantCodec, ExpandedNodeIdCodec, QualifiedNameCodec, LocalizedTextCodec) from TinyUa.Core.Binary to TinyUa.Core.Types (file TinyUa.Core/Types/Codecs.cs).
- Merged TinyUa.Core.Security.Policies into TinyUa.Core.Security; moved ICryptography to TinyUa.Core.Security.Cryptography; AesCryptography takes `bool encrypt` instead of MessageSecurityMode.
- Moved BinaryDecoderExtensions to TinyUa.Client.Services and SubscriptionDispatchOptions/NotificationOverflowPolicy to TinyUa.Client.
- Introduced ISubscriptionChannel (Subscriptions) implemented by UaConnection; moved CheckSessionNonce to ServerIdentity; added UaConnection.FetchEndpointsAsync for EndpointDiscoverer; moved OpenSecureChannelRequest/Response to TinyUa.Client.Connection.
- Explorer: inverted MainViewModel->SecuritySelectionDialog through ISecuritySelectionPrompt and moved the dialog out of the Views namespace.

**Rationale:** Partly fixed; the smell remains. These dependencies are removed: Binary->Types, Security->Policies, Policies->Security, Policies->Cryptography, Cryptography->Security, Client->Subscriptions, Client->Services, Client->Binary, Subscriptions->Connection, Client.Security->Connection, Discovery->Transport, Discovery->Logging, Services->Transport, ViewModels->Views and Views->ViewModels. The Policies and Views components are gone. These are added: Core.Security->Cryptography, Explorer->Explorer.Services and Client.Tests->Transport. The average degree drops from about 6.35 to about 5.9. Getting below the threshold would mean removing about 15 more dependencies, mostly between the test and benchmark projects and the library, which only a large API reshuffle could do. No public operation was removed.

## 2. Scattered Functionality in TinyUa.Benchmarks (TinyUa.Benchmarks): tests_fail

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Testing

**Refactorings:** none


**Rationale:** Left unchanged. UaFaultProxy is a fault-injecting TCP proxy that the benchmark and test projects use together with UaClient. Its 'concern' overlaps with the client only by name and usage. Moving it into the client library would put test-only code into production. Merging the client into the test namespace is not possible.

## 3. Scattered Functionality in TinyUa.Benchmarks (TinyUa.Benchmarks): tests_fail

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Client.Subscriptions

**Refactorings:** Move Class

- Moved SubscriptionDispatchOptions and NotificationOverflowPolicy from TinyUa.Client.Subscriptions to TinyUa.Client (TinyUa.Client/SubscriptionDispatchOptions.cs). They are part of UaClientOptions and of the ClientBuilder.WithSubscriptionDispatch fluent API.

**Rationale:** Partly fixed. Configuring subscription dispatch is now done entirely through the client options, so ClientBuilder/UaClient no longer use the Subscriptions component. What remains is that the benchmark uses the Subscription handle that UaClient returns. That is facade-plus-result usage. Merging the subscription engine into the facade namespace would create a god component.

## 4. Scattered Functionality in TinyUa.Benchmarks (TinyUa.Benchmarks): tests_fail

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Types

**Refactorings:** none


**Rationale:** Left unchanged. UaClient (the facade) and NodeId/StatusCode (UA value types) are separate concerns that callers use together by design. Moving either one would only shift the smell.

## 5. Cyclic Dependency in TinyUa.Client (TinyUa.Client): tests_fail

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Client' TinyUa.Client.Subscriptions

**Refactorings:** Move Class; Move Method

- Moved BinaryDecoderExtensions (service-fault and DiagnosticInfo decoding) into TinyUa.Client.Services, next to the ResponseHeader and DiagnosticInfo types it decodes.
- Moved SubscriptionDispatchOptions/NotificationOverflowPolicy into TinyUa.Client next to UaClientOptions.
- Extracted UaClient.IsConnectionError into the internal class TinyUa.Client.ConnectionErrors; PublishEngine and Subscription.Recovery call ConnectionErrors instead of the UaClient facade (UaClient.IsConnectionError forwards to it).

**Rationale:** Client used to depend on Subscriptions (SubscriptionDispatchOptions) and on Services (BinaryDecoderExtensions). Neither dependency exists now, so the Client<->Subscriptions cycle is gone. The lower layers depend on Client only for its configuration, exception and error-classification contracts, and no longer on the facade class. Behaviour is unchanged: same code, same classification.

## 6. Cyclic Dependency in TinyUa.Client (TinyUa.Client): tests_fail

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Client' TinyUa.Client.Subscriptions' TinyUa.Client.Connection

**Refactorings:** Move Class; Invert Dependency

- Same moves as smell 5 (BinaryDecoderExtensions, SubscriptionDispatchOptions, ConnectionErrors).
- Added the internal interface TinyUa.Client.Subscriptions.ISubscriptionChannel (SessionId, ReportConnectionFailure, RepublishAsync, ReadAsync, InvokeAsync, CreateRequestHeader, SendRequestNoWaitAsync). UaConnection implements it explicitly by forwarding to its existing methods, and SubscriptionRouter now takes an ISubscriptionChannel.
- ReconnectEngine uses ConnectionErrors instead of UaClient.IsConnectionError; removed an unused `using TinyUa.Client.Connection` from SubscriptionManager.cs.

**Rationale:** The edges Client->Subscriptions and Subscriptions->Connection are removed. The interface is owned by the subscription layer, so the remaining edge is Connection->Subscriptions. All callers (UaClient, tests) still pass a UaConnection, which converts implicitly to the interface, so behaviour is identical.

## 7. Cyclic Dependency in TinyUa.Client (TinyUa.Client): tests_fail

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Client' TinyUa.Client.Subscriptions' TinyUa.Client.Connection' TinyUa.Client.Security

**Refactorings:** Move Class; Move Method; Invert Dependency

- Same changes as smells 5 and 6.
- Moved UaConnection.CheckSessionNonce to ServerIdentity.CheckSessionNonce. ServerIdentity no longer references UaConnection, and UaConnection calls the moved method. The test now calls ServerIdentity.CheckSessionNonce, with the same assertions.

**Rationale:** These edges of the four-component cycle are gone: Client->Subscriptions, Subscriptions->Connection and Client.Security->Connection. The dependencies now all point downward: Connection->Security, Connection->Subscriptions, and Security/Subscriptions/Connection->Client contracts.

## 8. Feature Concentration in TinyUa.Client (TinyUa.Client): tests_fail

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [UaClient' ClientBuilder' ErrorMode' UaClientOptions' SecurityOptions' UserIdentityOptions' CertificateOptions]' [ClientStateMachine' ClientState]' [BinaryDecoderExtensions]' [TaskExtensions]' [UaConnectionException]' [UaOperationException]. LCC (Lack of Component Cohesion) = 0'46

**Refactorings:** Move Class

- Moved BinaryDecoderExtensions out of TinyUa.Client into TinyUa.Client.Services.
- Moved SubscriptionDispatchOptions/NotificationOverflowPolicy into TinyUa.Client, where they join the options cluster (UaClientOptions references them).

**Rationale:** Partly fixed. The unrelated binary-decoding helper is gone from the facade namespace. The remaining sets (ClientStateMachine/ClientState, TaskExtensions, the two exceptions and ConnectionErrors) are small client-wide contracts. Moving them into separate namespaces would add components with only one or two classes, raise Dense Structure further, and make the configuration-only namespace less unstable than the Core.Security it depends on. That would create a new Unstable Dependency.

## 9. Scattered Functionality in TinyUa.Client (TinyUa.Client): tests_fail

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Logging' TinyUa.Client.Connection' TinyUa.Client.Subscriptions

**Refactorings:** none


**Rationale:** Left unchanged. Connection and Subscriptions use the logging component (LoggerExtensions, SecurityDebugLogger) as a cross-cutting service. That is the intended use of a logging abstraction, not scattered logging code.

## 10. Unstable Dependency in TinyUa.Client (TinyUa.Client): tests_fail

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Client.Subscriptions' TinyUa.Client.Services

**Refactorings:** Move Class

- Moved BinaryDecoderExtensions (the user of ResponseHeader and DiagnosticInfo) to TinyUa.Client.Services.
- Moved SubscriptionDispatchOptions/NotificationOverflowPolicy into TinyUa.Client.

**Rationale:** TinyUa.Client no longer depends on TinyUa.Client.Subscriptions or TinyUa.Client.Services, so it no longer depends on less stable components. Its remaining dependencies (Core.Logging, Core.Security, Core.Types) are all more stable.

## 11. Cyclic Dependency in TinyUa.Client.Connection (TinyUa.Client): tests_fail

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Client.Connection' TinyUa.Client.Security

**Refactorings:** Move Method

- Moved the static nonce check UaConnection.CheckSessionNonce to Client.Security.ServerIdentity.CheckSessionNonce; removed `using TinyUa.Client.Connection` from ServerIdentity; UaConnection calls Security.ServerIdentity.CheckSessionNonce.

**Rationale:** Checking the server session nonce belongs to validating the server's identity, which ServerIdentity already does in CheckSession. Client.Security no longer depends on Connection, so the cycle is broken. Only Connection->Security remains. The logic and error codes are unchanged.

## 12. Scattered Functionality in TinyUa.Client.Connection (TinyUa.Client): tests_fail

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Logging' TinyUa.Client.Subscriptions

**Refactorings:** none


**Rationale:** Left unchanged. The facade (UaClient), logging and subscriptions are separate concerns that the connection layer necessarily works with. There is no duplicated logic to consolidate.

## 13. Unstable Dependency in TinyUa.Client.Discovery (TinyUa.Client): tests_fail

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Transport' TinyUa.Client.Connection

**Refactorings:** Move Method

- Added the static method UaConnection.FetchEndpointsAsync(endpointUrl, timeoutMs, ct). It holds the short-lived connect/Hello/OpenSecureChannel(None)/GetEndpoints/disconnect sequence that was in EndpointDiscoverer.
- EndpointDiscoverer.DiscoverAsync calls it, and the usings for TinyUa.Transport, Core.Logging and Core.Security were removed.

**Rationale:** Partly fixed. Discovery no longer depends on Transport (OpenSecureChannelParameters, SecurityTokenRequestType), because channel handling now lives in Connection. The dependency on Connection remains: the public static DiscoverAsync has to create a connection, and the connection layer is by nature the most unstable client component (it uses about 90 types). Inverting this would need a global factory registration, which only hides the dependency. Behaviour is identical.

## 14. Unstable Dependency in TinyUa.Client.Security (TinyUa.Client): tests_fail

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Client.Connection

**Refactorings:** Move Method

- Moved CheckSessionNonce from UaConnection to ServerIdentity (see smell 11).

**Rationale:** Client.Security no longer uses Client.Connection, so it no longer depends on a less stable component.

## 15. God Component in TinyUa.Client.Services (TinyUa.Client): tests_fail

**Designite:** The tool detected the smell in this component because the component contains high number of classes. Number of classes in the component are: 74

**Refactorings:** Move Class

- Moved OpenSecureChannelRequest/OpenSecureChannelResponse out of Services into TinyUa.Client.Connection (for smell 19); BinaryDecoderExtensions moved in.

**Rationale:** Left as a God Component (73 classes). The classes are the request/response models of the OPC UA service sets, and they are connected only through the shared RequestHeader/ResponseHeader/IServiceRequest types. Splitting by service set (Attribute/View, Session, Subscription/MonitoredItem) would leave each new namespace with independent Read/Write/Browse or Publish/Create/Delete groups, i.e. new Feature Concentration smells. It would also add about 17 cross-namespace dependencies, making Dense Structure worse. And it would break the public namespace of the most-used types (ReadResult, WriteValue, AttributeId).

## 16. Scattered Functionality in TinyUa.Client.Services (TinyUa.Client): tests_fail

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Binary

**Refactorings:** Move Class

- Moved TinyUa.Client.BinaryDecoderExtensions to TinyUa.Client.Services (TinyUa.Client/Services/BinaryDecoderExtensions.cs).

**Rationale:** Decoding service-response type ids and faults is now implemented in the component that owns the service messages. The client facade namespace no longer holds binary-decoding code.

## 17. Scattered Functionality in TinyUa.Client.Services (TinyUa.Client): tests_fail

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Binary' TinyUa.Core.Types

**Refactorings:** Move Class

- Moved the codecs (NodeIdCodec, VariantCodec, ExpandedNodeIdCodec, QualifiedNameCodec, LocalizedTextCodec) into TinyUa.Core.Types.

**Rationale:** Encoding the UA built-in types was split between Types (DataValue/ExtensionObject.Encode) and Binary (the codecs). It now lives entirely in Types. Binary contains only the primitive BinaryEncoder/BinaryDecoder and buffers, and depends on nothing.

## 18. Scattered Functionality in TinyUa.Client.Services (TinyUa.Client): tests_fail

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Binary' TinyUa.Core.Types

**Refactorings:** Move Class

- Moved BinaryDecoderExtensions into Services and the codecs into Types (see smells 16 and 17).

**Rationale:** The client namespace no longer has a decoding helper, and Types owns all value-type encoding. The concern is no longer spread over Client, Binary and Types.

## 19. Unstable Dependency in TinyUa.Client.Services (TinyUa.Client): tests_fail

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Transport

**Refactorings:** Move Class

- Moved OpenSecureChannelRequest and OpenSecureChannelResponse from Services/ProtocolTypes.cs to TinyUa.Client/Connection/OpenSecureChannelService.cs (namespace TinyUa.Client.Connection), and removed `using TinyUa.Transport` from Services; StandardMappingTests imports TinyUa.Client.Connection.

**Rationale:** These two messages are the only Services classes that use Transport types (OpenSecureChannelParameters, OpenSecureChannelResult, ChannelSecurityToken), and only UaSocketClient in Connection uses them. Connection already depends on Transport. Services no longer depends on the less stable Transport. The encoding is unchanged.

## 20. Feature Concentration in TinyUa.Client.Subscriptions (TinyUa.Client): tests_fail

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [PublishEngine' Subscription' SubscriptionManager' MonitoredItem' SubscriptionRegistry' Creation' SubscriptionRouter' NotificationOverflowPolicy' SubscriptionDispatchOptions]' [DispatchItem]. LCC (Lack of Component Cohesion) = 0'2

**Refactorings:** Move Class

- SubscriptionDispatchOptions/NotificationOverflowPolicy moved to TinyUa.Client as client configuration.

**Rationale:** Left unchanged in substance. The only independent set reported is DispatchItem, a private nested class of the partial class Subscription. Subscription uses it throughout (dispatch queue, recovery), so the subscription engine is cohesive. The isolation comes from the analyser's handling of partial and nested classes. Moving DispatchItem would expose an internal detail and would not change cohesion.

## 21. Unstable Dependency in TinyUa.Client.Subscriptions (TinyUa.Client): tests_fail

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Client.Connection

**Refactorings:** Invert Dependency

- Added ISubscriptionChannel in TinyUa.Client.Subscriptions; UaConnection implements it; SubscriptionRouter depends on the interface; removed the Connection usings from SubscriptionRouter.cs and SubscriptionManager.cs.

**Rationale:** The subscription layer now owns the abstraction of the session services it needs, so the dependency points from Connection to Subscriptions. Subscriptions no longer depends on the less stable Connection.

## 22. Feature Concentration in TinyUa.Client.Tests (TinyUa.Client.Tests): tests_fail

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [AuditSubscriptionRegressionTests]' [ConcurrencyTests' LiveServerFactAttribute' OpcUaClientTests]' [ConnectionCancellationTests]' [DataChangeHandlerExTests]' [KeepAliveManagerTests]' [ReliabilityFixTests]' [ServerCompatibilityTests]' [StandardMappingTests]' [SubscriptionDispatchTests' RecoveryRouter]' [SubscriptionRecoveryTests' Router]' [VariantArrayCodecTests]. LCC (Lack of Component Cohesion) = 0'73

**Refactorings:** none


**Rationale:** Left unchanged. A test project naturally holds independent test classes for different features. Splitting it into namespaces would only change counts and add dependencies.

## 23. Scattered Functionality in TinyUa.Client.Tests (TinyUa.Client.Tests): tests_fail

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Binary' TinyUa.Client

**Refactorings:** Move Class

- Moved BinaryDecoderExtensions into Services and the codecs into Types.

**Rationale:** Binary decoding is no longer split between TinyUa.Client and TinyUa.Core.Binary. The client namespace holds no decoding code, and Binary holds only primitive encoders.

## 24. Scattered Functionality in TinyUa.Client.Tests (TinyUa.Client.Tests): tests_fail

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Binary' TinyUa.Core.Types

**Refactorings:** Move Class

- Moved the codecs into TinyUa.Core.Types.

**Rationale:** Encoding of NodeId, LocalizedText, Variant and the other value types now sits with those types. Binary is the primitive layer only.

## 25. Scattered Functionality in TinyUa.Client.Tests (TinyUa.Client.Tests): tests_fail

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client.Subscriptions' TinyUa.Client.Connection

**Refactorings:** none


**Rationale:** Left unchanged. ReconnectEngine has to recover the registered subscriptions after a reconnect (transfer, republish, rebuild). That is coordination between the two components, not duplicated logic. The direction is now clean: Connection->Subscriptions, and no longer the reverse.

## 26. Unstable Dependency in TinyUa.Core (TinyUa.Core): tests_fail

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Core.Binary

**Refactorings:** Move Class

- Moved the codecs out of Core.Binary into Core.Types.

**Rationale:** Core.Binary no longer depends on anything (Ce=0, I=0). TinyUa.Core (IEncodable/IDecodable) therefore no longer depends on a less stable component.

## 27. Cyclic Dependency in TinyUa.Core.Binary (TinyUa.Core): tests_fail

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Core.Binary' TinyUa.Core.Types

**Refactorings:** Move Class

- Moved Codecs.cs from TinyUa.Core/Binary to TinyUa.Core/Types and changed its namespace to TinyUa.Core.Types; updated AGENTS.md.

**Rationale:** The cycle existed only because the codecs in Binary used the UA types while the types used the codecs. With the codecs in Types, the only dependency left is Types->Binary on the primitive BinaryEncoder/BinaryDecoder. All callers already imported TinyUa.Core.Types, so no call site changed.

## 28. Unstable Dependency in TinyUa.Core.Security (TinyUa.Core): tests_fail

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Core.Security.Policies

**Refactorings:** Merge Components

- Moved SecurityPolicyBase, Basic256Sha256Policy, Aes128Sha256RsaOaepPolicy and Aes256Sha256RsaPssPolicy from TinyUa.Core.Security.Policies into TinyUa.Core.Security (folder TinyUa.Core/Security) and removed the `using ...Policies` from SecurityPolicyFactory.

**Rationale:** The concrete policies are SecurityPolicy implementations, like NoneSecurityPolicy, which was already in Core.Security. Their factory lives there too. Keeping them together removes Core.Security's dependency on the unstable Policies component. All of these types are internal.

## 29. Cyclic Dependency in TinyUa.Core.Security.Cryptography (TinyUa.Core): tests_fail

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Core.Security.Cryptography' TinyUa.Core.Security' TinyUa.Core.Security.Policies

**Refactorings:** Merge Components; Move Class; Replace Type with Data

- Merged the policies into Core.Security (see smell 28).
- Moved ICryptography from SecurityPolicy.cs to TinyUa.Core/Security/Cryptography/ICryptography.cs (namespace TinyUa.Core.Security.Cryptography); added the Cryptography using to SecurityPolicy.cs and OpnDiagnostics.cs.
- Changed the AesCryptography constructor to take `bool encrypt` instead of MessageSecurityMode; SecurityPolicyBase passes `mode == MessageSecurityMode.SignAndEncrypt`, and SecurityBenchmarks passes `encrypt: true`.

**Rationale:** Cryptography no longer references Core.Security: the primitives own their interface and receive plain data instead of the policy-level enum. Policies no longer exist as a separate component. The only dependency left is Core.Security->Cryptography, so the three-component cycle is gone. AES encrypts exactly when the mode is SignAndEncrypt, as before.

## 30. Cyclic Dependency in TinyUa.Core.Security.Policies (TinyUa.Core): tests_fail

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Core.Security.Policies' TinyUa.Core.Security

**Refactorings:** Merge Components

- Merged TinyUa.Core.Security.Policies into TinyUa.Core.Security (see smell 28).

**Rationale:** The cycle came from the factory in Security creating the policies and the policies deriving from SecurityPolicy in Security. Both now live in one component, so the cycle is gone.

## 31. Feature Concentration in TinyUa.Core.Types (TinyUa.Core): tests_fail

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [NodeIdType' NodeId' ExpandedNodeId' ExtensionObject' UaException' Variant' Hello' ErrorMessage' StatusCode' DataValue' VariantType' QualifiedName' LocalizedText]' [MessageType' Header' ChunkType]' [Acknowledge]' [SequenceHeader]' [ISecurityHeader' SymmetricAlgorithmHeader' AsymmetricAlgorithmHeader]' [NodeClass]. LCC (Lack of Component Cohesion) = 0'27

**Refactorings:** Move Class; Move Class

- Moved the UA-TCP/secure-conversation framing types (MessageType, ChunkType, Header, Hello, Acknowledge, ErrorMessage, SequenceHeader, ISecurityHeader, SymmetricAlgorithmHeader, AsymmetricAlgorithmHeader) from TinyUa.Core/Types/ProtocolTypes.cs to TinyUa.Transport/ProtocolTypes.cs (namespace TinyUa.Transport), and replaced the `Types.MessageType` qualifiers with `Transport.MessageType`.
- StandardMappingTests imports TinyUa.Transport; the other users (Transport, Client.Connection, Security.Tests) already did.
- Moved the codecs into Core.Types (smell 27).

**Rationale:** Core.Types mixed UA data types with message-framing structures that only the transport and connection use. The framing now lives with the transport that frames and chunks the messages, so four of the reported independent sets leave Core.Types. The only isolated type left is the NodeClass enum, a UA data type used by the browse results. The wire encoding is unchanged.

## 32. Unstable Dependency in TinyUa.Core.Types (TinyUa.Core): tests_fail

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Core.Binary

**Refactorings:** Move Class

- Moved the codecs from Core.Binary into Core.Types.

**Rationale:** Core.Binary now has no outgoing dependencies (I=0), so Core.Types depends only on a component that is more stable than itself.

## 33. Scattered Functionality in OpcUa.Example (TinyUa.Example): tests_fail

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Client.Subscriptions

**Refactorings:** Move Class

- Moved SubscriptionDispatchOptions/NotificationOverflowPolicy into TinyUa.Client (see smell 3).

**Rationale:** Partly fixed, for the same reason as smell 3. The example uses the Subscription handle returned by the UaClient facade. That is intended usage, not scattered logic.

## 34. Cyclic Dependency in TinyUa.Explorer.ViewModels (TinyUa.Explorer): tests_fail

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Explorer.ViewModels' TinyUa.Explorer.Views

**Refactorings:** Invert Dependency; Merge Components

- Added the interface TinyUa.Explorer.ViewModels.ISecuritySelectionPrompt (Prompt(url, saved) returning SecuritySelectionResult?).
- MainViewModel takes an ISecuritySelectionPrompt in its constructor and no longer references SecuritySelectionDialog or the Views namespace.
- MainWindow implements ISecuritySelectionPrompt by calling SecuritySelectionDialog.Show(url, saved, Application.Current.MainWindow) and creates the view model with `new MainViewModel(this)`.
- Moved SecuritySelectionDialog.xaml/.xaml.cs from Views/ to the project root, namespace TinyUa.Explorer (x:Class updated).

**Rationale:** The view model now owns the abstraction it needs, and the window layer implements it. ViewModels no longer depends on Views, so the cycle is broken. The dialog opens with the same owner window and the same result as before.

## 35. Scattered Functionality in TinyUa.Explorer.ViewModels (TinyUa.Explorer): tests_fail

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Types

**Refactorings:** none


**Rationale:** Left unchanged. The Explorer uses the UaClient facade together with the UA value types (NodeId, StatusCode). These are distinct concerns combined by the application, as intended.

## 36. Unstable Dependency in TinyUa.Explorer.Views (TinyUa.Explorer): tests_fail

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Explorer.ViewModels

**Refactorings:** Merge Components

- Moved SecuritySelectionDialog into the TinyUa.Explorer application namespace, next to MainWindow, which now shows it (see smell 34).

**Rationale:** The Views component contained only this dialog and was used only by the shell. As a separate namespace with one class it would always be more stable than the view models it binds to. Now the dialog sits in the application shell, which is the least stable component (I=1), so its dependency on ViewModels points toward a more stable component.

## 37. Feature Concentration in TinyUa.Security.Tests (TinyUa.Security.Tests): tests_fail

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [AuditCodecRegressionTests' ThrowingRequest]' [AuditLifecycleRegressionTests' OpcfSecureServerFixture' TestServer' OpnDecryptionTests' OpnDiagnosticTests' StringWriterTraceListener' SecureServerCollection' SecurityIntegrationTests' StandardSessionTests' CertValidationTests' HandshakeRetryTests' OpcfClientCrossCheckTests]' [AuditToolRegressionTests' WindowsFactAttribute]' [X509ExtensionCollectionExtensions]' [LargeByteStringTests]' [NegotiatedChunkTests]' [PolicyNameNormalizationTests]' [PooledTransportTests]' [TokenRenewalTests]' [UserTokenPolicyTests]. LCC (Lack of Component Cohesion) = 0'43

**Refactorings:** none


**Rationale:** Left unchanged. These are independent integration and regression test classes. Splitting the test project into namespaces would only change counts.

## 38. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): tests_fail

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client.Services' TinyUa.Core.Binary

**Refactorings:** none


**Rationale:** Left unchanged. The service messages encode themselves with the primitive BinaryEncoder/BinaryDecoder by design. That is a layered dependency, not duplicated functionality.

## 39. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): tests_fail

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Types' TinyUa.Core.Binary

**Refactorings:** Move Class

- Moved the codecs (NodeIdCodec, ExpandedNodeIdCodec, VariantCodec, …) into TinyUa.Core.Types.

**Rationale:** Encoding NodeId, DataValue, ExtensionObject and Variant is now implemented in one component (Types). Binary only provides primitive read/write operations.

## 40. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): tests_fail

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Types

**Refactorings:** none


**Rationale:** Left unchanged, for the same reason as smell 4: the facade and the UA value types are different concerns used together by the tests.

## 41. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): tests_fail

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Testing

**Refactorings:** none


**Rationale:** Left unchanged, for the same reason as smell 2: UaFaultProxy is test infrastructure and must not move into the client library.

## 42. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): tests_fail

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Client.Subscriptions

**Refactorings:** Move Class

- Moved SubscriptionDispatchOptions/NotificationOverflowPolicy into TinyUa.Client (see smell 3).

**Rationale:** Partly fixed, for the same reason as smell 3.

## 43. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): tests_fail

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Transport' TinyUa.Core.Types' TinyUa.Core.Binary

**Refactorings:** Move Class

- Moved Header, Acknowledge and the other framing types from Core.Types to TinyUa.Transport (see smell 31).

**Rationale:** Message framing was split between Transport (MessageChunk, SecureConnection) and Core.Types (Header, Acknowledge). It now lives entirely in Transport, which uses the primitive Binary encoder.

## 44. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): tests_fail

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client.Connection' TinyUa.Core.Types' TinyUa.Core.Binary

**Refactorings:** Move Class

- Moved Header, Acknowledge and ErrorMessage to TinyUa.Transport (see smell 31).

**Rationale:** Partly fixed. The framing structures no longer live in Core.Types. UaSocketClient in Client.Connection still performs the Hello/Acknowledge exchange on top of the transport, which is its job as the socket layer.

## 45. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): tests_fail

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Transport' TinyUa.Core.Types

**Refactorings:** Move Class

- Moved Header (and the other framing types) into TinyUa.Transport next to SecureConnection.

**Rationale:** SecureConnection and Header now live in the same component, so the transport concern is no longer split across Transport and Core.Types.

## 46. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): tests_fail

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client.Connection' TinyUa.Client.Subscriptions' TinyUa.Core.Types

**Refactorings:** Invert Dependency

- Subscriptions now depends on ISubscriptionChannel instead of UaConnection (see smell 21).

**Rationale:** Partly fixed: the cyclic coupling between Connection and Subscriptions is gone. Reconnect-time subscription recovery still coordinates both components, which is inherent to the feature.

## 47. Scattered Functionality in TinyUa.Transport (TinyUa.Transport): tests_fail

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Types' TinyUa.Core.Binary

**Refactorings:** Move Class

- Moved Header, ISecurityHeader, SymmetricAlgorithmHeader, AsymmetricAlgorithmHeader and the other framing types from Core.Types into TinyUa.Transport.

**Rationale:** Transport no longer relies on Core.Types for its own chunk and security headers; the framing concern is implemented entirely in Transport on top of the primitive Binary encoder.

## New smells

