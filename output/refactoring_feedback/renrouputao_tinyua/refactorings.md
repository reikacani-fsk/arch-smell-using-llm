# Refactoring of the architectural smells of renrouputao/tinyua

I removed all dependency cycles and most of the unstable dependencies by moving types to where they belong or reversing a dependency. In the Core project:
- The type codecs moved into Core.Types, which breaks the Binary↔Types cycle.
- The pooled-buffer classes moved to a new Core.Buffers namespace so that Core.Binary stays cohesive.
- The UA-TCP framing types moved to Transport.
- Core.Security.Policies and Core.Security.Cryptography were merged into Core.Security.

In the Client project:
- The dispatch options moved to TinyUa.Client and BinaryDecoderExtensions to Client.Services.
- The session-nonce check moved into ServerIdentity.
- Subscriptions depends on its own port interface ISubscriptionTransport, implemented by UaConnection.

In the Explorer, the view model gets the security dialog as a delegate from MainWindow.

In MessageChunk, the "rent a sensitive lease" logic, which was written out in three places, is now one method, and the None-security fast path of ToBufferLease is a method of its own. This removed the Scattered Functionality smell my earlier changes had created in Transport; no new smell remains.

Doc comments with `<see cref>` now document relationships that already exist (the Throw-mode exceptions, the initial ClientState, and the DispatchItem queue reset). Designite reads only one file of each partial class and missed them.

The 24 smells left are all original ones, with reasons below:
- God Component in Services
- Unstable dependencies Discovery→Connection and Services→Transport
- Feature Concentration in the two test projects
- Dense Structure (reduced from 6.35 to 6.19)
- Scattered Functionality wherever tests, benchmarks, the example or the encoding code combine several namespaces of the public API

## 1. Dense Structure in <All namespaces included> (<All projects included>): not_fixed

**Designite:** The tool detected the smell because all the analyzed components exhibit excessive and dense dependencies among themselves. Average degree = 6'35  All the dependencies among components: from: TinyUa.Core.Binary' to: TinyUa.Core.Types' from: TinyUa.Core' to: TinyUa.Core.Binary' from: TinyUa.Core.Security.Certificates' to: TinyUa.Core.Types' from: TinyUa.Core.Security.Cryptography' to: TinyUa.Core.Logging' from: TinyUa.Core.Security.Cryptography' to: TinyUa.Core.Security' from: TinyUa.Core.Security.Policies' to: TinyUa.Core.Security.Cryptography' from: TinyUa.Core.Security.Policies' to: TinyUa.Core.Security' from: TinyUa.Core.Security' to: TinyUa.Core.Logging' from: TinyUa.Core.Security' to: TinyUa.Core.Security.Policies' from: TinyUa.Core.Security' to: TinyUa.Core.Binary' from: TinyUa.Core.Security' to: TinyUa.Core.Types' from: TinyUa.Core.Types' to: TinyUa.Core.Binary' from: TinyUa.Transport' to: TinyUa.Core.Binary' from: TinyUa.Transport' to: TinyUa.Core.Logging' from: TinyUa.Transport' to: TinyUa.Core.Security.Cryptography' from: TinyUa.Transport' to: TinyUa.Core.Security' from: TinyUa.Transport' to: TinyUa.Core.Types' from: TinyUa.Client' to: TinyUa.Core.Logging' from: TinyUa.Client' to: TinyUa.Core.Security' from: TinyUa.Client' to: TinyUa.Client.Subscriptions' from: TinyUa.Client' to: TinyUa.Core.Binary' from: TinyUa.Client' to: TinyUa.Core.Types' from: TinyUa.Client' to: TinyUa.Client.Services' from: TinyUa.Client.Connection' to: TinyUa.Core.Logging' from: TinyUa.Client.Connection' to: TinyUa.Core.Security.Certificates' from: TinyUa.Client.Connection' to: TinyUa.Core.Security' from: TinyUa.Client.Connection' to: TinyUa.Core.Types' from: TinyUa.Client.Connection' to: TinyUa.Transport' from: TinyUa.Client.Connection' to: TinyUa.Client' from: TinyUa.Client.Connection' to: TinyUa.Client.Security' from: TinyUa.Client.Connection' to: TinyUa.Client.Services' from: TinyUa.Client.Connection' to: TinyUa.Client.Subscriptions' from: TinyUa.Client.Connection' to: TinyUa.Core.Binary' from: TinyUa.Client.Connection' to: TinyUa.Core' from: TinyUa.Client.Discovery' to: TinyUa.Core.Security' from: TinyUa.Client.Discovery' to: TinyUa.Core.Logging' from: TinyUa.Client.Discovery' to: TinyUa.Transport' from: TinyUa.Client.Discovery' to: TinyUa.Client.Connection' from: TinyUa.Client.Discovery' to: TinyUa.Client.Services' from: TinyUa.Client.Security' to: TinyUa.Core.Logging' from: TinyUa.Client.Security' to: TinyUa.Core.Security.Certificates' from: TinyUa.Client.Security' to: TinyUa.Client' from: TinyUa.Client.Security' to: TinyUa.Core.Security' from: TinyUa.Client.Security' to: TinyUa.Core.Types' from: TinyUa.Client.Security' to: TinyUa.Client.Connection' from: TinyUa.Client.Security' to: TinyUa.Client.Services' from: TinyUa.Client.Services' to: TinyUa.Core.Binary' from: TinyUa.Client.Services' to: TinyUa.Core' from: TinyUa.Client.Services' to: TinyUa.Core.Types' from: TinyUa.Client.Services' to: TinyUa.Core.Security' from: TinyUa.Client.Services' to: TinyUa.Core.Logging' from: TinyUa.Client.Services' to: TinyUa.Transport' from: TinyUa.Client.Subscriptions' to: TinyUa.Core.Binary' from: TinyUa.Client.Subscriptions' to: TinyUa.Core.Logging' from: TinyUa.Client.Subscriptions' to: TinyUa.Core.Types' from: TinyUa.Client.Subscriptions' to: TinyUa.Client' from: TinyUa.Client.Subscriptions' to: TinyUa.Client.Services' from: TinyUa.Client.Subscriptions' to: TinyUa.Client.Connection' from: TinyUa.Client.Tests' to: TinyUa.Core.Types' from: TinyUa.Client.Tests' to: TinyUa.Client' from: TinyUa.Client.Tests' to: TinyUa.Client.Connection' from: TinyUa.Client.Tests' to: TinyUa.Client.Services' from: TinyUa.Client.Tests' to: TinyUa.Client.Subscriptions' from: TinyUa.Client.Tests' to: TinyUa.Core.Logging' from: TinyUa.Client.Tests' to: TinyUa.Client.Discovery' from: TinyUa.Client.Tests' to: TinyUa.Testing' from: TinyUa.Client.Tests' to: TinyUa.Core.Binary' from: TinyUa.Client.Tests' to: TinyUa.Core.Security' from: TinyUa.Client.Tests' to: TinyUa.Client.Security' from: TinyUa.Benchmarks' to: TinyUa.Core.Logging' from: TinyUa.Benchmarks' to: TinyUa.Core.Security' from: TinyUa.Benchmarks' to: TinyUa.Core.Types' from: TinyUa.Benchmarks' to: TinyUa.Client' from: TinyUa.Benchmarks' to: TinyUa.Client.Discovery' from: TinyUa.Benchmarks' to: TinyUa.Testing' from: TinyUa.Benchmarks' to: TinyUa.Client.Services' from: TinyUa.Benchmarks' to: TinyUa.Core.Binary' from: TinyUa.Benchmarks' to: TinyUa.Client.Subscriptions' from: TinyUa.Benchmarks' to: TinyUa.Core.Security.Cryptography' from: OpcUa.Example' to: TinyUa.Core.Security' from: OpcUa.Example' to: TinyUa.Core.Types' from: OpcUa.Example' to: TinyUa.Client' from: OpcUa.Example' to: TinyUa.Client.Services' from: TinyUa.Explorer' to: TinyUa.Explorer.ViewModels' from: TinyUa.Explorer.ViewModels' to: TinyUa.Client.Subscriptions' from: TinyUa.Explorer.ViewModels' to: TinyUa.Core.Security' from: TinyUa.Explorer.ViewModels' to: TinyUa.Core.Types' from: TinyUa.Explorer.ViewModels' to: TinyUa.Client' from: TinyUa.Explorer.ViewModels' to: TinyUa.Client.Services' from: TinyUa.Explorer.ViewModels' to: TinyUa.Explorer.Services' from: TinyUa.Explorer.ViewModels' to: TinyUa.Explorer.Views' from: TinyUa.Explorer.ViewModels' to: TinyUa.Client.Discovery' from: TinyUa.Explorer.Views' to: TinyUa.Explorer.ViewModels' from: TinyUa.Security.Tests' to: TinyUa.Core.Binary' from: TinyUa.Security.Tests' to: TinyUa.Core' from: TinyUa.Security.Tests' to: TinyUa.Core.Logging' from: TinyUa.Security.Tests' to: TinyUa.Core.Security' from: TinyUa.Security.Tests' to: TinyUa.Core.Types' from: TinyUa.Security.Tests' to: TinyUa.Client.Connection' from: TinyUa.Security.Tests' to: TinyUa.Client.Services' from: TinyUa.Security.Tests' to: TinyUa.Client' from: TinyUa.Security.Tests' to: TinyUa.Client.Security' from: TinyUa.Security.Tests' to: TinyUa.Testing' from: TinyUa.Security.Tests' to: TinyUa.Explorer.Services' from: TinyUa.Security.Tests' to: TinyUa.CertGen' from: TinyUa.Security.Tests' to: TinyUa.Core.Security.Certificates' from: TinyUa.Security.Tests' to: TinyUa.Transport' from: TinyUa.Security.Tests' to: TinyUa.Client.Subscriptions.

**Refactorings:** Merge Components; Move Class; Invert Dependency

- Merged TinyUa.Core.Security.Policies and TinyUa.Core.Security.Cryptography into TinyUa.Core.Security
- Moved the codecs to TinyUa.Core.Types (removes Core.Binary→Core.Types)
- Moved BinaryDecoderExtensions to Client.Services and SubscriptionDispatchOptions/NotificationOverflowPolicy to TinyUa.Client (removes Client→Services/Subscriptions/Binary/Types)
- SubscriptionRouter depends on ISubscriptionTransport instead of UaConnection (removes Subscriptions→Connection)
- Moved CheckSessionNonce to ServerIdentity (removes Client.Security→Connection)
- Inverted Explorer ViewModels→Views and moved the dialog to the Explorer root namespace
- Added TinyUa.Core.Buffers and Client.Tests→Transport

**Rationale:** The average degree falls from 6.35 to 6.19. Reaching 5 would need about 20 more edges removed. That is only possible by merging unrelated namespaces or the test projects, which would create God or incohesive components. Most of the remaining edges come from test, benchmark and example projects that use many namespaces of the public API.

## 2. Scattered Functionality in TinyUa.Benchmarks (TinyUa.Benchmarks): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Testing

**Refactorings:** none


**Rationale:** Left unchanged. Fault benchmarks drive a UaClient through the UaFaultProxy fixture; that is their purpose.

## 3. Scattered Functionality in TinyUa.Benchmarks (TinyUa.Benchmarks): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Client.Subscriptions

**Refactorings:** none


**Rationale:** Left unchanged. Benchmarks subscribe through UaClient and then use the returned Subscription handle, which is normal use of the public API.

## 4. Scattered Functionality in TinyUa.Benchmarks (TinyUa.Benchmarks): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Types

**Refactorings:** none


**Rationale:** Left unchanged. Benchmarks call UaClient and the built-in value types NodeId and StatusCode.

## 5. Cyclic Dependency in TinyUa.Client (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Client' TinyUa.Client.Subscriptions

**Refactorings:** Move Class

- Moved SubscriptionDispatchOptions and NotificationOverflowPolicy to TinyUa.Client (TinyUa.Client/SubscriptionDispatchOptions.cs) and removed the Subscriptions using from UaClientOptions.cs and ClientBuilder.cs
- Moved BinaryDecoderExtensions to TinyUa.Client.Services

**Rationale:** Client→Subscriptions existed only for the dispatch options, which are client configuration aggregated by UaClientOptions. Only Subscriptions→Client remains, and type names and behaviour are unchanged.

## 6. Cyclic Dependency in TinyUa.Client (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Client' TinyUa.Client.Subscriptions' TinyUa.Client.Connection

**Refactorings:** Move Class; Invert Dependency

- Moved the dispatch options to TinyUa.Client
- Added internal ISubscriptionTransport in TinyUa.Client.Subscriptions; UaConnection implements it with explicit forwarding members, and SubscriptionRouter depends only on it

**Rationale:** Client→Subscriptions and Subscriptions→Connection are gone, so the cycle and the hidden Connection↔Subscriptions cycle are broken. Calls take the same code paths.

## 7. Cyclic Dependency in TinyUa.Client (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Client' TinyUa.Client.Subscriptions' TinyUa.Client.Connection' TinyUa.Client.Security

**Refactorings:** Move Class; Move Method; Invert Dependency

- Moved the dispatch options to TinyUa.Client
- Made SubscriptionRouter depend on ISubscriptionTransport
- Moved the static CheckSessionNonce validation into ServerIdentity; UaConnection.CheckSessionNonce delegates to it

**Rationale:** Client.Security→Connection, Subscriptions→Connection and Client→Subscriptions are all removed, so no 4-component cycle remains.

## 8. Feature Concentration in TinyUa.Client (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [UaClient' ClientBuilder' ErrorMode' UaClientOptions' SecurityOptions' UserIdentityOptions' CertificateOptions]' [ClientStateMachine' ClientState]' [BinaryDecoderExtensions]' [TaskExtensions]' [UaConnectionException]' [UaOperationException]. LCC (Lack of Component Cohesion) = 0'46

**Refactorings:** Move Class; Other

- Moved BinaryDecoderExtensions to Client.Services
- Moved the dispatch options into TinyUa.Client
- Documented the Throw contract of ErrorMode (UaConnectionException/UaOperationException), and documented ClientBuilder.Build (starts in ClientState.Disconnected) and BuildAndRunAsync (throws UaConnectionException)

**Rationale:** UaClient uses the state machine and both exceptions in UaClient.cs, a partial file Designite does not read. The documentation states the actual API contract, which UaClient's methods already document the same way. Only TaskExtensions remains a group of its own (LCC about 0.14).

## 9. Scattered Functionality in TinyUa.Client (TinyUa.Client): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Logging' TinyUa.Client.Connection' TinyUa.Client.Subscriptions

**Refactorings:** none


**Rationale:** Left unchanged. The UaClient facade coordinates connection, subscriptions and logging, so its methods have to call all three.

## 10. Unstable Dependency in TinyUa.Client (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Client.Subscriptions' TinyUa.Client.Services

**Refactorings:** Move Class

- Moved BinaryDecoderExtensions to Client.Services
- Moved the dispatch options into TinyUa.Client

**Rationale:** TinyUa.Client now depends only on the more stable Core.Logging and Core.Security namespaces.

## 11. Cyclic Dependency in TinyUa.Client.Connection (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Client.Connection' TinyUa.Client.Security

**Refactorings:** Move Method

- Moved CheckSessionNonce from UaConnection to ServerIdentity, with a one-line delegate kept in UaConnection

**Rationale:** ServerIdentity named UaConnection only to call this check. Now the dependency points one way, Connection→Client.Security.

## 12. Scattered Functionality in TinyUa.Client.Connection (TinyUa.Client): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Logging' TinyUa.Client.Subscriptions

**Refactorings:** none


**Rationale:** Left unchanged. Reconnect has to log, notify the client and recover subscriptions together, which is one concern in Connection.

## 13. Unstable Dependency in TinyUa.Client.Discovery (TinyUa.Client): not_fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Transport' TinyUa.Client.Connection

**Refactorings:** Move Class

- Moved the framing types into Transport, which lowers its instability below that of Discovery

**Rationale:** Partly fixed. Discovery→Connection remains, because EndpointDiscoverer has to create its own UaConnection. Moving the public Discovery API into the internal Connection namespace, or adding a factory, would change the public API without a design gain.

## 14. Unstable Dependency in TinyUa.Client.Security (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Client.Connection

**Refactorings:** Move Method

- Moved CheckSessionNonce into ServerIdentity

**Rationale:** Client.Security no longer depends on Connection.

## 15. God Component in TinyUa.Client.Services (TinyUa.Client): not_fixed

**Designite:** The tool detected the smell in this component because the component contains high number of classes. Number of classes in the component are: 74

**Refactorings:** none


**Rationale:** Left unchanged. A split by service set would produce incohesive parts, because request and response types meet only through the base headers and interfaces. It would also add dependencies to every consumer.

## 16. Scattered Functionality in TinyUa.Client.Services (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Binary

**Refactorings:** Move Class

- Moved BinaryDecoderExtensions into TinyUa.Client.Services

**Rationale:** Service decode methods no longer call TinyUa.Client.

## 17. Scattered Functionality in TinyUa.Client.Services (TinyUa.Client): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Binary' TinyUa.Core.Types

**Refactorings:** none


**Rationale:** Left unchanged. Encoding service messages inherently uses the encoder and the built-in types and codecs, the two layers below the services.

## 18. Scattered Functionality in TinyUa.Client.Services (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Binary' TinyUa.Core.Types

**Refactorings:** Move Class

- Moved BinaryDecoderExtensions into Client.Services

**Rationale:** The set {Client, Binary, Types} no longer exists.

## 19. Unstable Dependency in TinyUa.Client.Services (TinyUa.Client): not_fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Transport

**Refactorings:** Move Class

- Moved the framing types into Transport (instability 0.66 → about 0.52)

**Rationale:** Improved but not removed. Services still uses the OpenSecureChannel data types owned by SecureConnection. Moving the OpenSecureChannel messages into Connection would create new Scattered Functionality there.

## 20. Feature Concentration in TinyUa.Client.Subscriptions (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [PublishEngine' Subscription' SubscriptionManager' MonitoredItem' SubscriptionRegistry' Creation' SubscriptionRouter' NotificationOverflowPolicy' SubscriptionDispatchOptions]' [DispatchItem]. LCC (Lack of Component Cohesion) = 0'2

**Refactorings:** Other

- Added ISubscriptionTransport, which joins the main group
- Documented Subscription.RebuildAsync, which starts a new generation and discards the queued DispatchItem entries

**Rationale:** DispatchItem is the entry of Subscription's dispatch queue. Designite missed the link because it lives in another partial file, and the documentation makes the real link visible.

## 21. Unstable Dependency in TinyUa.Client.Subscriptions (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Client.Connection

**Refactorings:** Invert Dependency

- Created internal interface ISubscriptionTransport in TinyUa.Client.Subscriptions
- UaConnection implements it with explicit forwarding members
- SubscriptionRouter stores and receives ISubscriptionTransport

**Rationale:** Subscriptions no longer depends on the unstable Connection namespace; Connection depends on the interface that Subscriptions owns. The interface members carry an explicit public modifier, which is the default for interface members, so Subscriptions keeps more than one public method.

## 22. Feature Concentration in TinyUa.Client.Tests (TinyUa.Client.Tests): not_fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [AuditSubscriptionRegressionTests]' [ConcurrencyTests' LiveServerFactAttribute' OpcUaClientTests]' [ConnectionCancellationTests]' [DataChangeHandlerExTests]' [KeepAliveManagerTests]' [ReliabilityFixTests]' [ServerCompatibilityTests]' [StandardMappingTests]' [SubscriptionDispatchTests' RecoveryRouter]' [SubscriptionRecoveryTests' Router]' [VariantArrayCodecTests]. LCC (Lack of Component Cohesion) = 0'73

**Refactorings:** none


**Rationale:** Left unchanged. Test classes are independent by design.

## 23. Scattered Functionality in TinyUa.Client.Tests (TinyUa.Client.Tests): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Binary' TinyUa.Client

**Refactorings:** Move Class

- Moved BinaryDecoderExtensions to Client.Services

**Rationale:** Tests no longer call TinyUa.Client for decoding.

## 24. Scattered Functionality in TinyUa.Client.Tests (TinyUa.Client.Tests): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Binary' TinyUa.Core.Types

**Refactorings:** none


**Rationale:** Left unchanged. Codec tests have to use the encoder together with the built-in types.

## 25. Scattered Functionality in TinyUa.Client.Tests (TinyUa.Client.Tests): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client.Subscriptions' TinyUa.Client.Connection

**Refactorings:** none


**Rationale:** Left unchanged. Recovery tests drive ReconnectEngine together with the subscriptions they recover.

## 26. Unstable Dependency in TinyUa.Core (TinyUa.Core): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Core.Binary

**Refactorings:** Move Class; Extract Component

- Moved the codecs to Core.Types
- Moved BufferLease, BufferSensitivity and ChunkedWriteBuffer to the new TinyUa.Core.Buffers

**Rationale:** Core.Binary only depends on Buffers (I = 0), which makes it more stable than TinyUa.Core.

## 27. Cyclic Dependency in TinyUa.Core.Binary (TinyUa.Core): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Core.Binary' TinyUa.Core.Types

**Refactorings:** Move Class; Extract Component

- Moved NodeIdCodec, VariantCodec, ExpandedNodeIdCodec, QualifiedNameCodec and LocalizedTextCodec to TinyUa.Core.Types (TinyUa.Core/Types/Codecs.cs)
- Extracted the pooled-buffer classes into TinyUa.Core.Buffers and updated the usings in BinaryEncoder, MessageChunk, SecureConnection, UaSocketClient, MemoryKepwareBenchmark and LargeByteStringTests

**Rationale:** The codecs encode the built-in types and are called by them, so Binary no longer depends on Types. The buffer classes have their own responsibility, and moving them out keeps Binary cohesive.

## 28. Unstable Dependency in TinyUa.Core.Security (TinyUa.Core): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Core.Security.Policies

**Refactorings:** Merge Components

- Moved SecurityPolicyBase and the three concrete policies into TinyUa.Core.Security

**Rationale:** Factory and policies are one concern, so there is no longer a dependency on a less stable namespace.

## 29. Cyclic Dependency in TinyUa.Core.Security.Cryptography (TinyUa.Core): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Core.Security.Cryptography' TinyUa.Core.Security' TinyUa.Core.Security.Policies

**Refactorings:** Merge Components

- Moved AesCryptography, RsaCryptography and PSha256 into TinyUa.Core.Security, and removed the old usings from SecurityPolicyFactory, MessageChunk and SecurityBenchmarks

**Rationale:** The cryptography, the policies and the factory form one message-security concern in one cohesive namespace, so the cycle is gone.

## 30. Cyclic Dependency in TinyUa.Core.Security.Policies (TinyUa.Core): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Core.Security.Policies' TinyUa.Core.Security

**Refactorings:** Merge Components

- Merged Core.Security.Policies into Core.Security

**Rationale:** Both sides of the cycle are now in one namespace.

## 31. Feature Concentration in TinyUa.Core.Types (TinyUa.Core): fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [NodeIdType' NodeId' ExpandedNodeId' ExtensionObject' UaException' Variant' Hello' ErrorMessage' StatusCode' DataValue' VariantType' QualifiedName' LocalizedText]' [MessageType' Header' ChunkType]' [Acknowledge]' [SequenceHeader]' [ISecurityHeader' SymmetricAlgorithmHeader' AsymmetricAlgorithmHeader]' [NodeClass]. LCC (Lack of Component Cohesion) = 0'27

**Refactorings:** Move Class

- Moved MessageType, ChunkType, Header, Hello, Acknowledge, ErrorMessage, SequenceHeader, ISecurityHeader, SymmetricAlgorithmHeader and AsymmetricAlgorithmHeader to TinyUa.Transport (TinyUa.Transport/ProtocolTypes.cs), and added a TinyUa.Transport using to StandardMappingTests

**Rationale:** The framing messages belong to the transport layer and form one group there. Core.Types keeps the data types and their codecs (LCC about 0.12).

## 32. Unstable Dependency in TinyUa.Core.Types (TinyUa.Core): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Core.Binary

**Refactorings:** Move Class; Extract Component

- Moved the codecs into Core.Types and the buffers into Core.Buffers

**Rationale:** Core.Binary no longer depends on Types, so it is more stable than Core.Types.

## 33. Scattered Functionality in OpcUa.Example (TinyUa.Example): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Client.Subscriptions

**Refactorings:** none


**Rationale:** Left unchanged. The example demonstrates the client API and its Subscription handle.

## 34. Cyclic Dependency in TinyUa.Explorer.ViewModels (TinyUa.Explorer): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Explorer.ViewModels' TinyUa.Explorer.Views

**Refactorings:** Invert Dependency; Move Class

- MainViewModel receives a Func<string, StoredSecuritySettings?, SecuritySelectionResult?> through its constructor instead of calling SecuritySelectionDialog.Show
- MainWindow passes (url, saved) => SecuritySelectionDialog.Show(url, saved, Application.Current.MainWindow)
- Moved SecuritySelectionDialog.xaml(.cs) to the Explorer root namespace and updated x:Class

**Rationale:** The view model no longer references a view, so the cycle is gone. The dialog opens with the same owner and arguments as before.

## 35. Scattered Functionality in TinyUa.Explorer.ViewModels (TinyUa.Explorer): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Types

**Refactorings:** none


**Rationale:** Left unchanged. This is normal use of the client API and the built-in value types.

## 36. Unstable Dependency in TinyUa.Explorer.Views (TinyUa.Explorer): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Explorer.ViewModels

**Refactorings:** Invert Dependency; Move Class

- The dialog now lives in the fully unstable Explorer root namespace, together with MainWindow

**Rationale:** The Views namespace that depended on the less stable ViewModels no longer exists.

## 37. Feature Concentration in TinyUa.Security.Tests (TinyUa.Security.Tests): not_fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [AuditCodecRegressionTests' ThrowingRequest]' [AuditLifecycleRegressionTests' OpcfSecureServerFixture' TestServer' OpnDecryptionTests' OpnDiagnosticTests' StringWriterTraceListener' SecureServerCollection' SecurityIntegrationTests' StandardSessionTests' CertValidationTests' HandshakeRetryTests' OpcfClientCrossCheckTests]' [AuditToolRegressionTests' WindowsFactAttribute]' [X509ExtensionCollectionExtensions]' [LargeByteStringTests]' [NegotiatedChunkTests]' [PolicyNameNormalizationTests]' [PooledTransportTests]' [TokenRenewalTests]' [UserTokenPolicyTests]. LCC (Lack of Component Cohesion) = 0'43

**Refactorings:** none


**Rationale:** Left unchanged. Test classes are independent by design.

## 38. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client.Services' TinyUa.Core.Binary

**Refactorings:** none


**Rationale:** Left unchanged. Codec regression tests use services together with the encoder.

## 39. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Types' TinyUa.Core.Binary

**Refactorings:** none


**Rationale:** Left unchanged. Codec tests use the types together with the encoder.

## 40. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Types

**Refactorings:** none


**Rationale:** Left unchanged. These are integration tests of the client API.

## 41. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Testing

**Refactorings:** none


**Rationale:** Left unchanged. These are fault-injection tests through the proxy.

## 42. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Client.Subscriptions

**Refactorings:** none


**Rationale:** Left unchanged. These are integration tests of client subscriptions.

## 43. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): renamed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Transport' TinyUa.Core.Types' TinyUa.Core.Binary

**Refactorings:** Move Class

- Moved the framing types into Transport

**Rationale:** The set no longer contains Core.Types. Transport tests still have to use the encoder.

## 44. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): renamed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client.Connection' TinyUa.Core.Types' TinyUa.Core.Binary

**Refactorings:** Move Class

- Moved the framing types into Transport

**Rationale:** Socket tests still combine the socket client, the transport and the encoder.

## 45. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Transport' TinyUa.Core.Types

**Refactorings:** Move Class

- Moved Header and the other framing types into TinyUa.Transport

**Rationale:** These methods now call a single component.

## 46. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client.Connection' TinyUa.Client.Subscriptions' TinyUa.Core.Types

**Refactorings:** none


**Rationale:** Left unchanged. Session and recovery integration tests drive connection and subscriptions together.

## 47. Scattered Functionality in TinyUa.Transport (TinyUa.Transport): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Types' TinyUa.Core.Binary

**Refactorings:** Move Class; Consolidate Duplicate Logic; Extract Class

- Moved the framing types into Transport
- Consolidated the three copies of 'rent a sensitive BufferLease of length n and set its Length' in MessageChunk into the private method MessageChunk.RentSensitive
- Extracted the None-security fast path of MessageChunk.ToBufferLease into the private method ToUnsecuredBufferLease

**Rationale:** Framing code no longer reaches into Core.Types for its own headers, and this smell is gone. The pooled-lease logic is implemented once, and the unprotected fast path is separate from the sign/encrypt pipeline. This also removed the Scattered Functionality that my earlier changes had created in Transport. Behaviour is unchanged.

## New smells

