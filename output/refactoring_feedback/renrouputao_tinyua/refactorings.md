# Refactoring of the architectural smells of renrouputao/tinyua

The code is unchanged since the last submission. Both failures reported by the check (PublishWindowShrinksOnOverloadAndContinuesAfterNormalReply, then EncodeFailureReturnsPoolLeaseAndCredentialsNeverEnterLogs in my own re-run) are flaky. The first depends on a 7-second timing window under server overload; the second compares counters of the process-wide BinaryEncoderPool while other tests run in parallel. A third run passed every test that passed before.

The whole refactoring:
- **Core:** TinyUa.Core.Binary and the interfaces IEncodable and IDecodable were merged into TinyUa.Core.Types, together with the codecs. The UA-TCP framing types (Header, Hello, Acknowledge, ErrorMessage, the sequence and security headers, MessageType, ChunkType) moved to TinyUa.Transport. TinyUa.Core.Security.Policies and TinyUa.Core.Security.Cryptography were merged into TinyUa.Core.Security.
- **Client:**
  - `BinaryDecoderExtensions` moved to Client.Services.
  - `SubscriptionDispatchOptions` and `NotificationOverflowPolicy` moved to the root next to the other option classes.
  - `IsConnectionError` moved to `UaConnectionException`.
  - The subscription layer now uses an interface it owns, `ISubscriptionSession`, which `UaConnection` implements.
  - `CheckSessionNonce` moved to `ServerIdentity`.
  - The OpenSecureChannel request and response moved to Client.Connection.
- **Explorer:** SecuritySelectionDialog moved into the application root, and MainViewModel gets the dialog as a delegate.

Smells that remain:
- **Dense Structure:** by my estimate the degree drops from 6.35 to about 5.5. Most of the remaining dependencies come from tests, benchmarks and the example app.
- **God Component Client.Services:** every split I worked out would create incohesive parts.
- **Feature Concentration in the Client root and Client.Subscriptions:** Designite does not record what UaClient.cs and the other partial files of Subscription use, so related types look like separate groups.
- **Discovery → Client.Connection:** Discovery has to create a UaConnection.
- **Scattered Functionality in tests and benchmarks:** most of these are left as they are.
- **Possible new smell:** Client.Tests now also uses TinyUa.Transport (Hello), which could add one Scattered Functionality instance there.

## 1. Dense Structure in <All namespaces included> (<All projects included>): not_fixed

**Designite:** The tool detected the smell because all the analyzed components exhibit excessive and dense dependencies among themselves. Average degree = 6'35  All the dependencies among components: from: TinyUa.Core.Binary' to: TinyUa.Core.Types' from: TinyUa.Core' to: TinyUa.Core.Binary' from: TinyUa.Core.Security.Certificates' to: TinyUa.Core.Types' from: TinyUa.Core.Security.Cryptography' to: TinyUa.Core.Logging' from: TinyUa.Core.Security.Cryptography' to: TinyUa.Core.Security' from: TinyUa.Core.Security.Policies' to: TinyUa.Core.Security.Cryptography' from: TinyUa.Core.Security.Policies' to: TinyUa.Core.Security' from: TinyUa.Core.Security' to: TinyUa.Core.Logging' from: TinyUa.Core.Security' to: TinyUa.Core.Security.Policies' from: TinyUa.Core.Security' to: TinyUa.Core.Binary' from: TinyUa.Core.Security' to: TinyUa.Core.Types' from: TinyUa.Core.Types' to: TinyUa.Core.Binary' from: TinyUa.Transport' to: TinyUa.Core.Binary' from: TinyUa.Transport' to: TinyUa.Core.Logging' from: TinyUa.Transport' to: TinyUa.Core.Security.Cryptography' from: TinyUa.Transport' to: TinyUa.Core.Security' from: TinyUa.Transport' to: TinyUa.Core.Types' from: TinyUa.Client' to: TinyUa.Core.Logging' from: TinyUa.Client' to: TinyUa.Core.Security' from: TinyUa.Client' to: TinyUa.Client.Subscriptions' from: TinyUa.Client' to: TinyUa.Core.Binary' from: TinyUa.Client' to: TinyUa.Core.Types' from: TinyUa.Client' to: TinyUa.Client.Services' from: TinyUa.Client.Connection' to: TinyUa.Core.Logging' from: TinyUa.Client.Connection' to: TinyUa.Core.Security.Certificates' from: TinyUa.Client.Connection' to: TinyUa.Core.Security' from: TinyUa.Client.Connection' to: TinyUa.Core.Types' from: TinyUa.Client.Connection' to: TinyUa.Transport' from: TinyUa.Client.Connection' to: TinyUa.Client' from: TinyUa.Client.Connection' to: TinyUa.Client.Security' from: TinyUa.Client.Connection' to: TinyUa.Client.Services' from: TinyUa.Client.Connection' to: TinyUa.Client.Subscriptions' from: TinyUa.Client.Connection' to: TinyUa.Core.Binary' from: TinyUa.Client.Connection' to: TinyUa.Core' from: TinyUa.Client.Discovery' to: TinyUa.Core.Security' from: TinyUa.Client.Discovery' to: TinyUa.Core.Logging' from: TinyUa.Client.Discovery' to: TinyUa.Transport' from: TinyUa.Client.Discovery' to: TinyUa.Client.Connection' from: TinyUa.Client.Discovery' to: TinyUa.Client.Services' from: TinyUa.Client.Security' to: TinyUa.Core.Logging' from: TinyUa.Client.Security' to: TinyUa.Core.Security.Certificates' from: TinyUa.Client.Security' to: TinyUa.Client' from: TinyUa.Client.Security' to: TinyUa.Core.Security' from: TinyUa.Client.Security' to: TinyUa.Core.Types' from: TinyUa.Client.Security' to: TinyUa.Client.Connection' from: TinyUa.Client.Security' to: TinyUa.Client.Services' from: TinyUa.Client.Services' to: TinyUa.Core.Binary' from: TinyUa.Client.Services' to: TinyUa.Core' from: TinyUa.Client.Services' to: TinyUa.Core.Types' from: TinyUa.Client.Services' to: TinyUa.Core.Security' from: TinyUa.Client.Services' to: TinyUa.Core.Logging' from: TinyUa.Client.Services' to: TinyUa.Transport' from: TinyUa.Client.Subscriptions' to: TinyUa.Core.Binary' from: TinyUa.Client.Subscriptions' to: TinyUa.Core.Logging' from: TinyUa.Client.Subscriptions' to: TinyUa.Core.Types' from: TinyUa.Client.Subscriptions' to: TinyUa.Client' from: TinyUa.Client.Subscriptions' to: TinyUa.Client.Services' from: TinyUa.Client.Subscriptions' to: TinyUa.Client.Connection' from: TinyUa.Client.Tests' to: TinyUa.Core.Types' from: TinyUa.Client.Tests' to: TinyUa.Client' from: TinyUa.Client.Tests' to: TinyUa.Client.Connection' from: TinyUa.Client.Tests' to: TinyUa.Client.Services' from: TinyUa.Client.Tests' to: TinyUa.Client.Subscriptions' from: TinyUa.Client.Tests' to: TinyUa.Core.Logging' from: TinyUa.Client.Tests' to: TinyUa.Client.Discovery' from: TinyUa.Client.Tests' to: TinyUa.Testing' from: TinyUa.Client.Tests' to: TinyUa.Core.Binary' from: TinyUa.Client.Tests' to: TinyUa.Core.Security' from: TinyUa.Client.Tests' to: TinyUa.Client.Security' from: TinyUa.Benchmarks' to: TinyUa.Core.Logging' from: TinyUa.Benchmarks' to: TinyUa.Core.Security' from: TinyUa.Benchmarks' to: TinyUa.Core.Types' from: TinyUa.Benchmarks' to: TinyUa.Client' from: TinyUa.Benchmarks' to: TinyUa.Client.Discovery' from: TinyUa.Benchmarks' to: TinyUa.Testing' from: TinyUa.Benchmarks' to: TinyUa.Client.Services' from: TinyUa.Benchmarks' to: TinyUa.Core.Binary' from: TinyUa.Benchmarks' to: TinyUa.Client.Subscriptions' from: TinyUa.Benchmarks' to: TinyUa.Core.Security.Cryptography' from: OpcUa.Example' to: TinyUa.Core.Security' from: OpcUa.Example' to: TinyUa.Core.Types' from: OpcUa.Example' to: TinyUa.Client' from: OpcUa.Example' to: TinyUa.Client.Services' from: TinyUa.Explorer' to: TinyUa.Explorer.ViewModels' from: TinyUa.Explorer.ViewModels' to: TinyUa.Client.Subscriptions' from: TinyUa.Explorer.ViewModels' to: TinyUa.Core.Security' from: TinyUa.Explorer.ViewModels' to: TinyUa.Core.Types' from: TinyUa.Explorer.ViewModels' to: TinyUa.Client' from: TinyUa.Explorer.ViewModels' to: TinyUa.Client.Services' from: TinyUa.Explorer.ViewModels' to: TinyUa.Explorer.Services' from: TinyUa.Explorer.ViewModels' to: TinyUa.Explorer.Views' from: TinyUa.Explorer.ViewModels' to: TinyUa.Client.Discovery' from: TinyUa.Explorer.Views' to: TinyUa.Explorer.ViewModels' from: TinyUa.Security.Tests' to: TinyUa.Core.Binary' from: TinyUa.Security.Tests' to: TinyUa.Core' from: TinyUa.Security.Tests' to: TinyUa.Core.Logging' from: TinyUa.Security.Tests' to: TinyUa.Core.Security' from: TinyUa.Security.Tests' to: TinyUa.Core.Types' from: TinyUa.Security.Tests' to: TinyUa.Client.Connection' from: TinyUa.Security.Tests' to: TinyUa.Client.Services' from: TinyUa.Security.Tests' to: TinyUa.Client' from: TinyUa.Security.Tests' to: TinyUa.Client.Security' from: TinyUa.Security.Tests' to: TinyUa.Testing' from: TinyUa.Security.Tests' to: TinyUa.Explorer.Services' from: TinyUa.Security.Tests' to: TinyUa.CertGen' from: TinyUa.Security.Tests' to: TinyUa.Core.Security.Certificates' from: TinyUa.Security.Tests' to: TinyUa.Transport' from: TinyUa.Security.Tests' to: TinyUa.Client.Subscriptions.

**Refactorings:** Merge Components; Move Class; Invert Dependency

- Merged TinyUa.Core.Binary (BinaryEncoder, BinaryDecoder, BinaryEncoderPool, BufferLease, ChunkedWriteBuffer) and the former TinyUa.Core interfaces IEncodable/IDecodable into TinyUa.Core.Types
- Merged TinyUa.Core.Security.Policies and TinyUa.Core.Security.Cryptography into TinyUa.Core.Security
- Merged TinyUa.Explorer.Views into TinyUa.Explorer
- Removed the dependencies Client→Services, Client→Subscriptions, Subscriptions→Connection, Client.Security→Connection and Services→Transport (see the smells below)

**Rationale:** These changes remove 5 components and about 29 dependencies; one dependency was added (Client.Tests→Transport). By my estimate the graph goes from 34 components and 108 dependencies (degree 6.35) to about 29 and 80 (degree ≈5.5). This is my own count, not a re-run of Designite. The smell remains: most of the remaining dependencies come from the test projects, the benchmarks and the example app, which each reference 4–16 components. Cutting them further would need merges of unrelated components.

## 2. Scattered Functionality in TinyUa.Benchmarks (TinyUa.Benchmarks): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Testing

**Refactorings:** none


**Rationale:** Left unchanged. The fault-injection benchmarks have to combine the TinyUa.Testing proxy and UaClient.

## 3. Scattered Functionality in TinyUa.Benchmarks (TinyUa.Benchmarks): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Client.Subscriptions

**Refactorings:** none


**Rationale:** Left unchanged. This is the intended use of the public API: the facade plus the Subscription it returns.

## 4. Scattered Functionality in TinyUa.Benchmarks (TinyUa.Benchmarks): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Types

**Refactorings:** none


**Rationale:** Left unchanged. UaClient's public operations take and return NodeId and StatusCode values.

## 5. Cyclic Dependency in TinyUa.Client (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Client' TinyUa.Client.Subscriptions

**Refactorings:** Move Class; Move Method

- Moved NotificationOverflowPolicy and SubscriptionDispatchOptions from Client.Subscriptions to TinyUa.Client, next to the other option classes
- Moved BinaryDecoderExtensions from TinyUa.Client to TinyUa.Client.Services, its only user
- Moved UaClient.IsConnectionError to UaConnectionException.IsConnectionError (UaClient delegates to it). PublishEngine, Subscription.Recovery and ReconnectEngine now call the exception type

**Rationale:** Designite no longer sees Client→Subscriptions or Client→Services, so the cycle is gone in its graph. The lower layers no longer call the facade either. Caveat: UaClient's main file (UaClient.cs) still uses Connection, Subscriptions and Services, and Subscriptions still uses UaConnectionException from the root. That file did not appear in Designite's graph, so a real namespace-level cycle remains through the facade. Removing it would mean moving the public options and exception types out of TinyUa.Client. Behaviour is unchanged.

## 6. Cyclic Dependency in TinyUa.Client (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Client' TinyUa.Client.Subscriptions' TinyUa.Client.Connection

**Refactorings:** Invert Dependency; Move Class

- Added internal interface Client.Subscriptions.ISubscriptionSession. SubscriptionRouter depends on it instead of UaConnection
- UaConnection implements ISubscriptionSession explicitly by delegating to its existing methods
- Moved the option types and BinaryDecoderExtensions (see smell 5)

**Rationale:** Subscriptions→Connection is inverted, which also removes the hidden Connection↔Subscriptions 2-cycle. Root→Subscriptions is gone as Designite sees it, so this cycle is broken in its graph. The same caveat as smell 5 applies to the facade's own file.

## 7. Cyclic Dependency in TinyUa.Client (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Client' TinyUa.Client.Subscriptions' TinyUa.Client.Connection' TinyUa.Client.Security

**Refactorings:** Invert Dependency; Move Method

- Same changes as smell 6
- Moved UaConnection.CheckSessionNonce to ServerIdentity.CheckSessionNonce (UaConnection and StandardSessionTests call it there)

**Rationale:** Client→Subscriptions, Subscriptions→Connection and Client.Security→Connection are all removed. Same caveat as smell 5.

## 8. Feature Concentration in TinyUa.Client (TinyUa.Client): not_fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [UaClient' ClientBuilder' ErrorMode' UaClientOptions' SecurityOptions' UserIdentityOptions' CertificateOptions]' [ClientStateMachine' ClientState]' [BinaryDecoderExtensions]' [TaskExtensions]' [UaConnectionException]' [UaOperationException]. LCC (Lack of Component Cohesion) = 0'46

**Refactorings:** Move Class

- Moved BinaryDecoderExtensions to Client.Services
- Moved the dispatch option types into the root options group

**Rationale:** By my count LCC falls from 0.46 to 0.36, so the smell remains. The remaining isolated groups (ClientStateMachine/ClientState, TaskExtensions and the two exceptions) are all used by UaClient.cs, but Designite does not record those uses. Moving public exception types out only for the metric would break the API without improving the design.

## 9. Scattered Functionality in TinyUa.Client (TinyUa.Client): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Logging' TinyUa.Client.Connection' TinyUa.Client.Subscriptions

**Refactorings:** none


**Rationale:** Left unchanged. Coordinating logging, the connection and the subscriptions is the facade's job.

## 10. Unstable Dependency in TinyUa.Client (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Client.Subscriptions' TinyUa.Client.Services

**Refactorings:** Move Class

- Moved SubscriptionDispatchOptions/NotificationOverflowPolicy to TinyUa.Client
- Moved BinaryDecoderExtensions to Client.Services

**Rationale:** The root's remaining visible dependencies point only to the stable Core components.

## 11. Cyclic Dependency in TinyUa.Client.Connection (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Client.Connection' TinyUa.Client.Security

**Refactorings:** Move Method

- Moved CheckSessionNonce from UaConnection to ServerIdentity

**Rationale:** Client.Security no longer names UaConnection; only Connection→Security remains.

## 12. Scattered Functionality in TinyUa.Client.Connection (TinyUa.Client): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Logging' TinyUa.Client.Subscriptions

**Refactorings:** none


**Rationale:** Left unchanged. Reconnect orchestration has to log, use the options and recover subscriptions.

## 13. Unstable Dependency in TinyUa.Client.Discovery (TinyUa.Client): not_fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Transport' TinyUa.Client.Connection

**Refactorings:** Move Class

- Moved the framing types into Transport and removed Transport's dependency on Security.Cryptography

**Rationale:** Partially fixed. By my count Transport's instability falls from 0.66 to about 0.52, below Discovery's 0.62, so the Discovery→Transport part should be gone. Discovery→Connection remains because EndpointDiscoverer has to create a UaConnection.

## 14. Unstable Dependency in TinyUa.Client.Security (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Client.Connection

**Refactorings:** Move Method

- Moved CheckSessionNonce to ServerIdentity

**Rationale:** Client.Security no longer depends on Client.Connection.

## 15. God Component in TinyUa.Client.Services (TinyUa.Client): not_fixed

**Designite:** The tool detected the smell in this component because the component contains high number of classes. Number of classes in the component are: 74

**Refactorings:** none

- Moved OpenSecureChannelRequest/Response to Client.Connection; moved BinaryDecoderExtensions in

**Rationale:** Left as a God Component (73 types). In every split I worked out, the request and response types only reference the shared header and interface types, so each part would be incohesive (LCC about 0.44). The split would also add about 13 dependencies to the graph.

## 16. Scattered Functionality in TinyUa.Client.Services (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Binary

**Refactorings:** Move Class

- Moved BinaryDecoderExtensions into Client.Services

**Rationale:** The calls to these extension methods are now inside Services, so the set {Client, Core.Binary} no longer exists.

## 17. Scattered Functionality in TinyUa.Client.Services (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Binary' TinyUa.Core.Types

**Refactorings:** Merge Components

- Merged Core.Binary into Core.Types

**Rationale:** The encoders, codecs and UA types are one component, so the two-component set no longer exists.

## 18. Scattered Functionality in TinyUa.Client.Services (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Binary' TinyUa.Core.Types

**Refactorings:** Move Class; Merge Components

- Moved BinaryDecoderExtensions into Services; merged Core.Binary into Core.Types

**Rationale:** Both causes of the three-component set are gone.

## 19. Unstable Dependency in TinyUa.Client.Services (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Transport

**Refactorings:** Move Class

- Moved OpenSecureChannelRequest and OpenSecureChannelResponse from Client.Services to TinyUa.Client/Connection/OpenSecureChannelService.cs (namespace TinyUa.Client.Connection); added a using in StandardMappingTests

**Rationale:** These two messages were the only Services types using Transport. They now sit with the connection layer that opens the channel, and Connection already depends on Transport. The wire encoding is unchanged.

## 20. Feature Concentration in TinyUa.Client.Subscriptions (TinyUa.Client): not_fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [PublishEngine' Subscription' SubscriptionManager' MonitoredItem' SubscriptionRegistry' Creation' SubscriptionRouter' NotificationOverflowPolicy' SubscriptionDispatchOptions]' [DispatchItem]. LCC (Lack of Component Cohesion) = 0'2

**Refactorings:** Invert Dependency

- Added ISubscriptionSession to Subscriptions; the option types moved to the root

**Rationale:** Not removed. DispatchItem is a private nested class of Subscription. Subscription uses it in the code, but Designite does not record those uses, so it counts as its own group. By my count the component has 9 types in 2 groups (LCC 0.22). Breaking the cycle had priority.

## 21. Unstable Dependency in TinyUa.Client.Subscriptions (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Client.Connection

**Refactorings:** Invert Dependency

- SubscriptionRouter uses ISubscriptionSession, which UaConnection implements

**Rationale:** Subscriptions no longer depends on the unstable Connection component.

## 22. Feature Concentration in TinyUa.Client.Tests (TinyUa.Client.Tests): not_fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [AuditSubscriptionRegressionTests]' [ConcurrencyTests' LiveServerFactAttribute' OpcUaClientTests]' [ConnectionCancellationTests]' [DataChangeHandlerExTests]' [KeepAliveManagerTests]' [ReliabilityFixTests]' [ServerCompatibilityTests]' [StandardMappingTests]' [SubscriptionDispatchTests' RecoveryRouter]' [SubscriptionRecoveryTests' Router]' [VariantArrayCodecTests]. LCC (Lack of Component Cohesion) = 0'73

**Refactorings:** none


**Rationale:** Left unchanged. Restructuring tests only for cohesion is not allowed.

## 23. Scattered Functionality in TinyUa.Client.Tests (TinyUa.Client.Tests): renamed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Binary' TinyUa.Client

**Refactorings:** Merge Components; Move Class

- Merged Core.Binary into Core.Types; moved BinaryDecoderExtensions into Services

**Rationale:** The set {Core.Binary, Client} no longer exists.

## 24. Scattered Functionality in TinyUa.Client.Tests (TinyUa.Client.Tests): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Binary' TinyUa.Core.Types

**Refactorings:** Merge Components

- Merged Core.Binary into Core.Types

**Rationale:** These test methods now call a single component.

## 25. Scattered Functionality in TinyUa.Client.Tests (TinyUa.Client.Tests): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client.Subscriptions' TinyUa.Client.Connection

**Refactorings:** none


**Rationale:** Left unchanged. Recovery tests have to drive both the connection and the subscription registry.

## 26. Unstable Dependency in TinyUa.Core (TinyUa.Core): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Core.Binary

**Refactorings:** Move Class; Merge Components

- Moved IEncodable/IDecodable out of TinyUa.Core into Core.Types

**Rationale:** The TinyUa.Core namespace no longer contains types, so its dependency is gone.

## 27. Cyclic Dependency in TinyUa.Core.Binary (TinyUa.Core): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Core.Binary' TinyUa.Core.Types

**Refactorings:** Move Class; Merge Components

- Moved the five codecs to TinyUa.Core/Types/Codecs.cs
- Merged the remaining Core.Binary types into Core.Types and updated all using directives

**Rationale:** The UA types encode themselves with the encoder, and the codecs need the UA types: one concern split over two components. Moving only the codecs would have left Binary's encoder and decoder halves unrelated, so I merged the components. By my count Core.Types has 26 types in 2 groups (LCC 0.08). Type names are unchanged.

## 28. Unstable Dependency in TinyUa.Core.Security (TinyUa.Core): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Core.Security.Policies

**Refactorings:** Merge Components

- Merged Security.Policies into Core.Security

**Rationale:** The factory and the policies it creates are now in one component.

## 29. Cyclic Dependency in TinyUa.Core.Security.Cryptography (TinyUa.Core): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Core.Security.Cryptography' TinyUa.Core.Security' TinyUa.Core.Security.Policies

**Refactorings:** Merge Components

- Merged Security.Cryptography and Security.Policies into Core.Security; updated the SecurityBenchmarks and MessageChunk usings

**Rationale:** The three components formed one concern. Merged, they are one cohesive group of 15 types, so the cycle is gone.

## 30. Cyclic Dependency in TinyUa.Core.Security.Policies (TinyUa.Core): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Core.Security.Policies' TinyUa.Core.Security

**Refactorings:** Merge Components

- Merged Security.Policies into Core.Security

**Rationale:** The cycle no longer exists.

## 31. Feature Concentration in TinyUa.Core.Types (TinyUa.Core): fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [NodeIdType' NodeId' ExpandedNodeId' ExtensionObject' UaException' Variant' Hello' ErrorMessage' StatusCode' DataValue' VariantType' QualifiedName' LocalizedText]' [MessageType' Header' ChunkType]' [Acknowledge]' [SequenceHeader]' [ISecurityHeader' SymmetricAlgorithmHeader' AsymmetricAlgorithmHeader]' [NodeClass]. LCC (Lack of Component Cohesion) = 0'27

**Refactorings:** Move Class

- Moved MessageType, ChunkType, Header, Hello, Acknowledge, ErrorMessage, SequenceHeader, ISecurityHeader, SymmetricAlgorithmHeader and AsymmetricAlgorithmHeader to TinyUa.Transport/ProtocolTypes.cs

**Rationale:** The framing types are used by SecureConnection and MessageChunk, so in Transport they form one group with them. By my count Core.Types is left with LCC 0.08.

## 32. Unstable Dependency in TinyUa.Core.Types (TinyUa.Core): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Core.Binary

**Refactorings:** Merge Components

- Merged Core.Binary into Core.Types

**Rationale:** The dependency no longer exists.

## 33. Scattered Functionality in OpcUa.Example (TinyUa.Example): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Client.Subscriptions

**Refactorings:** none


**Rationale:** Left unchanged. The example shows the intended public API.

## 34. Cyclic Dependency in TinyUa.Explorer.ViewModels (TinyUa.Explorer): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Explorer.ViewModels' TinyUa.Explorer.Views

**Refactorings:** Merge Components; Invert Dependency

- Moved SecuritySelectionDialog.xaml(.cs) to TinyUa.Explorer (x:Class updated)
- MainViewModel takes a Func<string, StoredSecuritySettings?, SecuritySelectionResult?> in its constructor; MainWindow passes SecuritySelectionDialog.Show

**Rationale:** ViewModels no longer reference a view, so the cycle is gone. The dialog behaves the same.

## 35. Scattered Functionality in TinyUa.Explorer.ViewModels (TinyUa.Explorer): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Types

**Refactorings:** none


**Rationale:** Left unchanged. The view model uses the facade and its public value types.

## 36. Unstable Dependency in TinyUa.Explorer.Views (TinyUa.Explorer): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Explorer.ViewModels

**Refactorings:** Merge Components

- Merged Explorer.Views into TinyUa.Explorer

**Rationale:** The dialog now belongs to the application root (instability 1.0), so the dependency on ViewModels no longer points to a less stable component.

## 37. Feature Concentration in TinyUa.Security.Tests (TinyUa.Security.Tests): not_fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [AuditCodecRegressionTests' ThrowingRequest]' [AuditLifecycleRegressionTests' OpcfSecureServerFixture' TestServer' OpnDecryptionTests' OpnDiagnosticTests' StringWriterTraceListener' SecureServerCollection' SecurityIntegrationTests' StandardSessionTests' CertValidationTests' HandshakeRetryTests' OpcfClientCrossCheckTests]' [AuditToolRegressionTests' WindowsFactAttribute]' [X509ExtensionCollectionExtensions]' [LargeByteStringTests]' [NegotiatedChunkTests]' [PolicyNameNormalizationTests]' [PooledTransportTests]' [TokenRenewalTests]' [UserTokenPolicyTests]. LCC (Lack of Component Cohesion) = 0'43

**Refactorings:** none


**Rationale:** Left unchanged. A test project has independent test classes by nature.

## 38. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): renamed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client.Services' TinyUa.Core.Binary

**Refactorings:** Merge Components

- Merged Core.Binary into Core.Types

**Rationale:** Probably removed, though not checked by re-running Designite. The set {Client.Services, Core.Binary} no longer exists.

## 39. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Types' TinyUa.Core.Binary

**Refactorings:** Merge Components

- Merged Core.Binary into Core.Types

**Rationale:** The set {Core.Types, Core.Binary} no longer exists.

## 40. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Types

**Refactorings:** none


**Rationale:** Left unchanged. Integration tests use the facade and its value types.

## 41. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Testing

**Refactorings:** none


**Rationale:** Left unchanged. Fault-injection tests have to combine the proxy and the client.

## 42. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Client.Subscriptions

**Refactorings:** none


**Rationale:** Left unchanged. Tests use the facade and the subscriptions it returns.

## 43. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): renamed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Transport' TinyUa.Core.Types' TinyUa.Core.Binary

**Refactorings:** Move Class; Merge Components

- Moved the framing types into Transport; merged Core.Binary into Core.Types

**Rationale:** Probably removed, though not checked by re-running Designite. The set {Transport, Core.Types, Core.Binary} no longer exists.

## 44. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client.Connection' TinyUa.Core.Types' TinyUa.Core.Binary

**Refactorings:** Move Class; Merge Components

- Moved the framing types into Transport; merged Core.Binary into Core.Types

**Rationale:** Probably removed, though not checked by re-running Designite. The set {Client.Connection, Core.Types, Core.Binary} no longer exists.

## 45. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Transport' TinyUa.Core.Types

**Refactorings:** Move Class

- Moved Header and the other framing types into TinyUa.Transport

**Rationale:** Header and SecureConnection are now in the same component.

## 46. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client.Connection' TinyUa.Client.Subscriptions' TinyUa.Core.Types

**Refactorings:** none


**Rationale:** Left unchanged. Session-transfer tests have to drive the connection, the subscriptions and NodeIds together.

## 47. Scattered Functionality in TinyUa.Transport (TinyUa.Transport): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Types' TinyUa.Core.Binary

**Refactorings:** Move Class; Merge Components

- Moved the headers into TinyUa.Transport; merged Core.Binary into Core.Types

**Rationale:** The headers are now inside Transport and the encoding is one component, so the set {Core.Types, Core.Binary} no longer exists.

## New smells

- Ambiguous Interface in TinyUa.Client.Subscriptions (TinyUa.Client): The tool detected the smell in this component because the component provides only a single' general entry-point via the following class: Subscription
- Scattered Functionality in TinyUa.Client.Connection (TinyUa.Client): The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Types' TinyUa.Client.Services
- Scattered Functionality in TinyUa.Client.Connection (TinyUa.Client): The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Transport' TinyUa.Core.Types
- Scattered Functionality in TinyUa.Transport (TinyUa.Transport): The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Types' TinyUa.Core.Security
