# Refactoring of the architectural smells of renrouputao/tinyua

Designite now reports 27 smells, down from 47. Three of the 27 were introduced by the refactoring and are listed at the end. The solution builds and no test that passed before fails.

**Core**
- Moved `IEncodable`/`IDecodable` into `Core.Binary`.
- Moved the built-in type codecs into `Core.Types` and added a `NodeId.Encode` method, matching the other built-in types.
- Split `SecurityPolicyFactory`: the URI naming rules became `Core.Security.SecurityPolicyUri`, and the factory moved to `Core.Security.Policies`.
- Moved the UA-TCP framing types to `TinyUa.Transport` and `NodeClass` to `Client.Services`.

**Client**
- Moved the shared types out of the `TinyUa.Client` facade namespace:
  - options → `Client.Configuration`
  - `UaConnectionException` and the connection-error classifier → `Client.Errors`
  - `TaskExtensions` → `Client.Extensions`
  - `BinaryDecoderExtensions` → `Client.Services`
  - `CheckSessionNonce` → `Client.Security`
- The doc crefs to `UaClient` in the options are now plain text, so Configuration has no dependency on the facade.
- Subscriptions reach the connection only through `ISubscriptionSession`, an interface they own and `UaConnection` implements.
- The main `Subscription` partial, with its `DispatchItem` queue element, now lives in its own file, `Subscription.Dispatch.cs`.

**Explorer**
- `MainViewModel` opens the security dialog through `ISecuritySelectionDialog`, which `MainWindow` implements. The dialog moved next to `MainWindow`.

Behaviour is unchanged. Forwarding members keep existing internal call sites working (`UaClient.IsConnectionError`, `UaConnection.CheckSessionNonce`, `SecurityPolicyFactory.NormalizePolicyUri`/`IsSecurePolicy`). Callers, tests, benchmarks, the example, the README and AGENTS.md only needed `using` and namespace updates.

**New smells that remain** (each fix tried or considered costs at least as many smells):
- Ambiguous Interface on `Client.Subscriptions`: the dispatch options moved to Configuration, so `Subscription` is now its only public class with public members. Moving them back would make the very stable Configuration depend on the unstable Subscriptions, a new Unstable Dependency.
- Feature Concentration on `Core.Binary`: without the codecs, nothing links the encoder classes to the decoder classes. Moving the codecs back would bring back cycle #27 and unstable dependency #32.
- Scattered Functionality (Transport + Binary) in `Client.Connection`: a side effect of moving the framing types to Transport. That move removed #31, #45 and #47.

**Old smells left unchanged:**
- The God Component #15: splitting the Services catalogue would create several new Feature Concentration smells.
- Discovery→Connection in #13: `Client.Discovery` is a documented public namespace.
- Services→Transport #19.
- The test-project Feature Concentration smells #22 and #37.
- Dense Structure #1.
- The usage-based Scattered Functionality findings.

## 1. Dense Structure in <All namespaces included> (<All projects included>): not_fixed

**Designite:** The tool detected the smell because all the analyzed components exhibit excessive and dense dependencies among themselves. Average degree = 6'35  All the dependencies among components: from: TinyUa.Core.Binary' to: TinyUa.Core.Types' from: TinyUa.Core' to: TinyUa.Core.Binary' from: TinyUa.Core.Security.Certificates' to: TinyUa.Core.Types' from: TinyUa.Core.Security.Cryptography' to: TinyUa.Core.Logging' from: TinyUa.Core.Security.Cryptography' to: TinyUa.Core.Security' from: TinyUa.Core.Security.Policies' to: TinyUa.Core.Security.Cryptography' from: TinyUa.Core.Security.Policies' to: TinyUa.Core.Security' from: TinyUa.Core.Security' to: TinyUa.Core.Logging' from: TinyUa.Core.Security' to: TinyUa.Core.Security.Policies' from: TinyUa.Core.Security' to: TinyUa.Core.Binary' from: TinyUa.Core.Security' to: TinyUa.Core.Types' from: TinyUa.Core.Types' to: TinyUa.Core.Binary' from: TinyUa.Transport' to: TinyUa.Core.Binary' from: TinyUa.Transport' to: TinyUa.Core.Logging' from: TinyUa.Transport' to: TinyUa.Core.Security.Cryptography' from: TinyUa.Transport' to: TinyUa.Core.Security' from: TinyUa.Transport' to: TinyUa.Core.Types' from: TinyUa.Client' to: TinyUa.Core.Logging' from: TinyUa.Client' to: TinyUa.Core.Security' from: TinyUa.Client' to: TinyUa.Client.Subscriptions' from: TinyUa.Client' to: TinyUa.Core.Binary' from: TinyUa.Client' to: TinyUa.Core.Types' from: TinyUa.Client' to: TinyUa.Client.Services' from: TinyUa.Client.Connection' to: TinyUa.Core.Logging' from: TinyUa.Client.Connection' to: TinyUa.Core.Security.Certificates' from: TinyUa.Client.Connection' to: TinyUa.Core.Security' from: TinyUa.Client.Connection' to: TinyUa.Core.Types' from: TinyUa.Client.Connection' to: TinyUa.Transport' from: TinyUa.Client.Connection' to: TinyUa.Client' from: TinyUa.Client.Connection' to: TinyUa.Client.Security' from: TinyUa.Client.Connection' to: TinyUa.Client.Services' from: TinyUa.Client.Connection' to: TinyUa.Client.Subscriptions' from: TinyUa.Client.Connection' to: TinyUa.Core.Binary' from: TinyUa.Client.Connection' to: TinyUa.Core' from: TinyUa.Client.Discovery' to: TinyUa.Core.Security' from: TinyUa.Client.Discovery' to: TinyUa.Core.Logging' from: TinyUa.Client.Discovery' to: TinyUa.Transport' from: TinyUa.Client.Discovery' to: TinyUa.Client.Connection' from: TinyUa.Client.Discovery' to: TinyUa.Client.Services' from: TinyUa.Client.Security' to: TinyUa.Core.Logging' from: TinyUa.Client.Security' to: TinyUa.Core.Security.Certificates' from: TinyUa.Client.Security' to: TinyUa.Client' from: TinyUa.Client.Security' to: TinyUa.Core.Security' from: TinyUa.Client.Security' to: TinyUa.Core.Types' from: TinyUa.Client.Security' to: TinyUa.Client.Connection' from: TinyUa.Client.Security' to: TinyUa.Client.Services' from: TinyUa.Client.Services' to: TinyUa.Core.Binary' from: TinyUa.Client.Services' to: TinyUa.Core' from: TinyUa.Client.Services' to: TinyUa.Core.Types' from: TinyUa.Client.Services' to: TinyUa.Core.Security' from: TinyUa.Client.Services' to: TinyUa.Core.Logging' from: TinyUa.Client.Services' to: TinyUa.Transport' from: TinyUa.Client.Subscriptions' to: TinyUa.Core.Binary' from: TinyUa.Client.Subscriptions' to: TinyUa.Core.Logging' from: TinyUa.Client.Subscriptions' to: TinyUa.Core.Types' from: TinyUa.Client.Subscriptions' to: TinyUa.Client' from: TinyUa.Client.Subscriptions' to: TinyUa.Client.Services' from: TinyUa.Client.Subscriptions' to: TinyUa.Client.Connection' from: TinyUa.Client.Tests' to: TinyUa.Core.Types' from: TinyUa.Client.Tests' to: TinyUa.Client' from: TinyUa.Client.Tests' to: TinyUa.Client.Connection' from: TinyUa.Client.Tests' to: TinyUa.Client.Services' from: TinyUa.Client.Tests' to: TinyUa.Client.Subscriptions' from: TinyUa.Client.Tests' to: TinyUa.Core.Logging' from: TinyUa.Client.Tests' to: TinyUa.Client.Discovery' from: TinyUa.Client.Tests' to: TinyUa.Testing' from: TinyUa.Client.Tests' to: TinyUa.Core.Binary' from: TinyUa.Client.Tests' to: TinyUa.Core.Security' from: TinyUa.Client.Tests' to: TinyUa.Client.Security' from: TinyUa.Benchmarks' to: TinyUa.Core.Logging' from: TinyUa.Benchmarks' to: TinyUa.Core.Security' from: TinyUa.Benchmarks' to: TinyUa.Core.Types' from: TinyUa.Benchmarks' to: TinyUa.Client' from: TinyUa.Benchmarks' to: TinyUa.Client.Discovery' from: TinyUa.Benchmarks' to: TinyUa.Testing' from: TinyUa.Benchmarks' to: TinyUa.Client.Services' from: TinyUa.Benchmarks' to: TinyUa.Core.Binary' from: TinyUa.Benchmarks' to: TinyUa.Client.Subscriptions' from: TinyUa.Benchmarks' to: TinyUa.Core.Security.Cryptography' from: OpcUa.Example' to: TinyUa.Core.Security' from: OpcUa.Example' to: TinyUa.Core.Types' from: OpcUa.Example' to: TinyUa.Client' from: OpcUa.Example' to: TinyUa.Client.Services' from: TinyUa.Explorer' to: TinyUa.Explorer.ViewModels' from: TinyUa.Explorer.ViewModels' to: TinyUa.Client.Subscriptions' from: TinyUa.Explorer.ViewModels' to: TinyUa.Core.Security' from: TinyUa.Explorer.ViewModels' to: TinyUa.Core.Types' from: TinyUa.Explorer.ViewModels' to: TinyUa.Client' from: TinyUa.Explorer.ViewModels' to: TinyUa.Client.Services' from: TinyUa.Explorer.ViewModels' to: TinyUa.Explorer.Services' from: TinyUa.Explorer.ViewModels' to: TinyUa.Explorer.Views' from: TinyUa.Explorer.ViewModels' to: TinyUa.Client.Discovery' from: TinyUa.Explorer.Views' to: TinyUa.Explorer.ViewModels' from: TinyUa.Security.Tests' to: TinyUa.Core.Binary' from: TinyUa.Security.Tests' to: TinyUa.Core' from: TinyUa.Security.Tests' to: TinyUa.Core.Logging' from: TinyUa.Security.Tests' to: TinyUa.Core.Security' from: TinyUa.Security.Tests' to: TinyUa.Core.Types' from: TinyUa.Security.Tests' to: TinyUa.Client.Connection' from: TinyUa.Security.Tests' to: TinyUa.Client.Services' from: TinyUa.Security.Tests' to: TinyUa.Client' from: TinyUa.Security.Tests' to: TinyUa.Client.Security' from: TinyUa.Security.Tests' to: TinyUa.Testing' from: TinyUa.Security.Tests' to: TinyUa.Explorer.Services' from: TinyUa.Security.Tests' to: TinyUa.CertGen' from: TinyUa.Security.Tests' to: TinyUa.Core.Security.Certificates' from: TinyUa.Security.Tests' to: TinyUa.Transport' from: TinyUa.Security.Tests' to: TinyUa.Client.Subscriptions.

**Refactorings:** none

- No change made specifically for this smell. The other fixes removed the `TinyUa.Core` and `Explorer.Views` nodes and several edges (Binary->Types, Core.Security->Policies/Logging, ViewModels->Views, Connection/Security/Subscriptions->Client, Security->Connection, Subscriptions->Connection, Client->Services/Subscriptions/Binary/Types).

**Rationale:** Not removed; the average degree is 6.34 now, against 6.35 before. Breaking the cycles needed the stable shared namespaces `Client.Configuration`, `Client.Errors` and `Client.Extensions`, which every consumer depends on. The degree is dominated by the test and benchmark projects, which touch every layer by design.

## 2. Scattered Functionality in TinyUa.Benchmarks (TinyUa.Benchmarks): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Testing

**Refactorings:** none

- No change.

**Rationale:** `UaFaultProxy` is test infrastructure used alongside `UaClient`. It does not duplicate client logic and must not move into the library, so the finding remains.

## 3. Scattered Functionality in TinyUa.Benchmarks (TinyUa.Benchmarks): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Client.Subscriptions

**Refactorings:** none

- No change made specifically for this smell.

**Rationale:** Consumers use the facade and the `Subscription` objects it returns together, as the public API intends. No logic is duplicated, so the finding remains.

## 4. Scattered Functionality in TinyUa.Benchmarks (TinyUa.Benchmarks): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Types

**Refactorings:** none

- No change.

**Rationale:** The facade takes and returns the Core value types by design, so the finding remains.

## 5. Cyclic Dependency in TinyUa.Client (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Client' TinyUa.Client.Subscriptions

**Refactorings:** Move Class; Move Method

- Moved `BinaryDecoderExtensions` from `TinyUa.Client` to `TinyUa.Client.Services`.
- Moved `SubscriptionDispatchOptions`/`NotificationOverflowPolicy` to the new `TinyUa.Client.Configuration` namespace.
- Moved `UaConnectionException` to the new `TinyUa.Client.Errors` namespace, together with the connection-error classification (`UaConnectionException.IsConnectionError`). `UaClient.IsConnectionError` forwards to it.
- Moved `TaskExtensions` to `TinyUa.Client.Extensions`.
- `PublishEngine` and `Subscription.Recovery` call `UaConnectionException.IsConnectionError`.

**Rationale:** `Client.Subscriptions` no longer uses any `TinyUa.Client` type, so only facade -> Subscriptions remains.

## 6. Cyclic Dependency in TinyUa.Client (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Client' TinyUa.Client.Subscriptions' TinyUa.Client.Connection

**Refactorings:** Move Class; Invert Dependency

- Moved `UaClientOptions`, `ErrorMode`, `SecurityOptions`, `UserIdentityOptions` and `CertificateOptions` to `TinyUa.Client.Configuration`, and replaced their doc crefs to `UaClient` with plain text.
- `ReconnectEngine`/`ConnectionOrchestrator`/`UaConnection` use `Client.Configuration` and `Client.Errors` instead of `TinyUa.Client`.
- Added `ISubscriptionSession` to `Client.Subscriptions`. `SubscriptionRouter` depends on it, and `UaConnection` implements it explicitly.

**Rationale:** Connection no longer depends on the facade, and Subscriptions no longer depends on Connection, so the cycle is broken.

## 7. Cyclic Dependency in TinyUa.Client (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Client' TinyUa.Client.Subscriptions' TinyUa.Client.Connection' TinyUa.Client.Security

**Refactorings:** Move Class; Move Method

- Applied the #5 and #6 changes.
- The `Client.Security` classes use `Client.Configuration`.
- Moved `CheckSessionNonce` into `ServerIdentity`. `UaConnection.CheckSessionNonce` forwards to it.

**Rationale:** `Client.Security` no longer depends on `TinyUa.Client` or `Client.Connection`.

## 8. Feature Concentration in TinyUa.Client (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [UaClient' ClientBuilder' ErrorMode' UaClientOptions' SecurityOptions' UserIdentityOptions' CertificateOptions]' [ClientStateMachine' ClientState]' [BinaryDecoderExtensions]' [TaskExtensions]' [UaConnectionException]' [UaOperationException]. LCC (Lack of Component Cohesion) = 0'46

**Refactorings:** Move Class

- Moved `BinaryDecoderExtensions`, `TaskExtensions`, `UaConnectionException` and the option types out of `TinyUa.Client`.

**Rationale:** `TinyUa.Client` now contains only the facade and its lifecycle types.

## 9. Scattered Functionality in TinyUa.Client (TinyUa.Client): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Logging' TinyUa.Client.Connection' TinyUa.Client.Subscriptions

**Refactorings:** none

- No change made specifically for this smell.

**Rationale:** Reconnect/recovery legitimately spans Connection and Subscriptions, both of which log. Merging them would recreate the cycles, so the finding remains.

## 10. Unstable Dependency in TinyUa.Client (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Client.Subscriptions' TinyUa.Client.Services

**Refactorings:** Move Class

- Moved `SubscriptionDispatchOptions` to `Client.Configuration` and `BinaryDecoderExtensions` to `Client.Services`.

**Rationale:** These classes caused the facade's dependency on the less stable Subscriptions and Services namespaces.

## 11. Cyclic Dependency in TinyUa.Client.Connection (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Client.Connection' TinyUa.Client.Security

**Refactorings:** Move Method

- Moved `CheckSessionNonce` from `UaConnection` to `ServerIdentity`.

**Rationale:** `Client.Security` no longer depends on `Client.Connection`.

## 12. Scattered Functionality in TinyUa.Client.Connection (TinyUa.Client): renamed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Logging' TinyUa.Client.Subscriptions

**Refactorings:** none

- No change made specifically for this smell.

**Rationale:** This is the same reconnect/recovery collaboration as #9, and it remains.

## 13. Unstable Dependency in TinyUa.Client.Discovery (TinyUa.Client): not_fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Transport' TinyUa.Client.Connection

**Refactorings:** Move Class

- Moved the UA-TCP framing types into `TinyUa.Transport`, which lowers Transport's instability.

**Rationale:** Partly fixed: Discovery -> Transport is no longer unstable. Discovery -> Connection remains. `EndpointDiscoverer` is a public entry point in the documented `Client.Discovery` namespace and has to open a `UaConnection`.

## 14. Unstable Dependency in TinyUa.Client.Security (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Client.Connection

**Refactorings:** Move Method

- Moved `CheckSessionNonce` to `ServerIdentity`.

**Rationale:** `Client.Security` no longer uses `Client.Connection`.

## 15. God Component in TinyUa.Client.Services (TinyUa.Client): not_fixed

**Designite:** The tool detected the smell in this component because the component contains high number of classes. Number of classes in the component are: 74

**Refactorings:** none

- No split performed.

**Rationale:** Not removed. Splitting the service DTO catalogue would create sub-namespaces of unrelated DTO groups (several new Feature Concentration smells) and many new edges.

## 16. Scattered Functionality in TinyUa.Client.Services (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Binary

**Refactorings:** Move Class

- Moved `BinaryDecoderExtensions` into `Client.Services`.

**Rationale:** The decoding helpers now live with the service types they decode.

## 17. Scattered Functionality in TinyUa.Client.Services (TinyUa.Client): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Binary' TinyUa.Core.Types

**Refactorings:** Move Class

- Moved the codecs into `Core.Types`.

**Rationale:** Partly fixed: the codecs now sit with their types. DTOs still naturally use both the primitive encoder and the types they encode.

## 18. Scattered Functionality in TinyUa.Client.Services (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Binary' TinyUa.Core.Types

**Refactorings:** Move Class

- Moved `BinaryDecoderExtensions` to `Client.Services` and the codecs to `Core.Types`.

**Rationale:** `TinyUa.Client` no longer takes part in decoding.

## 19. Unstable Dependency in TinyUa.Client.Services (TinyUa.Client): not_fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Transport

**Refactorings:** none

- No direct change.

**Rationale:** Not removed. The channel DTOs belong to the Transport project, which cannot reference Client. Moving them into a shared namespace would create a new Feature Concentration smell.

## 20. Feature Concentration in TinyUa.Client.Subscriptions (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [PublishEngine' Subscription' SubscriptionManager' MonitoredItem' SubscriptionRegistry' Creation' SubscriptionRouter' NotificationOverflowPolicy' SubscriptionDispatchOptions]' [DispatchItem]. LCC (Lack of Component Cohesion) = 0'2

**Refactorings:** Move Class

- Moved `SubscriptionDispatchOptions`/`NotificationOverflowPolicy` to `Client.Configuration`.
- Moved the main `Subscription` partial, with its nested `DispatchItem`, from SubscriptionManager.cs into its own file `Subscription.Dispatch.cs`. SubscriptionManager.cs keeps the delegates, `SubscriptionManager` and `MonitoredItem`.

**Rationale:** Removed: the dispatch queue element is now analysed together with the `Subscription` that owns it, and the configuration types left the component.

## 21. Unstable Dependency in TinyUa.Client.Subscriptions (TinyUa.Client): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Client.Connection

**Refactorings:** Invert Dependency

- Added `ISubscriptionSession` (owned by `Client.Subscriptions`). `SubscriptionRouter` holds it, and `UaConnection` implements it explicitly.

**Rationale:** Subscriptions no longer depends on the unstable Connection.

## 22. Feature Concentration in TinyUa.Client.Tests (TinyUa.Client.Tests): not_fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [AuditSubscriptionRegressionTests]' [ConcurrencyTests' LiveServerFactAttribute' OpcUaClientTests]' [ConnectionCancellationTests]' [DataChangeHandlerExTests]' [KeepAliveManagerTests]' [ReliabilityFixTests]' [ServerCompatibilityTests]' [StandardMappingTests]' [SubscriptionDispatchTests' RecoveryRouter]' [SubscriptionRecoveryTests' Router]' [VariantArrayCodecTests]. LCC (Lack of Component Cohesion) = 0'73

**Refactorings:** none

- No change.

**Rationale:** Independent test classes in a test project are expected; restructuring tests is not allowed.

## 23. Scattered Functionality in TinyUa.Client.Tests (TinyUa.Client.Tests): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Binary' TinyUa.Client

**Refactorings:** Move Class

- Moved `BinaryDecoderExtensions` to `Client.Services` and the codecs to `Core.Types`.

**Rationale:** `TinyUa.Client` no longer contains decoding code.

## 24. Scattered Functionality in TinyUa.Client.Tests (TinyUa.Client.Tests): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Binary' TinyUa.Core.Types

**Refactorings:** Move Class

- Moved the codecs into `Core.Types`.

**Rationale:** Partly fixed: codec tests still use the primitive encoder together with the types.

## 25. Scattered Functionality in TinyUa.Client.Tests (TinyUa.Client.Tests): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client.Subscriptions' TinyUa.Client.Connection

**Refactorings:** none

- No change made specifically for this smell.

**Rationale:** The reconnect engine drives subscription recovery; merging the two would reintroduce cycles.

## 26. Unstable Dependency in TinyUa.Core (TinyUa.Core): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Core.Binary

**Refactorings:** Move Class

- Moved `IEncodable`/`IDecodable` from `TinyUa.Core` to `TinyUa.Core.Binary`.

**Rationale:** The `TinyUa.Core` namespace no longer depends on `Core.Binary`.

## 27. Cyclic Dependency in TinyUa.Core.Binary (TinyUa.Core): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Core.Binary' TinyUa.Core.Types

**Refactorings:** Move Class

- Moved Codecs.cs from `Core.Binary` to `Core.Types`.

**Rationale:** Binary no longer references Types, so the cycle is gone.

## 28. Unstable Dependency in TinyUa.Core.Security (TinyUa.Core): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Core.Security.Policies

**Refactorings:** Move Class; Extract Class

- Extracted `Core.Security.SecurityPolicyUri` (URI naming; `NoneSecurityPolicy` reuses its None URI).
- Moved `SecurityPolicyFactory` to `Core.Security.Policies` with forwarding `NormalizePolicyUri`/`IsSecurePolicy`. Production callers use `SecurityPolicyUri`.
- Added `NodeId.Encode` and used it in `UserIdentityToken`.

**Rationale:** `Core.Security` no longer depends on the policies or on logging.

## 29. Cyclic Dependency in TinyUa.Core.Security.Cryptography (TinyUa.Core): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Core.Security.Cryptography' TinyUa.Core.Security' TinyUa.Core.Security.Policies

**Refactorings:** Move Class; Extract Class

- Same changes as #28.

**Rationale:** The Security -> Policies edge is gone, so the cycle is broken.

## 30. Cyclic Dependency in TinyUa.Core.Security.Policies (TinyUa.Core): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Core.Security.Policies' TinyUa.Core.Security

**Refactorings:** Move Class; Extract Class

- Same changes as #28.

**Rationale:** Only Policies -> Security remains.

## 31. Feature Concentration in TinyUa.Core.Types (TinyUa.Core): fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [NodeIdType' NodeId' ExpandedNodeId' ExtensionObject' UaException' Variant' Hello' ErrorMessage' StatusCode' DataValue' VariantType' QualifiedName' LocalizedText]' [MessageType' Header' ChunkType]' [Acknowledge]' [SequenceHeader]' [ISecurityHeader' SymmetricAlgorithmHeader' AsymmetricAlgorithmHeader]' [NodeClass]. LCC (Lack of Component Cohesion) = 0'27

**Refactorings:** Move Class

- Moved ProtocolTypes.cs from `Core.Types` to `TinyUa.Transport`.
- Moved `NodeClass` to `Client.Services` (BrowseService.cs).

**Rationale:** `Core.Types` now holds one connected group of built-in value types and their codecs.

## 32. Unstable Dependency in TinyUa.Core.Types (TinyUa.Core): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Core.Binary

**Refactorings:** Move Class

- Moved the codecs to `Core.Types` and the encoding interfaces to `Core.Binary`.

**Rationale:** `Core.Binary` has no outgoing dependencies; `Core.Types` depends only on it.

## 33. Scattered Functionality in OpcUa.Example (TinyUa.Example): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Client.Subscriptions

**Refactorings:** none

- No change.

**Rationale:** This is the same facade-plus-Subscription usage as #3, and it remains.

## 34. Cyclic Dependency in TinyUa.Explorer.ViewModels (TinyUa.Explorer): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Explorer.ViewModels' TinyUa.Explorer.Views

**Refactorings:** Invert Dependency; Merge Components

- Added `ViewModels.ISecuritySelectionDialog`. `MainViewModel` receives it through its constructor.
- Moved `SecuritySelectionDialog` next to `MainWindow` (Explorer root namespace).
- `MainWindow` implements the interface with the same `Show` call and owner window.

**Rationale:** View models no longer reference views.

## 35. Scattered Functionality in TinyUa.Explorer.ViewModels (TinyUa.Explorer): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Types

**Refactorings:** none

- No change.

**Rationale:** The facade and Core value types are used together by design.

## 36. Unstable Dependency in TinyUa.Explorer.Views (TinyUa.Explorer): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Explorer.ViewModels

**Refactorings:** Merge Components; Invert Dependency

- Same changes as #34. The `Views` namespace no longer exists.

**Rationale:** The dialog lives in the application namespace, which has no dependents.

## 37. Feature Concentration in TinyUa.Security.Tests (TinyUa.Security.Tests): not_fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [AuditCodecRegressionTests' ThrowingRequest]' [AuditLifecycleRegressionTests' OpcfSecureServerFixture' TestServer' OpnDecryptionTests' OpnDiagnosticTests' StringWriterTraceListener' SecureServerCollection' SecurityIntegrationTests' StandardSessionTests' CertValidationTests' HandshakeRetryTests' OpcfClientCrossCheckTests]' [AuditToolRegressionTests' WindowsFactAttribute]' [X509ExtensionCollectionExtensions]' [LargeByteStringTests]' [NegotiatedChunkTests]' [PolicyNameNormalizationTests]' [PooledTransportTests]' [TokenRenewalTests]' [UserTokenPolicyTests]. LCC (Lack of Component Cohesion) = 0'43

**Refactorings:** none

- No change.

**Rationale:** Independent test classes in a test project are expected; restructuring tests is not allowed.

## 38. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client.Services' TinyUa.Core.Binary

**Refactorings:** none

- No change.

**Rationale:** DTOs encode themselves with the primitive encoder. This is layering, not duplication.

## 39. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Types' TinyUa.Core.Binary

**Refactorings:** Move Class

- Moved the codecs into `Core.Types`.

**Rationale:** Partly fixed: the codecs now sit with their types.

## 40. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Types

**Refactorings:** none

- No change.

**Rationale:** This is the same facade-plus-value-types usage as #4.

## 41. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Testing

**Refactorings:** none

- No change.

**Rationale:** This is the same test-proxy usage as #2.

## 42. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Client.Subscriptions

**Refactorings:** none

- No change.

**Rationale:** This is the same facade-plus-Subscription usage as #3.

## 43. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): renamed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Transport' TinyUa.Core.Types' TinyUa.Core.Binary

**Refactorings:** Move Class

- Moved the framing types into `TinyUa.Transport`.

**Rationale:** Partly fixed: `Core.Types` no longer takes part; Transport naturally uses the primitive encoder.

## 44. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): renamed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client.Connection' TinyUa.Core.Types' TinyUa.Core.Binary

**Refactorings:** Move Class

- Moved `Header`/`Acknowledge`/`ErrorMessage` into `TinyUa.Transport`.

**Rationale:** Partly fixed: `Core.Types` no longer takes part.

## 45. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Transport' TinyUa.Core.Types

**Refactorings:** Move Class

- Moved `Header` into `TinyUa.Transport`.

**Rationale:** The header type now lives with its producer and consumer.

## 46. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests): not_fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client.Connection' TinyUa.Client.Subscriptions' TinyUa.Core.Types

**Refactorings:** Invert Dependency

- Applied the #21 inversion and #6 moves.

**Rationale:** Partly fixed: the coupling now runs in one direction only.

## 47. Scattered Functionality in TinyUa.Transport (TinyUa.Transport): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Types' TinyUa.Core.Binary

**Refactorings:** Move Class

- Moved `Header`, `ISecurityHeader` and the other framing types into `TinyUa.Transport`.

**Rationale:** Transport now owns its framing types.

## New smells

- Ambiguous Interface in TinyUa.Client.Subscriptions (TinyUa.Client): The tool detected the smell in this component because the component provides only a single' general entry-point via the following class: Subscription
- Scattered Functionality in TinyUa.Client.Connection (TinyUa.Client): The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Transport' TinyUa.Core.Binary
- Feature Concentration in TinyUa.Core.Binary (TinyUa.Core): The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [BinaryDecoder' SegmentReader' IDecodable]' [BinaryEncoder' BinaryEncoderPool' ChunkedWriteBuffer' IEncodable' BufferSensitivity' BufferLease]. LCC (Lack of Component Cohesion) = 0'22
