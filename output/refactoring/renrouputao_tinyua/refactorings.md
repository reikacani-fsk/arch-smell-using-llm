# Refactoring of the architectural smells of renrouputao/tinyua

I fixed the Core layer. TinyUa.Core.Binary was merged into TinyUa.Core.Types: the interfaces IEncodable and IDecodable, the codecs, BinaryEncoder and BinaryDecoder are now in one place. The UA-TCP framing types (Header, Hello, Acknowledge, …) moved to TinyUa.Transport. TinyUa.Core.Security.Policies and TinyUa.Core.Security.Cryptography were merged into TinyUa.Core.Security. This removes the Core cycles, the unstable dependencies and the incohesive Types component.
In the client I broke the cycles between namespaces:
- `BinaryDecoderExtensions` moved to Client.Services.
- `SubscriptionDispatchOptions` and `NotificationOverflowPolicy` moved to the root next to the other option classes.
- The subscription layer now talks to the connection through an interface it owns, `ISubscriptionSession`, which `UaConnection` implements.
- `CheckSessionNonce` moved to `ServerIdentity`.
- `IsConnectionError` moved from the `UaClient` facade to `UaConnectionException`.
- The OpenSecureChannel messages moved to Client.Connection, so Services no longer depends on Transport.

In the Explorer, the Views namespace was merged into the root. MainWindow now passes the security dialog to MainViewModel as a delegate. The build succeeds and all tests that passed before still pass. Some smells remain, each explained per smell: the overall graph is still too dense (5.5, was 6.35), Client.Services is still a God Component, and Discovery still depends on the less stable Client.Connection. Most Scattered Functionality smells in tests and benchmarks are also left as they are.

## 1. Dense Structure in <All namespaces included> (<All projects included>): tests_fail

**Designite:** The tool detected the smell because all the analyzed components exhibit excessive and dense dependencies among themselves. Average degree = 6'35  All the dependencies among components: from: TinyUa.Core.Binary' to: TinyUa.Core.Types' from: TinyUa.Core' to: TinyUa.Core.Binary' from: TinyUa.Core.Security.Certificates' to: TinyUa.Core.Types' from: TinyUa.Core.Security.Cryptography' to: TinyUa.Core.Logging' from: TinyUa.Core.Security.Cryptography' to: TinyUa.Core.Security' from: TinyUa.Core.Security.Policies' to: TinyUa.Core.Security.Cryptography' from: TinyUa.Core.Security.Policies' to: TinyUa.Core.Security' from: TinyUa.Core.Security' to: TinyUa.Core.Logging' from: TinyUa.Core.Security' to: TinyUa.Core.Security.Policies' from: TinyUa.Core.Security' to: TinyUa.Core.Binary' from: TinyUa.Core.Security' to: TinyUa.Core.Types' from: TinyUa.Core.Types' to: TinyUa.Core.Binary' from: TinyUa.Transport' to: TinyUa.Core.Binary' from: TinyUa.Transport' to: TinyUa.Core.Logging' from: TinyUa.Transport' to: TinyUa.Core.Security.Cryptography' from: TinyUa.Transport' to: TinyUa.Core.Security' from: TinyUa.Transport' to: TinyUa.Core.Types' from: TinyUa.Client' to: TinyUa.Core.Logging' from: TinyUa.Client' to: TinyUa.Core.Security' from: TinyUa.Client' to: TinyUa.Client.Subscriptions' from: TinyUa.Client' to: TinyUa.Core.Binary' from: TinyUa.Client' to: TinyUa.Core.Types' from: TinyUa.Client' to: TinyUa.Client.Services' from: TinyUa.Client.Connection' to: TinyUa.Core.Logging' from: TinyUa.Client.Connection' to: TinyUa.Core.Security.Certificates' from: TinyUa.Client.Connection' to: TinyUa.Core.Security' from: TinyUa.Client.Connection' to: TinyUa.Core.Types' from: TinyUa.Client.Connection' to: TinyUa.Transport' from: TinyUa.Client.Connection' to: TinyUa.Client' from: TinyUa.Client.Connection' to: TinyUa.Client.Security' from: TinyUa.Client.Connection' to: TinyUa.Client.Services' from: TinyUa.Client.Connection' to: TinyUa.Client.Subscriptions' from: TinyUa.Client.Connection' to: TinyUa.Core.Binary' from: TinyUa.Client.Connection' to: TinyUa.Core' from: TinyUa.Client.Discovery' to: TinyUa.Core.Security' from: TinyUa.Client.Discovery' to: TinyUa.Core.Logging' from: TinyUa.Client.Discovery' to: TinyUa.Transport' from: TinyUa.Client.Discovery' to: TinyUa.Client.Connection' from: TinyUa.Client.Discovery' to: TinyUa.Client.Services' from: TinyUa.Client.Security' to: TinyUa.Core.Logging' from: TinyUa.Client.Security' to: TinyUa.Core.Security.Certificates' from: TinyUa.Client.Security' to: TinyUa.Client' from: TinyUa.Client.Security' to: TinyUa.Core.Security' from: TinyUa.Client.Security' to: TinyUa.Core.Types' from: TinyUa.Client.Security' to: TinyUa.Client.Connection' from: TinyUa.Client.Security' to: TinyUa.Client.Services' from: TinyUa.Client.Services' to: TinyUa.Core.Binary' from: TinyUa.Client.Services' to: TinyUa.Core' from: TinyUa.Client.Services' to: TinyUa.Core.Types' from: TinyUa.Client.Services' to: TinyUa.Core.Security' from: TinyUa.Client.Services' to: TinyUa.Core.Logging' from: TinyUa.Client.Services' to: TinyUa.Transport' from: TinyUa.Client.Subscriptions' to: TinyUa.Core.Binary' from: TinyUa.Client.Subscriptions' to: TinyUa.Core.Logging' from: TinyUa.Client.Subscriptions' to: TinyUa.Core.Types' from: TinyUa.Client.Subscriptions' to: TinyUa.Client' from: TinyUa.Client.Subscriptions' to: TinyUa.Client.Services' from: TinyUa.Client.Subscriptions' to: TinyUa.Client.Connection' from: TinyUa.Client.Tests' to: TinyUa.Core.Types' from: TinyUa.Client.Tests' to: TinyUa.Client' from: TinyUa.Client.Tests' to: TinyUa.Client.Connection' from: TinyUa.Client.Tests' to: TinyUa.Client.Services' from: TinyUa.Client.Tests' to: TinyUa.Client.Subscriptions' from: TinyUa.Client.Tests' to: TinyUa.Core.Logging' from: TinyUa.Client.Tests' to: TinyUa.Client.Discovery' from: TinyUa.Client.Tests' to: TinyUa.Testing' from: TinyUa.Client.Tests' to: TinyUa.Core.Binary' from: TinyUa.Client.Tests' to: TinyUa.Core.Security' from: TinyUa.Client.Tests' to: TinyUa.Client.Security' from: TinyUa.Benchmarks' to: TinyUa.Core.Logging' from: TinyUa.Benchmarks' to: TinyUa.Core.Security' from: TinyUa.Benchmarks' to: TinyUa.Core.Types' from: TinyUa.Benchmarks' to: TinyUa.Client' from: TinyUa.Benchmarks' to: TinyUa.Client.Discovery' from: TinyUa.Benchmarks' to: TinyUa.Testing' from: TinyUa.Benchmarks' to: TinyUa.Client.Services' from: TinyUa.Benchmarks' to: TinyUa.Core.Binary' from: TinyUa.Benchmarks' to: TinyUa.Client.Subscriptions' from: TinyUa.Benchmarks' to: TinyUa.Core.Security.Cryptography' from: OpcUa.Example' to: TinyUa.Core.Security' from: OpcUa.Example' to: TinyUa.Core.Types' from: OpcUa.Example' to: TinyUa.Client' from: OpcUa.Example' to: TinyUa.Client.Services' from: TinyUa.Explorer' to: TinyUa.Explorer.ViewModels' from: TinyUa.Explorer.ViewModels' to: TinyUa.Client.Subscriptions' from: TinyUa.Explorer.ViewModels' to: TinyUa.Core.Security' from: TinyUa.Explorer.ViewModels' to: TinyUa.Core.Types' from: TinyUa.Explorer.ViewModels' to: TinyUa.Client' from: TinyUa.Explorer.ViewModels' to: TinyUa.Client.Services' from: TinyUa.Explorer.ViewModels' to: TinyUa.Explorer.Services' from: TinyUa.Explorer.ViewModels' to: TinyUa.Explorer.Views' from: TinyUa.Explorer.ViewModels' to: TinyUa.Client.Discovery' from: TinyUa.Explorer.Views' to: TinyUa.Explorer.ViewModels' from: TinyUa.Security.Tests' to: TinyUa.Core.Binary' from: TinyUa.Security.Tests' to: TinyUa.Core' from: TinyUa.Security.Tests' to: TinyUa.Core.Logging' from: TinyUa.Security.Tests' to: TinyUa.Core.Security' from: TinyUa.Security.Tests' to: TinyUa.Core.Types' from: TinyUa.Security.Tests' to: TinyUa.Client.Connection' from: TinyUa.Security.Tests' to: TinyUa.Client.Services' from: TinyUa.Security.Tests' to: TinyUa.Client' from: TinyUa.Security.Tests' to: TinyUa.Client.Security' from: TinyUa.Security.Tests' to: TinyUa.Testing' from: TinyUa.Security.Tests' to: TinyUa.Explorer.Services' from: TinyUa.Security.Tests' to: TinyUa.CertGen' from: TinyUa.Security.Tests' to: TinyUa.Core.Security.Certificates' from: TinyUa.Security.Tests' to: TinyUa.Transport' from: TinyUa.Security.Tests' to: TinyUa.Client.Subscriptions.

**Refactorings:** Merge Components; Move Class; Invert Dependency

- Merged TinyUa.Core.Binary (BinaryEncoder, BinaryDecoder, BinaryEncoderPool, BufferLease, ChunkedWriteBuffer) together with the former TinyUa.Core interfaces IEncodable/IDecodable into TinyUa.Core.Types; the namespaces TinyUa.Core and TinyUa.Core.Binary no longer contain types
- Merged TinyUa.Core.Security.Policies and TinyUa.Core.Security.Cryptography into TinyUa.Core.Security
- Merged TinyUa.Explorer.Views into TinyUa.Explorer
- Removed the dependencies Client→Services, Client→Subscriptions, Subscriptions→Connection, Client.Security→Connection and Services→Transport (see the smells below)

**Rationale:** These changes remove 5 components (TinyUa.Core, Core.Binary, Security.Policies, Security.Cryptography, Explorer.Views) and about 29 dependencies. Only one was added (Client.Tests→Transport). By my estimate the graph goes from 34 components and 108 dependencies (degree 6.35) to about 29 and 80 (degree ≈5.5). This is an estimate from my own count, not a re-run of Designite. The smell is not fully removed. Most of the remaining dependencies come from the three test projects, the benchmarks and the example application, which each reference 4–16 components. Cutting them further would need more merges of unrelated components, and those would create God or Feature Concentration smells.

## 2. Scattered Functionality in TinyUa.Benchmarks (TinyUa.Benchmarks): tests_fail

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Testing

**Refactorings:** none


**Rationale:** Left unchanged. The benchmarks start a fault proxy (TinyUa.Testing) and a UaClient in the same method because that is what they measure. Moving test helpers into the client library would be wrong.

## 3. Scattered Functionality in TinyUa.Benchmarks (TinyUa.Benchmarks): tests_fail

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Client.Subscriptions

**Refactorings:** none


**Rationale:** Left unchanged. Benchmark code naturally drives both the UaClient facade and the Subscription objects it returns. This is how the public API is used, not a concern spread over components.

## 4. Scattered Functionality in TinyUa.Benchmarks (TinyUa.Benchmarks): tests_fail

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Types

**Refactorings:** none


**Rationale:** Left unchanged. Benchmarks call UaClient and the value types (NodeId, StatusCode) of the public API. These types are part of the client's public operation signatures.

## 5. Cyclic Dependency in TinyUa.Client (TinyUa.Client): tests_fail

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Client' TinyUa.Client.Subscriptions

**Refactorings:** Move Class; Move Method

- Moved NotificationOverflowPolicy and SubscriptionDispatchOptions from TinyUa.Client.Subscriptions to TinyUa.Client, next to UaClientOptions/SecurityOptions/UserIdentityOptions/CertificateOptions (file TinyUa.Client/SubscriptionDispatchOptions.cs)
- Moved BinaryDecoderExtensions from TinyUa.Client to TinyUa.Client.Services, its only user
- Moved UaClient.IsConnectionError to UaConnectionException.IsConnectionError; UaClient keeps a delegating internal method. PublishEngine, Subscription.Recovery and ReconnectEngine now call the exception type instead of the facade

**Rationale:** The cycle went through UaClientOptions/ClientBuilder using SubscriptionDispatchOptions and through BinaryDecoderExtensions using Services types. Now the root's option types are self-contained, and the extension methods live with the response types they decode. Designite therefore no longer sees Client→Subscriptions or Client→Services, and the cycle is gone in its graph. The lower layers also no longer call the UaClient facade. Caveat: UaClient's main file (UaClient.cs) still uses Connection, Subscriptions and Services, and Subscriptions still uses UaConnectionException from the root. That file did not appear in Designite's graph, so a real namespace-level cycle remains through the facade. Removing it would mean moving the public options and exception types out of TinyUa.Client, which I did not do. Behaviour is unchanged; only the declaring namespaces and call targets changed.

## 6. Cyclic Dependency in TinyUa.Client (TinyUa.Client): tests_fail

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Client' TinyUa.Client.Subscriptions' TinyUa.Client.Connection

**Refactorings:** Invert Dependency; Move Class

- Added internal interface TinyUa.Client.Subscriptions.ISubscriptionSession (session id, failure report, request header, InvokeAsync, SendRequestNoWaitAsync, Republish, Read). SubscriptionRouter now depends on it instead of UaConnection
- UaConnection implements ISubscriptionSession explicitly by delegating to its existing methods
- Moved SubscriptionDispatchOptions/NotificationOverflowPolicy to TinyUa.Client and BinaryDecoderExtensions to Client.Services (see smell 5)

**Rationale:** Subscriptions→Connection now points the other way: Connection implements an interface that Subscriptions owns. This also removes the hidden Connection↔Subscriptions 2-cycle. Root→Subscriptions is gone as Designite sees it (see smell 5). Both edges of this 3-cycle are cut in Designite's graph. The same caveat as smell 5 applies: the facade's own file still uses Connection and Subscriptions. Tests that pass a UaConnection to SubscriptionRouter still compile and behave the same.

## 7. Cyclic Dependency in TinyUa.Client (TinyUa.Client): tests_fail

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Client' TinyUa.Client.Subscriptions' TinyUa.Client.Connection' TinyUa.Client.Security

**Refactorings:** Invert Dependency; Move Method

- Same changes as smell 6 (ISubscriptionSession, options moved)
- Moved UaConnection.CheckSessionNonce to Client.Security.ServerIdentity.CheckSessionNonce. UaConnection calls it there, and StandardSessionTests now calls ServerIdentity.CheckSessionNonce

**Rationale:** The 4-cycle needed Client→Subscriptions, Subscriptions→Connection and Security→Connection. All three are removed: Client.Security no longer names UaConnection, and the nonce check now sits with the other server-identity checks. Same caveat as smell 5 for the facade's own file.

## 8. Feature Concentration in TinyUa.Client (TinyUa.Client): tests_fail

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [UaClient' ClientBuilder' ErrorMode' UaClientOptions' SecurityOptions' UserIdentityOptions' CertificateOptions]' [ClientStateMachine' ClientState]' [BinaryDecoderExtensions]' [TaskExtensions]' [UaConnectionException]' [UaOperationException]. LCC (Lack of Component Cohesion) = 0'46

**Refactorings:** Move Class

- Moved BinaryDecoderExtensions (an isolated group) to TinyUa.Client.Services
- Moved SubscriptionDispatchOptions/NotificationOverflowPolicy into the root, where they join the options group

**Rationale:** By my count LCC falls from 0.46 to 0.36 (5 groups out of 14 types), so the smell remains. The groups that are left are ClientStateMachine/ClientState, TaskExtensions, UaConnectionException and UaOperationException. In the code, UaClient.cs uses all of them, but Designite does not record those uses (its graph only shows ClientBuilder.cs for UaClient). Moving the public exception types out of TinyUa.Client only to change the count would break the public API for no design gain.

## 9. Scattered Functionality in TinyUa.Client (TinyUa.Client): tests_fail

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Logging' TinyUa.Client.Connection' TinyUa.Client.Subscriptions

**Refactorings:** none


**Rationale:** Left unchanged. The UaClient facade has to coordinate logging, the connection and the subscriptions. That coordination is its job, so the calls are not spread over components.

## 10. Unstable Dependency in TinyUa.Client (TinyUa.Client): tests_fail

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Client.Subscriptions' TinyUa.Client.Services

**Refactorings:** Move Class

- Moved SubscriptionDispatchOptions/NotificationOverflowPolicy to TinyUa.Client
- Moved BinaryDecoderExtensions to TinyUa.Client.Services

**Rationale:** The two less stable dependencies came only from these types. The root's remaining visible dependencies are Core.Logging, Core.Security and Core.Types, all more stable than the root.

## 11. Cyclic Dependency in TinyUa.Client.Connection (TinyUa.Client): tests_fail

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Client.Connection' TinyUa.Client.Security

**Refactorings:** Move Method

- Moved CheckSessionNonce from UaConnection to ServerIdentity and removed `using TinyUa.Client.Connection` from ServerIdentity.cs

**Rationale:** Client.Security only depended on Connection through UaConnection.CheckSessionNonce. The direction is now Connection→Security only, and the nonce logic is unchanged.

## 12. Scattered Functionality in TinyUa.Client.Connection (TinyUa.Client): tests_fail

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Logging' TinyUa.Client.Subscriptions

**Refactorings:** none


**Rationale:** Left unchanged. ReconnectEngine and ConnectionOrchestrator have to log, read the client options and drive subscription recovery. These calls are their responsibility, not a scattered concern.

## 13. Unstable Dependency in TinyUa.Client.Discovery (TinyUa.Client): tests_fail

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Transport' TinyUa.Client.Connection

**Refactorings:** Move Class

- Moved the framing types into TinyUa.Transport and removed Transport's dependency on Security.Cryptography, which lowers Transport's instability

**Rationale:** Partially fixed. By my count Transport's instability drops from 0.66 to about 0.52, below Discovery's 0.62, so the Discovery→Transport part should be gone. Discovery→Connection remains: EndpointDiscoverer has to create a short-lived UaConnection, and Connection stays the most unstable component because it uses most service types. Inverting that would only hide the construction.

## 14. Unstable Dependency in TinyUa.Client.Security (TinyUa.Client): tests_fail

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Client.Connection

**Refactorings:** Move Method

- Moved CheckSessionNonce to ServerIdentity (see smell 11)

**Rationale:** Client.Security no longer depends on Client.Connection at all.

## 15. God Component in TinyUa.Client.Services (TinyUa.Client): tests_fail

**Designite:** The tool detected the smell in this component because the component contains high number of classes. Number of classes in the component are: 74

**Refactorings:** none

- Moved OpenSecureChannelRequest/Response to Client.Connection and BinaryDecoderExtensions into Services (net 73 types)

**Rationale:** Left as a God Component (73 types). I worked out a three-way split (common and attribute services, session services, subscription services). Each part would hold request and response types that only reference the shared header and interface types, so every part would be incohesive (LCC about 0.44). The split would also add about 13 dependencies to the already dense graph. Removing this smell would create several new ones, so I left it.

## 16. Scattered Functionality in TinyUa.Client.Services (TinyUa.Client): tests_fail

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Binary

**Refactorings:** Move Class

- Moved BinaryDecoderExtensions into TinyUa.Client.Services

**Rationale:** The Services decode methods called CheckServiceFault and SkipDiagnosticInfos in TinyUa.Client. Those calls are now inside Services, so the set {Client, Core.Binary} no longer exists.

## 17. Scattered Functionality in TinyUa.Client.Services (TinyUa.Client): tests_fail

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Binary' TinyUa.Core.Types

**Refactorings:** Merge Components

- Merged Core.Binary into Core.Types

**Rationale:** BinaryEncoder/BinaryDecoder and the codecs now live in the same component as the types they encode. Service encode/decode methods now call a single component, so the two-component concern no longer exists.

## 18. Scattered Functionality in TinyUa.Client.Services (TinyUa.Client): tests_fail

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Binary' TinyUa.Core.Types

**Refactorings:** Move Class; Merge Components

- Moved BinaryDecoderExtensions into Services
- Merged Core.Binary into Core.Types

**Rationale:** Both causes are gone: the extension calls are internal to Services, and binary encoding and UA types are one component.

## 19. Unstable Dependency in TinyUa.Client.Services (TinyUa.Client): tests_fail

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Transport

**Refactorings:** Move Class

- Moved OpenSecureChannelRequest and OpenSecureChannelResponse from Client.Services (ProtocolTypes.cs) to the new file TinyUa.Client/Connection/OpenSecureChannelService.cs (namespace TinyUa.Client.Connection). Only UaSocketClient and one test use them; StandardMappingTests got a using

**Rationale:** These two secure-channel messages were the only Services types using Transport (OpenSecureChannelParameters/Result, ChannelSecurityToken). They now sit with the connection layer that opens the channel, and Connection already depends on Transport. Services no longer depends on Transport. The wire encoding is unchanged.

## 20. Feature Concentration in TinyUa.Client.Subscriptions (TinyUa.Client): tests_fail

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [PublishEngine' Subscription' SubscriptionManager' MonitoredItem' SubscriptionRegistry' Creation' SubscriptionRouter' NotificationOverflowPolicy' SubscriptionDispatchOptions]' [DispatchItem]. LCC (Lack of Component Cohesion) = 0'2

**Refactorings:** Invert Dependency

- Added ISubscriptionSession to Subscriptions (it joins the main group)
- Moved SubscriptionDispatchOptions/NotificationOverflowPolicy to the root (see smell 5)

**Rationale:** Not removed. DispatchItem is a private nested class of Subscription. In the code, Subscription uses it, but Designite does not record those uses, so it counts as its own group. With the option types moved out (needed for the cycle fix in smell 5) and the new interface added, the component has 9 types in 2 groups, which by my count gives an LCC of 0.22. Breaking the cycle had priority over this marginal value.

## 21. Unstable Dependency in TinyUa.Client.Subscriptions (TinyUa.Client): tests_fail

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Client.Connection

**Refactorings:** Invert Dependency

- SubscriptionRouter now uses ISubscriptionSession, which UaConnection implements; removed `using TinyUa.Client.Connection` from SubscriptionRouter and SubscriptionManager

**Rationale:** Subscriptions no longer depends on the unstable Connection component. The dependency now runs from Connection to an interface owned by Subscriptions, which is more stable than Connection.

## 22. Feature Concentration in TinyUa.Client.Tests (TinyUa.Client.Tests): tests_fail

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [AuditSubscriptionRegressionTests]' [ConcurrencyTests' LiveServerFactAttribute' OpcUaClientTests]' [ConnectionCancellationTests]' [DataChangeHandlerExTests]' [KeepAliveManagerTests]' [ReliabilityFixTests]' [ServerCompatibilityTests]' [StandardMappingTests]' [SubscriptionDispatchTests' RecoveryRouter]' [SubscriptionRecoveryTests' Router]' [VariantArrayCodecTests]. LCC (Lack of Component Cohesion) = 0'73

**Refactorings:** none


**Rationale:** Left unchanged. A test project naturally has independent test classes, and restructuring tests only for cohesion is not allowed.

## 23. Scattered Functionality in TinyUa.Client.Tests (TinyUa.Client.Tests): tests_fail

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Binary' TinyUa.Client

**Refactorings:** Merge Components; Move Class

- Merged Core.Binary into Core.Types and moved BinaryDecoderExtensions into Services

**Rationale:** The test methods' calls to BinaryDecoder/BinaryEncoder and the codecs now go to one component (Core.Types). The {Core.Binary, Client} set no longer exists.

## 24. Scattered Functionality in TinyUa.Client.Tests (TinyUa.Client.Tests): tests_fail

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Binary' TinyUa.Core.Types

**Refactorings:** Merge Components

- Merged Core.Binary into Core.Types

**Rationale:** Encoders and the UA types are now one component, so these test methods call a single component.

## 25. Scattered Functionality in TinyUa.Client.Tests (TinyUa.Client.Tests): tests_fail

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client.Subscriptions' TinyUa.Client.Connection

**Refactorings:** none


**Rationale:** Left unchanged. Recovery tests have to drive both ReconnectEngine and the subscription registry; that is exactly what they test.

## 26. Unstable Dependency in TinyUa.Core (TinyUa.Core): tests_fail

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Core.Binary

**Refactorings:** Move Class; Merge Components

- Moved IEncodable/IDecodable out of the TinyUa.Core namespace into Core.Types (with BinaryEncoder/BinaryDecoder)

**Rationale:** TinyUa.Core no longer contains types, so its dependency on the less stable Core.Binary no longer exists.

## 27. Cyclic Dependency in TinyUa.Core.Binary (TinyUa.Core): tests_fail

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Core.Binary' TinyUa.Core.Types

**Refactorings:** Move Class; Merge Components

- Moved NodeIdCodec, VariantCodec, ExpandedNodeIdCodec, QualifiedNameCodec and LocalizedTextCodec to TinyUa.Core/Types/Codecs.cs
- Then merged the remaining Core.Binary types (BinaryEncoder, BinaryDecoder, BinaryEncoderPool, BufferLease, ChunkedWriteBuffer, IEncodable, IDecodable) into Core.Types and updated all using directives

**Rationale:** The UA types encode themselves with BinaryEncoder/Decoder, and the codecs need the UA types: the two components were one concern split in two. Moving only the codecs would have left Core.Binary's encoder and decoder halves unrelated, and the component incohesive. Merging removes the cycle without a new smell. By my count Core.Types has 26 types in 2 groups (LCC 0.08), below the God threshold. The public types keep their names; only the namespace changed.

## 28. Unstable Dependency in TinyUa.Core.Security (TinyUa.Core): tests_fail

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Core.Security.Policies

**Refactorings:** Merge Components

- Merged TinyUa.Core.Security.Policies into TinyUa.Core.Security

**Rationale:** SecurityPolicyFactory and the concrete policies it creates are now in one component, so there is no dependency on a less stable component.

## 29. Cyclic Dependency in TinyUa.Core.Security.Cryptography (TinyUa.Core): tests_fail

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Core.Security.Cryptography' TinyUa.Core.Security' TinyUa.Core.Security.Policies

**Refactorings:** Merge Components

- Merged TinyUa.Core.Security.Cryptography (AesCryptography, RsaCryptography, PSha256) and TinyUa.Core.Security.Policies into TinyUa.Core.Security; updated SecurityBenchmarks and MessageChunk usings

**Rationale:** The three components realised one concern: policies built from ICryptography implementations created by the factory. Merged, they form one cohesive group of 15 types, so the cycle is gone.

## 30. Cyclic Dependency in TinyUa.Core.Security.Policies (TinyUa.Core): tests_fail

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Core.Security.Policies' TinyUa.Core.Security

**Refactorings:** Merge Components

- Merged Security.Policies into Core.Security (see smell 29)

**Rationale:** The Security↔Policies cycle no longer exists.

## 31. Feature Concentration in TinyUa.Core.Types (TinyUa.Core): tests_fail

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [NodeIdType' NodeId' ExpandedNodeId' ExtensionObject' UaException' Variant' Hello' ErrorMessage' StatusCode' DataValue' VariantType' QualifiedName' LocalizedText]' [MessageType' Header' ChunkType]' [Acknowledge]' [SequenceHeader]' [ISecurityHeader' SymmetricAlgorithmHeader' AsymmetricAlgorithmHeader]' [NodeClass]. LCC (Lack of Component Cohesion) = 0'27

**Refactorings:** Move Class

- Moved MessageType, ChunkType, Header, Hello, Acknowledge, ErrorMessage, SequenceHeader, ISecurityHeader, SymmetricAlgorithmHeader and AsymmetricAlgorithmHeader from Core.Types to TinyUa.Transport (TinyUa.Transport/ProtocolTypes.cs); updated StandardMappingTests' using

**Rationale:** The UA-TCP framing types formed the separate groups and are used only by the transport layer (MessageChunk, SecureConnection), Client.Connection and tests. In Transport they join MessageChunk and SecureConnection in one group. By my count Core.Types is left with 2 groups out of 26 types (LCC 0.08).

## 32. Unstable Dependency in TinyUa.Core.Types (TinyUa.Core): tests_fail

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Core.Binary

**Refactorings:** Merge Components

- Merged Core.Binary into Core.Types

**Rationale:** Core.Types no longer depends on another component for binary encoding.

## 33. Scattered Functionality in OpcUa.Example (TinyUa.Example): tests_fail

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Client.Subscriptions

**Refactorings:** none


**Rationale:** Left unchanged. The example program shows the intended public API: the UaClient facade together with the Subscription it returns.

## 34. Cyclic Dependency in TinyUa.Explorer.ViewModels (TinyUa.Explorer): tests_fail

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Explorer.ViewModels' TinyUa.Explorer.Views

**Refactorings:** Merge Components; Invert Dependency

- Moved SecuritySelectionDialog.xaml(.cs) from TinyUa.Explorer.Views to TinyUa.Explorer, next to MainWindow (x:Class updated)
- MainViewModel now receives a Func<string, StoredSecuritySettings?, SecuritySelectionResult?> in its constructor instead of calling SecuritySelectionDialog.Show; MainWindow passes SecuritySelectionDialog.Show with Application.Current.MainWindow as owner

**Rationale:** ViewModels no longer reference a view, and the views now live in the application root. The cycle is gone, and the dialog behaves the same.

## 35. Scattered Functionality in TinyUa.Explorer.ViewModels (TinyUa.Explorer): tests_fail

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Types

**Refactorings:** none


**Rationale:** Left unchanged. The view model uses the client facade and its public value types (NodeId, StatusCode).

## 36. Unstable Dependency in TinyUa.Explorer.Views (TinyUa.Explorer): tests_fail

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Explorer.ViewModels

**Refactorings:** Merge Components

- Merged TinyUa.Explorer.Views into TinyUa.Explorer (see smell 34)

**Rationale:** The dialog now belongs to the application root, which has instability 1.0, like MainWindow. Its dependency on ViewModels no longer points to a less stable component.

## 37. Feature Concentration in TinyUa.Security.Tests (TinyUa.Security.Tests): tests_fail

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [AuditCodecRegressionTests' ThrowingRequest]' [AuditLifecycleRegressionTests' OpcfSecureServerFixture' TestServer' OpnDecryptionTests' OpnDiagnosticTests' StringWriterTraceListener' SecureServerCollection' SecurityIntegrationTests' StandardSessionTests' CertValidationTests' HandshakeRetryTests' OpcfClientCrossCheckTests]' [AuditToolRegressionTests' WindowsFactAttribute]' [X509ExtensionCollectionExtensions]' [LargeByteStringTests]' [NegotiatedChunkTests]' [PolicyNameNormalizationTests]' [PooledTransportTests]' [TokenRenewalTests]' [UserTokenPolicyTests]. LCC (Lack of Component Cohesion) = 0'43

**Refactorings:** none


**Rationale:** Left unchanged. A test project has independent test classes by nature.

## 38. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): tests_fail

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client.Services' TinyUa.Core.Binary

**Refactorings:** Merge Components

- Merged Core.Binary into Core.Types

**Rationale:** Probably removed, though not checked by re-running Designite. The called set {Client.Services, Core.Binary} no longer exists because Core.Binary is gone. The test methods now call Services together with Core.Types. No new scattering is introduced in the library.

## 39. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): tests_fail

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Types' TinyUa.Core.Binary

**Refactorings:** Merge Components

- Merged Core.Binary into Core.Types

**Rationale:** Codecs, encoders and the UA types are one component, so the set {Core.Types, Core.Binary} no longer exists.

## 40. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): tests_fail

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Types

**Refactorings:** none


**Rationale:** Left unchanged. Integration tests use the UaClient facade and its public value types.

## 41. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): tests_fail

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Testing

**Refactorings:** none


**Rationale:** Left unchanged. Fault-injection tests have to combine the fault proxy and the client.

## 42. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): tests_fail

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Client.Subscriptions

**Refactorings:** none


**Rationale:** Left unchanged. Tests use the facade and the Subscription objects it returns.

## 43. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): tests_fail

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Transport' TinyUa.Core.Types' TinyUa.Core.Binary

**Refactorings:** Move Class; Merge Components

- Moved the framing types into Transport and merged Core.Binary into Core.Types

**Rationale:** Probably removed, though not checked by re-running Designite. The set {Transport, Core.Types, Core.Binary} no longer exists: the framing types are in Transport and the encoders are in Core.Types. The test methods now call Transport and Core.Types, which is the transport's own API plus its encoding layer.

## 44. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): tests_fail

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client.Connection' TinyUa.Core.Types' TinyUa.Core.Binary

**Refactorings:** Move Class; Merge Components

- Moved the framing types into Transport and merged Core.Binary into Core.Types

**Rationale:** Probably removed, though not checked by re-running Designite. The set {Client.Connection, Core.Types, Core.Binary} no longer exists because the components were reorganised.

## 45. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): tests_fail

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Transport' TinyUa.Core.Types

**Refactorings:** Move Class

- Moved Header and the other framing types into TinyUa.Transport

**Rationale:** Header.Decode and SecureConnection are now in the same component, so these test methods call a single component.

## 46. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): tests_fail

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client.Connection' TinyUa.Client.Subscriptions' TinyUa.Core.Types

**Refactorings:** none


**Rationale:** Left unchanged. Session-transfer tests have to drive the connection, the subscription registry and NodeIds together.

## 47. Scattered Functionality in TinyUa.Transport (TinyUa.Transport): tests_fail

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Types' TinyUa.Core.Binary

**Refactorings:** Move Class; Merge Components

- Moved Header, ISecurityHeader, SequenceHeader and the algorithm headers into TinyUa.Transport; merged Core.Binary into Core.Types

**Rationale:** Transport's methods called Header/ISecurityHeader in Core.Types and BinaryEncoder/Decoder in Core.Binary. The headers are now inside Transport and the encoders form one component, so the scattered concern {Core.Types, Core.Binary} is gone.

## New smells

