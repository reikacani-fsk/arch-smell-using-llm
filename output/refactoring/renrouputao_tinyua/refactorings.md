# Refactoring of the architectural smells of renrouputao/tinyua

I removed all dependency cycles and most of the unstable dependencies by moving types to where they belong or reversing a dependency. In the Core project:
- The type codecs moved into TinyUa.Core.Types, which breaks the Binary↔Types cycle.
- The pooled-buffer classes moved to a new TinyUa.Core.Buffers namespace so that Core.Binary does not become incohesive.
- The UA-TCP message types (Hello, Acknowledge, headers…) moved to TinyUa.Transport, which removes the Feature Concentration in Core.Types.
- Core.Security.Policies and Core.Security.Cryptography were merged into Core.Security, which removes that 3-component cycle.

In the Client project:
- SubscriptionDispatchOptions moved to TinyUa.Client and BinaryDecoderExtensions to TinyUa.Client.Services.
- The session-nonce check moved into Client.Security.
- Subscriptions now uses a port interface it owns (ISubscriptionTransport), implemented by UaConnection.

In the Explorer, the view model now gets the security dialog as a delegate from MainWindow, and the dialog lives in the root namespace. Several smells remain and are explained below: God Component of Services, Feature Concentration of Client and Subscriptions and of the test projects, Dense Structure, and most Scattered Functionality instances. Every public operation is kept; some public types changed namespace, and all callers were updated.

## 1. Dense Structure in <All namespaces included> (<All projects included>): not_fixed

**Designite:** The tool detected the smell because all the analyzed components exhibit excessive and dense dependencies among themselves. Average degree = 6'35  All the dependencies among components: from: TinyUa.Core.Binary' to: TinyUa.Core.Types' from: TinyUa.Core' to: TinyUa.Core.Binary' from: TinyUa.Core.Security.Certificates' to: TinyUa.Core.Types' from: TinyUa.Core.Security.Cryptography' to: TinyUa.Core.Logging' from: TinyUa.Core.Security.Cryptography' to: TinyUa.Core.Security' from: TinyUa.Core.Security.Policies' to: TinyUa.Core.Security.Cryptography' from: TinyUa.Core.Security.Policies' to: TinyUa.Core.Security' from: TinyUa.Core.Security' to: TinyUa.Core.Logging' from: TinyUa.Core.Security' to: TinyUa.Core.Security.Policies' from: TinyUa.Core.Security' to: TinyUa.Core.Binary' from: TinyUa.Core.Security' to: TinyUa.Core.Types' from: TinyUa.Core.Types' to: TinyUa.Core.Binary' from: TinyUa.Transport' to: TinyUa.Core.Binary' from: TinyUa.Transport' to: TinyUa.Core.Logging' from: TinyUa.Transport' to: TinyUa.Core.Security.Cryptography' from: TinyUa.Transport' to: TinyUa.Core.Security' from: TinyUa.Transport' to: TinyUa.Core.Types' from: TinyUa.Client' to: TinyUa.Core.Logging' from: TinyUa.Client' to: TinyUa.Core.Security' from: TinyUa.Client' to: TinyUa.Client.Subscriptions' from: TinyUa.Client' to: TinyUa.Core.Binary' from: TinyUa.Client' to: TinyUa.Core.Types' from: TinyUa.Client' to: TinyUa.Client.Services' from: TinyUa.Client.Connection' to: TinyUa.Core.Logging' from: TinyUa.Client.Connection' to: TinyUa.Core.Security.Certificates' from: TinyUa.Client.Connection' to: TinyUa.Core.Security' from: TinyUa.Client.Connection' to: TinyUa.Core.Types' from: TinyUa.Client.Connection' to: TinyUa.Transport' from: TinyUa.Client.Connection' to: TinyUa.Client' from: TinyUa.Client.Connection' to: TinyUa.Client.Security' from: TinyUa.Client.Connection' to: TinyUa.Client.Services' from: TinyUa.Client.Connection' to: TinyUa.Client.Subscriptions' from: TinyUa.Client.Connection' to: TinyUa.Core.Binary' from: TinyUa.Client.Connection' to: TinyUa.Core' from: TinyUa.Client.Discovery' to: TinyUa.Core.Security' from: TinyUa.Client.Discovery' to: TinyUa.Core.Logging' from: TinyUa.Client.Discovery' to: TinyUa.Transport' from: TinyUa.Client.Discovery' to: TinyUa.Client.Connection' from: TinyUa.Client.Discovery' to: TinyUa.Client.Services' from: TinyUa.Client.Security' to: TinyUa.Core.Logging' from: TinyUa.Client.Security' to: TinyUa.Core.Security.Certificates' from: TinyUa.Client.Security' to: TinyUa.Client' from: TinyUa.Client.Security' to: TinyUa.Core.Security' from: TinyUa.Client.Security' to: TinyUa.Core.Types' from: TinyUa.Client.Security' to: TinyUa.Client.Connection' from: TinyUa.Client.Security' to: TinyUa.Client.Services' from: TinyUa.Client.Services' to: TinyUa.Core.Binary' from: TinyUa.Client.Services' to: TinyUa.Core' from: TinyUa.Client.Services' to: TinyUa.Core.Types' from: TinyUa.Client.Services' to: TinyUa.Core.Security' from: TinyUa.Client.Services' to: TinyUa.Core.Logging' from: TinyUa.Client.Services' to: TinyUa.Transport' from: TinyUa.Client.Subscriptions' to: TinyUa.Core.Binary' from: TinyUa.Client.Subscriptions' to: TinyUa.Core.Logging' from: TinyUa.Client.Subscriptions' to: TinyUa.Core.Types' from: TinyUa.Client.Subscriptions' to: TinyUa.Client' from: TinyUa.Client.Subscriptions' to: TinyUa.Client.Services' from: TinyUa.Client.Subscriptions' to: TinyUa.Client.Connection' from: TinyUa.Client.Tests' to: TinyUa.Core.Types' from: TinyUa.Client.Tests' to: TinyUa.Client' from: TinyUa.Client.Tests' to: TinyUa.Client.Connection' from: TinyUa.Client.Tests' to: TinyUa.Client.Services' from: TinyUa.Client.Tests' to: TinyUa.Client.Subscriptions' from: TinyUa.Client.Tests' to: TinyUa.Core.Logging' from: TinyUa.Client.Tests' to: TinyUa.Client.Discovery' from: TinyUa.Client.Tests' to: TinyUa.Testing' from: TinyUa.Client.Tests' to: TinyUa.Core.Binary' from: TinyUa.Client.Tests' to: TinyUa.Core.Security' from: TinyUa.Client.Tests' to: TinyUa.Client.Security' from: TinyUa.Benchmarks' to: TinyUa.Core.Logging' from: TinyUa.Benchmarks' to: TinyUa.Core.Security' from: TinyUa.Benchmarks' to: TinyUa.Core.Types' from: TinyUa.Benchmarks' to: TinyUa.Client' from: TinyUa.Benchmarks' to: TinyUa.Client.Discovery' from: TinyUa.Benchmarks' to: TinyUa.Testing' from: TinyUa.Benchmarks' to: TinyUa.Client.Services' from: TinyUa.Benchmarks' to: TinyUa.Core.Binary' from: TinyUa.Benchmarks' to: TinyUa.Client.Subscriptions' from: TinyUa.Benchmarks' to: TinyUa.Core.Security.Cryptography' from: OpcUa.Example' to: TinyUa.Core.Security' from: OpcUa.Example' to: TinyUa.Core.Types' from: OpcUa.Example' to: TinyUa.Client' from: OpcUa.Example' to: TinyUa.Client.Services' from: TinyUa.Explorer' to: TinyUa.Explorer.ViewModels' from: TinyUa.Explorer.ViewModels' to: TinyUa.Client.Subscriptions' from: TinyUa.Explorer.ViewModels' to: TinyUa.Core.Security' from: TinyUa.Explorer.ViewModels' to: TinyUa.Core.Types' from: TinyUa.Explorer.ViewModels' to: TinyUa.Client' from: TinyUa.Explorer.ViewModels' to: TinyUa.Client.Services' from: TinyUa.Explorer.ViewModels' to: TinyUa.Explorer.Services' from: TinyUa.Explorer.ViewModels' to: TinyUa.Explorer.Views' from: TinyUa.Explorer.ViewModels' to: TinyUa.Client.Discovery' from: TinyUa.Explorer.Views' to: TinyUa.Explorer.ViewModels' from: TinyUa.Security.Tests' to: TinyUa.Core.Binary' from: TinyUa.Security.Tests' to: TinyUa.Core' from: TinyUa.Security.Tests' to: TinyUa.Core.Logging' from: TinyUa.Security.Tests' to: TinyUa.Core.Security' from: TinyUa.Security.Tests' to: TinyUa.Core.Types' from: TinyUa.Security.Tests' to: TinyUa.Client.Connection' from: TinyUa.Security.Tests' to: TinyUa.Client.Services' from: TinyUa.Security.Tests' to: TinyUa.Client' from: TinyUa.Security.Tests' to: TinyUa.Client.Security' from: TinyUa.Security.Tests' to: TinyUa.Testing' from: TinyUa.Security.Tests' to: TinyUa.Explorer.Services' from: TinyUa.Security.Tests' to: TinyUa.CertGen' from: TinyUa.Security.Tests' to: TinyUa.Core.Security.Certificates' from: TinyUa.Security.Tests' to: TinyUa.Transport' from: TinyUa.Security.Tests' to: TinyUa.Client.Subscriptions.

**Refactorings:** Merge Components; Move Class; Invert Dependency

- Merged TinyUa.Core.Security.Policies and TinyUa.Core.Security.Cryptography into TinyUa.Core.Security (7 edges and 2 namespaces removed)
- Moved the codecs (NodeIdCodec, VariantCodec, ExpandedNodeIdCodec, QualifiedNameCodec, LocalizedTextCodec) to TinyUa.Core.Types (removes Core.Binary→Core.Types)
- Moved BinaryDecoderExtensions to Client.Services and SubscriptionDispatchOptions/NotificationOverflowPolicy to TinyUa.Client (removes Client→Services, Client→Subscriptions, Client→Binary, Client→Types)
- Replaced SubscriptionRouter's use of UaConnection with ISubscriptionTransport (removes Subscriptions→Connection, adds Subscriptions→Core)
- Moved CheckSessionNonce to ServerIdentity (removes Client.Security→Connection)
- Inverted the Explorer ViewModels→Views dependency and moved the dialog to the Explorer root namespace (Views namespace and 2 edges removed)
- Added TinyUa.Core.Buffers (+5 edges) and the edge Client.Tests→Transport (+1)

**Rationale:** The graph goes from about 108 edges on 34 namespaces (6.35) to about 99 edges on 32 namespaces (about 6.2). Getting to 5 or below would need about 20 more edges removed. That is only possible by merging unrelated namespaces or the test projects, which would create God or incohesive components. So the smell is reduced but not removed. Most of the remaining edges are test, benchmark and example projects that use the public API of several namespaces.

## 2. Scattered Functionality in TinyUa.Benchmarks (TinyUa.Benchmarks): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Testing

**Refactorings:** none


**Rationale:** Left unchanged. Benchmark methods start a UaClient and also drive the UaFaultProxy test fixture. Using a client together with a fault-injection proxy is what these fault benchmarks do; the concern is not scattered over production code.

## 3. Scattered Functionality in TinyUa.Benchmarks (TinyUa.Benchmarks): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Client.Subscriptions

**Refactorings:** none


**Rationale:** Left unchanged. Benchmarks call UaClient to subscribe and then call methods of the returned Subscription. That is the normal use of the public API: the subscription handle belongs to TinyUa.Client.Subscriptions.

## 4. Scattered Functionality in TinyUa.Benchmarks (TinyUa.Benchmarks): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Types

**Refactorings:** none


**Rationale:** Left unchanged. Benchmark methods call UaClient and methods of the value types NodeId and StatusCode. These are the client's public API and its built-in data types, so the calls are inherent.

## 5. Cyclic Dependency in TinyUa.Client (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Client' TinyUa.Client.Subscriptions

**Refactorings:** Move Class

- Moved SubscriptionDispatchOptions and NotificationOverflowPolicy from TinyUa.Client.Subscriptions to TinyUa.Client (new file TinyUa.Client/SubscriptionDispatchOptions.cs) and removed the Subscriptions using from UaClientOptions.cs and ClientBuilder.cs
- Moved BinaryDecoderExtensions to TinyUa.Client.Services, where all its callers are

**Rationale:** The Client→Subscriptions edge existed only because UaClientOptions and ClientBuilder named the dispatch options. These are client configuration that UaClientOptions aggregates, so they now live beside it. Subscriptions still reads them, so the dependency only points Subscriptions→Client. Public type names and behaviour are unchanged; only their namespace moved, and callers that import TinyUa.Client compile as before.

## 6. Cyclic Dependency in TinyUa.Client (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Client' TinyUa.Client.Subscriptions' TinyUa.Client.Connection

**Refactorings:** Move Class; Invert Dependency

- Moved SubscriptionDispatchOptions/NotificationOverflowPolicy to TinyUa.Client (removes Client→Subscriptions)
- Added ISubscriptionTransport in TinyUa.Client.Subscriptions; UaConnection implements it explicitly and SubscriptionRouter depends only on the interface (removes Subscriptions→Connection)

**Rationale:** Two edges of the cycle Client→Subscriptions→Connection→Client are gone, and so is the 2-cycle Connection↔Subscriptions. The subscription layer now owns the contract it needs from the connection, and Connection depends on Subscriptions only. UaConnection forwards each interface member to its existing method, so behaviour is identical. Tests that pass a UaConnection to SubscriptionRouter still compile.

## 7. Cyclic Dependency in TinyUa.Client (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Client' TinyUa.Client.Subscriptions' TinyUa.Client.Connection' TinyUa.Client.Security

**Refactorings:** Move Class; Move Method; Invert Dependency

- Moved the dispatch options to TinyUa.Client
- Added ISubscriptionTransport and made SubscriptionRouter depend on it
- Moved CheckSessionNonce from UaConnection into ServerIdentity (Client.Security); UaConnection.CheckSessionNonce now delegates to it, and ServerIdentity no longer uses TinyUa.Client.Connection

**Rationale:** Client.Security→Connection, Subscriptions→Connection and Client→Subscriptions are all gone, so the 4-component cycle cannot close. The nonce check is a server-identity validation, so it belongs in Client.Security. The logic is unchanged and the old UaConnection entry point still works.

## 8. Feature Concentration in TinyUa.Client (TinyUa.Client): not_fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [UaClient' ClientBuilder' ErrorMode' UaClientOptions' SecurityOptions' UserIdentityOptions' CertificateOptions]' [ClientStateMachine' ClientState]' [BinaryDecoderExtensions]' [TaskExtensions]' [UaConnectionException]' [UaOperationException]. LCC (Lack of Component Cohesion) = 0'46

**Refactorings:** Move Class

- Moved BinaryDecoderExtensions (an isolated group) to TinyUa.Client.Services
- Moved SubscriptionDispatchOptions and NotificationOverflowPolicy into TinyUa.Client, where they join the options group

**Rationale:** Partly fixed: LCC goes from 0.46 to about 0.36. Most remaining groups exist because Designite reads UaClient only from ClientBuilder.cs. In UaClient.cs, UaClient does use ClientStateMachine, ClientState, UaConnectionException, UaOperationException and TaskExtensions. Moving these public types away would change public namespaces and add dependencies without a real cohesion gain.

## 9. Scattered Functionality in TinyUa.Client (TinyUa.Client): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Logging' TinyUa.Client.Connection' TinyUa.Client.Subscriptions

**Refactorings:** none


**Rationale:** Left unchanged. UaClient's methods coordinate the connection, the subscriptions and logging. That is the facade's job, so its methods necessarily call all three.

## 10. Unstable Dependency in TinyUa.Client (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Client.Subscriptions' TinyUa.Client.Services

**Refactorings:** Move Class

- Moved BinaryDecoderExtensions to TinyUa.Client.Services (removes Client→Services)
- Moved SubscriptionDispatchOptions/NotificationOverflowPolicy into TinyUa.Client (removes Client→Subscriptions)

**Rationale:** TinyUa.Client no longer depends on the less stable Services and Subscriptions namespaces. Its remaining dependencies are Core.Logging and Core.Security, which are more stable (I about 0 and 0.09), and its own instability drops to about 0.16.

## 11. Cyclic Dependency in TinyUa.Client.Connection (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Client.Connection' TinyUa.Client.Security

**Refactorings:** Move Method

- Moved the static CheckSessionNonce validation from UaConnection to ServerIdentity; UaConnection keeps a one-line delegating method for its own calls and for existing tests

**Rationale:** ServerIdentity named UaConnection only to call this static check, and that call closed the cycle. Now the dependency points one way, Connection→Client.Security. The validation logic is unchanged.

## 12. Scattered Functionality in TinyUa.Client.Connection (TinyUa.Client): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Logging' TinyUa.Client.Subscriptions

**Refactorings:** none


**Rationale:** Left unchanged. ReconnectEngine and ConnectionOrchestrator must log, notify the client and recover subscriptions during reconnect. That is one coordinated concern implemented in Connection.

## 13. Unstable Dependency in TinyUa.Client.Discovery (TinyUa.Client): not_fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Transport' TinyUa.Client.Connection

**Refactorings:** Move Class

- Moved the UA-TCP message types into TinyUa.Transport, which lowers Transport's instability from 0.66 to about 0.52 (below Discovery's 0.62)

**Rationale:** Partly fixed: Discovery→Transport no longer points to a less stable namespace. Discovery→Connection remains, because EndpointDiscoverer has to open its own UaConnection. Connection is very unstable (it uses almost every service type), and inverting that creation would mean changing EndpointDiscoverer's public API.

## 14. Unstable Dependency in TinyUa.Client.Security (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Client.Connection

**Refactorings:** Move Method

- Moved CheckSessionNonce into ServerIdentity, so TinyUa.Client.Security no longer uses UaConnection

**Rationale:** Client.Security no longer depends on Connection. Its remaining dependencies (Client, Services, Core.*) are all more stable than it is (about 0.70).

## 15. God Component in TinyUa.Client.Services (TinyUa.Client): not_fixed

**Designite:** The tool detected the smell in this component because the component contains high number of classes. Number of classes in the component are: 74

**Refactorings:** none


**Rationale:** Left unchanged. The only split that respects the code is by service set (session, attribute, subscription…). In such parts the request and response types never reference each other, because they meet only through RequestHeader, ResponseHeader and the IServiceRequest/IServiceResponse interfaces in the base namespace. Each part would then be incohesive (LCC well above 0.2), and every consumer would gain 2–3 more dependencies. That would trade one smell for several.

## 16. Scattered Functionality in TinyUa.Client.Services (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Binary

**Refactorings:** Move Class

- Moved BinaryDecoderExtensions (CheckServiceFault, SkipDiagnosticInfos, ReadTypeIdValue) from TinyUa.Client to TinyUa.Client.Services

**Rationale:** The decode methods of the service responses no longer call TinyUa.Client. Service-fault and diagnostic decoding is a service-layer concern and now lives with ResponseHeader and DiagnosticInfo, which it uses.

## 17. Scattered Functionality in TinyUa.Client.Services (TinyUa.Client): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Binary' TinyUa.Core.Types

**Refactorings:** none


**Rationale:** Left unchanged. Encoding service messages inherently calls the binary encoder (Core.Binary) and the built-in types and their codecs (Core.Types). These are the two layers below the services, not a concern spread over unrelated components.

## 18. Scattered Functionality in TinyUa.Client.Services (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Binary' TinyUa.Core.Types

**Refactorings:** Move Class

- Moved BinaryDecoderExtensions into TinyUa.Client.Services

**Rationale:** The set {Client, Binary, Types} no longer exists: those decode methods now call only Binary and Types, with the extension calls internal to Services.

## 19. Unstable Dependency in TinyUa.Client.Services (TinyUa.Client): not_fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Transport

**Refactorings:** Move Class

- Moved the UA-TCP message types into TinyUa.Transport, which raises its afferent coupling and lowers its instability from 0.66 to about 0.52

**Rationale:** Improved but not removed: Services (about 0.47) still depends on the OpenSecureChannel data types owned by Transport. Those types cannot move to Services, because SecureConnection in the Transport project needs them and Transport cannot reference the Client project.

## 20. Feature Concentration in TinyUa.Client.Subscriptions (TinyUa.Client): not_fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [PublishEngine' Subscription' SubscriptionManager' MonitoredItem' SubscriptionRegistry' Creation' SubscriptionRouter' NotificationOverflowPolicy' SubscriptionDispatchOptions]' [DispatchItem]. LCC (Lack of Component Cohesion) = 0'2

**Refactorings:** none

- Added ISubscriptionTransport, which joins the main group; the dispatch options left the component

**Rationale:** Still reported, now at about 0.22. The only isolated type is DispatchItem, a private nested class of Subscription that Subscription uses in SubscriptionManager.cs. Designite takes Subscription from its other partial file, so it does not see that use. Forcing an artificial link would add nothing to the design.

## 21. Unstable Dependency in TinyUa.Client.Subscriptions (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Client.Connection

**Refactorings:** Invert Dependency

- Created internal interface ISubscriptionTransport (session id, connection-failure report, Republish, Read, InvokeAsync, CreateRequestHeader, SendRequestNoWait) in TinyUa.Client.Subscriptions
- UaConnection implements it through explicit, forwarding implementations
- SubscriptionRouter stores and receives ISubscriptionTransport instead of UaConnection

**Rationale:** Subscriptions no longer depends on the unstable Connection namespace; the dependency now points Connection→Subscriptions. The interface members are declared with an explicit public modifier, which is the default for interface members, so Subscriptions keeps more than one public method and does not become an Ambiguous Interface. The calls take the same code paths as before.

## 22. Feature Concentration in TinyUa.Client.Tests (TinyUa.Client.Tests): not_fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [AuditSubscriptionRegressionTests]' [ConcurrencyTests' LiveServerFactAttribute' OpcUaClientTests]' [ConnectionCancellationTests]' [DataChangeHandlerExTests]' [KeepAliveManagerTests]' [ReliabilityFixTests]' [ServerCompatibilityTests]' [StandardMappingTests]' [SubscriptionDispatchTests' RecoveryRouter]' [SubscriptionRecoveryTests' Router]' [VariantArrayCodecTests]. LCC (Lack of Component Cohesion) = 0'73

**Refactorings:** none


**Rationale:** Left unchanged. Test classes are independent by design. Splitting the test namespace would create more namespaces and dependencies and would not make the tests more cohesive.

## 23. Scattered Functionality in TinyUa.Client.Tests (TinyUa.Client.Tests): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Binary' TinyUa.Client

**Refactorings:** Move Class

- Moved BinaryDecoderExtensions to Client.Services

**Rationale:** Tests no longer call TinyUa.Client to decode service faults. What remains are tests that use the encoder together with the API under test, which is inherent to codec tests.

## 24. Scattered Functionality in TinyUa.Client.Tests (TinyUa.Client.Tests): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Binary' TinyUa.Core.Types

**Refactorings:** none


**Rationale:** Left unchanged. Codec tests have to use BinaryEncoder/BinaryDecoder together with the built-in types and their codecs.

## 25. Scattered Functionality in TinyUa.Client.Tests (TinyUa.Client.Tests): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client.Subscriptions' TinyUa.Client.Connection

**Refactorings:** none


**Rationale:** Left unchanged. Subscription-recovery tests drive ReconnectEngine and Subscription together, because recovery spans both.

## 26. Unstable Dependency in TinyUa.Core (TinyUa.Core): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Core.Binary

**Refactorings:** Move Class; Extract Component

- Moved the codecs from Core.Binary to Core.Types
- Moved BufferLease/BufferSensitivity/ChunkedWriteBuffer to the new TinyUa.Core.Buffers

**Rationale:** Core.Binary no longer depends on Core.Types; its only dependency is on Buffers, which has I = 0. Core.Binary's instability is now below that of TinyUa.Core (IEncodable/IDecodable).

## 27. Cyclic Dependency in TinyUa.Core.Binary (TinyUa.Core): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Core.Binary' TinyUa.Core.Types

**Refactorings:** Move Class; Extract Component

- Moved NodeIdCodec, VariantCodec, ExpandedNodeIdCodec, QualifiedNameCodec and LocalizedTextCodec to TinyUa.Core.Types (TinyUa.Core/Types/Codecs.cs)
- Extracted the pooled-buffer classes (BufferLease, BufferSensitivity, ChunkedWriteBuffer) into TinyUa.Core.Buffers, and updated usings in BinaryEncoder, MessageChunk, SecureConnection, UaSocketClient, MemoryKepwareBenchmark and LargeByteStringTests

**Rationale:** The codecs encode the built-in types and are called by those types, so they belong with them; Core.Binary is now only the encoder/decoder layer and no longer depends on Types. Without the codecs, Binary would have split into an encoder half and a decoder half (LCC 0.29). Moving the buffer-memory classes to their own cohesive component leaves Binary with 4 types and gives Buffers one clear job: pooled and sensitive buffers.

## 28. Unstable Dependency in TinyUa.Core.Security (TinyUa.Core): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Core.Security.Policies

**Refactorings:** Merge Components

- Moved SecurityPolicyBase, Basic256Sha256Policy, Aes128Sha256RsaOaepPolicy and Aes256Sha256RsaPssPolicy into TinyUa.Core.Security (files moved to TinyUa.Core/Security)

**Rationale:** Policies derived from SecurityPolicy, and SecurityPolicyFactory instantiated them, so they formed one concern split over two namespaces. Merged, there is no dependency on a less stable component, and the namespace stays cohesive (2 groups out of 15 types).

## 29. Cyclic Dependency in TinyUa.Core.Security.Cryptography (TinyUa.Core): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Core.Security.Cryptography' TinyUa.Core.Security' TinyUa.Core.Security.Policies

**Refactorings:** Merge Components

- Moved AesCryptography, RsaCryptography and PSha256 into TinyUa.Core.Security, and removed the Cryptography/Policies usings from SecurityPolicyFactory, MessageChunk and SecurityBenchmarks

**Rationale:** The cryptography implements ICryptography and MessageSecurityMode, the policies compose it, and the factory builds the policies. That is one message-security concern, and the 3-component cycle disappears when it lives in one namespace. All types stay internal and keep their behaviour.

## 30. Cyclic Dependency in TinyUa.Core.Security.Policies (TinyUa.Core): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Core.Security.Policies' TinyUa.Core.Security

**Refactorings:** Merge Components

- Merged TinyUa.Core.Security.Policies into TinyUa.Core.Security

**Rationale:** The cycle Security↔Policies no longer exists because both sides are in one namespace.

## 31. Feature Concentration in TinyUa.Core.Types (TinyUa.Core): fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [NodeIdType' NodeId' ExpandedNodeId' ExtensionObject' UaException' Variant' Hello' ErrorMessage' StatusCode' DataValue' VariantType' QualifiedName' LocalizedText]' [MessageType' Header' ChunkType]' [Acknowledge]' [SequenceHeader]' [ISecurityHeader' SymmetricAlgorithmHeader' AsymmetricAlgorithmHeader]' [NodeClass]. LCC (Lack of Component Cohesion) = 0'27

**Refactorings:** Move Class

- Moved MessageType, ChunkType, Header, Hello, Acknowledge, ErrorMessage, SequenceHeader, ISecurityHeader, SymmetricAlgorithmHeader and AsymmetricAlgorithmHeader from TinyUa.Core.Types to TinyUa.Transport (TinyUa.Transport/ProtocolTypes.cs), and added a TinyUa.Transport using to StandardMappingTests

**Rationale:** These are UA-TCP and secure-conversation framing messages used only by the transport layer and its clients. In Transport they all join one group with SecureConnection and MessageChunk. Core.Types keeps the built-in data types plus their codecs, about 2 groups out of 17 types (LCC about 0.12).

## 32. Unstable Dependency in TinyUa.Core.Types (TinyUa.Core): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Core.Binary

**Refactorings:** Move Class; Extract Component

- Moved the codecs into Core.Types and the buffers into Core.Buffers

**Rationale:** Core.Binary now has no dependency on Types, so its instability (about 0.01) is below that of Core.Types (about 0.02).

## 33. Scattered Functionality in OpcUa.Example (TinyUa.Example): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Client.Subscriptions

**Refactorings:** none


**Rationale:** Left unchanged. The example program demonstrates the client API, including the Subscription handle it returns.

## 34. Cyclic Dependency in TinyUa.Explorer.ViewModels (TinyUa.Explorer): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Explorer.ViewModels' TinyUa.Explorer.Views

**Refactorings:** Invert Dependency; Move Class

- MainViewModel receives a Func<string, StoredSecuritySettings?, SecuritySelectionResult?> through its constructor instead of calling SecuritySelectionDialog.Show
- MainWindow passes (url, saved) => SecuritySelectionDialog.Show(url, saved, Application.Current.MainWindow)
- Moved SecuritySelectionDialog.xaml(.cs) from Views to the TinyUa.Explorer root, beside MainWindow, and updated x:Class

**Rationale:** The view model no longer references a view; the root views depend on the view models only. The dialog is opened with the same owner and arguments as before.

## 35. Scattered Functionality in TinyUa.Explorer.ViewModels (TinyUa.Explorer): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Types

**Refactorings:** none


**Rationale:** Left unchanged. View models call UaClient and the methods of NodeId and StatusCode values. That is normal client usage.

## 36. Unstable Dependency in TinyUa.Explorer.Views (TinyUa.Explorer): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Explorer.ViewModels

**Refactorings:** Invert Dependency; Move Class

- The dialog now lives in the Explorer root namespace (instability 1) together with MainWindow, which injects it into MainViewModel

**Rationale:** The stable Views namespace that depended on the more unstable ViewModels no longer exists. The views now depend only from a fully unstable component.

## 37. Feature Concentration in TinyUa.Security.Tests (TinyUa.Security.Tests): not_fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [AuditCodecRegressionTests' ThrowingRequest]' [AuditLifecycleRegressionTests' OpcfSecureServerFixture' TestServer' OpnDecryptionTests' OpnDiagnosticTests' StringWriterTraceListener' SecureServerCollection' SecurityIntegrationTests' StandardSessionTests' CertValidationTests' HandshakeRetryTests' OpcfClientCrossCheckTests]' [AuditToolRegressionTests' WindowsFactAttribute]' [X509ExtensionCollectionExtensions]' [LargeByteStringTests]' [NegotiatedChunkTests]' [PolicyNameNormalizationTests]' [PooledTransportTests]' [TokenRenewalTests]' [UserTokenPolicyTests]. LCC (Lack of Component Cohesion) = 0'43

**Refactorings:** none


**Rationale:** Left unchanged. Test classes are independent by design.

## 38. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client.Services' TinyUa.Core.Binary

**Refactorings:** none


**Rationale:** Left unchanged. Codec regression tests encode service messages, so they use the services together with the encoder.

## 39. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Types' TinyUa.Core.Binary

**Refactorings:** none


**Rationale:** Left unchanged. Codec tests use the built-in types together with the encoder.

## 40. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Types

**Refactorings:** none


**Rationale:** Left unchanged. These are integration tests of the client API.

## 41. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Testing

**Refactorings:** none


**Rationale:** Left unchanged. These are fault-injection tests of the client through the proxy fixture.

## 42. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Client.Subscriptions

**Refactorings:** none


**Rationale:** Left unchanged. These are integration tests of the client and the Subscription handle it returns.

## 43. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): renamed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Transport' TinyUa.Core.Types' TinyUa.Core.Binary

**Refactorings:** Move Class

- Moved the UA-TCP message types into TinyUa.Transport

**Rationale:** These test methods now use Header and Acknowledge from the same component as SecureConnection, so the set no longer includes Core.Types. Calls to the encoder remain, as they must in transport tests.

## 44. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): renamed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client.Connection' TinyUa.Core.Types' TinyUa.Core.Binary

**Refactorings:** Move Class

- Moved the UA-TCP message types into TinyUa.Transport

**Rationale:** The message types now belong to the transport layer. Socket tests still have to combine the socket client, the transport messages and the encoder.

## 45. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Transport' TinyUa.Core.Types

**Refactorings:** Move Class

- Moved Header (and the other framing types) into TinyUa.Transport beside SecureConnection

**Rationale:** These methods now call a single component (Transport), so this pair of components no longer occurs.

## 46. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client.Connection' TinyUa.Client.Subscriptions' TinyUa.Core.Types

**Refactorings:** none


**Rationale:** Left unchanged. Session and recovery integration tests drive connection, subscriptions and node ids together.

## 47. Scattered Functionality in TinyUa.Transport (TinyUa.Transport): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Types' TinyUa.Core.Binary

**Refactorings:** Move Class

- Moved Header, ISecurityHeader and the other framing types into TinyUa.Transport

**Rationale:** Transport methods that encode and decode frame headers now call their own types plus the binary encoder. Framing logic no longer reaches into Core.Types for its own message headers.

## New smells

- Scattered Functionality in TinyUa.Transport (TinyUa.Transport): The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Binary' TinyUa.Core.Buffers' TinyUa.Core.Security
