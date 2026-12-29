# How the architectural smells of renrouputao/tinyua emerged

## 1. Dense Structure in <All namespaces included> (<All projects included>)

**Designite:** The tool detected the smell because all the analyzed components exhibit excessive and dense dependencies among themselves. Average degree = 6'35  All the dependencies among components: from: TinyUa.Core.Binary' to: TinyUa.Core.Types' from: TinyUa.Core' to: TinyUa.Core.Binary' from: TinyUa.Core.Security.Certificates' to: TinyUa.Core.Types' from: TinyUa.Core.Security.Cryptography' to: TinyUa.Core.Logging' from: TinyUa.Core.Security.Cryptography' to: TinyUa.Core.Security' from: TinyUa.Core.Security.Policies' to: TinyUa.Core.Security.Cryptography' from: TinyUa.Core.Security.Policies' to: TinyUa.Core.Security' from: TinyUa.Core.Security' to: TinyUa.Core.Logging' from: TinyUa.Core.Security' to: TinyUa.Core.Security.Policies' from: TinyUa.Core.Security' to: TinyUa.Core.Binary' from: TinyUa.Core.Security' to: TinyUa.Core.Types' from: TinyUa.Core.Types' to: TinyUa.Core.Binary' from: TinyUa.Transport' to: TinyUa.Core.Binary' from: TinyUa.Transport' to: TinyUa.Core.Logging' from: TinyUa.Transport' to: TinyUa.Core.Security.Cryptography' from: TinyUa.Transport' to: TinyUa.Core.Security' from: TinyUa.Transport' to: TinyUa.Core.Types' from: TinyUa.Client' to: TinyUa.Core.Logging' from: TinyUa.Client' to: TinyUa.Core.Security' from: TinyUa.Client' to: TinyUa.Client.Subscriptions' from: TinyUa.Client' to: TinyUa.Core.Binary' from: TinyUa.Client' to: TinyUa.Core.Types' from: TinyUa.Client' to: TinyUa.Client.Services' from: TinyUa.Client.Connection' to: TinyUa.Core.Logging' from: TinyUa.Client.Connection' to: TinyUa.Core.Security.Certificates' from: TinyUa.Client.Connection' to: TinyUa.Core.Security' from: TinyUa.Client.Connection' to: TinyUa.Core.Types' from: TinyUa.Client.Connection' to: TinyUa.Transport' from: TinyUa.Client.Connection' to: TinyUa.Client' from: TinyUa.Client.Connection' to: TinyUa.Client.Security' from: TinyUa.Client.Connection' to: TinyUa.Client.Services' from: TinyUa.Client.Connection' to: TinyUa.Client.Subscriptions' from: TinyUa.Client.Connection' to: TinyUa.Core.Binary' from: TinyUa.Client.Connection' to: TinyUa.Core' from: TinyUa.Client.Discovery' to: TinyUa.Core.Security' from: TinyUa.Client.Discovery' to: TinyUa.Core.Logging' from: TinyUa.Client.Discovery' to: TinyUa.Transport' from: TinyUa.Client.Discovery' to: TinyUa.Client.Connection' from: TinyUa.Client.Discovery' to: TinyUa.Client.Services' from: TinyUa.Client.Security' to: TinyUa.Core.Logging' from: TinyUa.Client.Security' to: TinyUa.Core.Security.Certificates' from: TinyUa.Client.Security' to: TinyUa.Client' from: TinyUa.Client.Security' to: TinyUa.Core.Security' from: TinyUa.Client.Security' to: TinyUa.Core.Types' from: TinyUa.Client.Security' to: TinyUa.Client.Connection' from: TinyUa.Client.Security' to: TinyUa.Client.Services' from: TinyUa.Client.Services' to: TinyUa.Core.Binary' from: TinyUa.Client.Services' to: TinyUa.Core' from: TinyUa.Client.Services' to: TinyUa.Core.Types' from: TinyUa.Client.Services' to: TinyUa.Core.Security' from: TinyUa.Client.Services' to: TinyUa.Core.Logging' from: TinyUa.Client.Services' to: TinyUa.Transport' from: TinyUa.Client.Subscriptions' to: TinyUa.Core.Binary' from: TinyUa.Client.Subscriptions' to: TinyUa.Core.Logging' from: TinyUa.Client.Subscriptions' to: TinyUa.Core.Types' from: TinyUa.Client.Subscriptions' to: TinyUa.Client' from: TinyUa.Client.Subscriptions' to: TinyUa.Client.Services' from: TinyUa.Client.Subscriptions' to: TinyUa.Client.Connection' from: TinyUa.Client.Tests' to: TinyUa.Core.Types' from: TinyUa.Client.Tests' to: TinyUa.Client' from: TinyUa.Client.Tests' to: TinyUa.Client.Connection' from: TinyUa.Client.Tests' to: TinyUa.Client.Services' from: TinyUa.Client.Tests' to: TinyUa.Client.Subscriptions' from: TinyUa.Client.Tests' to: TinyUa.Core.Logging' from: TinyUa.Client.Tests' to: TinyUa.Client.Discovery' from: TinyUa.Client.Tests' to: TinyUa.Testing' from: TinyUa.Client.Tests' to: TinyUa.Core.Binary' from: TinyUa.Client.Tests' to: TinyUa.Core.Security' from: TinyUa.Client.Tests' to: TinyUa.Client.Security' from: TinyUa.Benchmarks' to: TinyUa.Core.Logging' from: TinyUa.Benchmarks' to: TinyUa.Core.Security' from: TinyUa.Benchmarks' to: TinyUa.Core.Types' from: TinyUa.Benchmarks' to: TinyUa.Client' from: TinyUa.Benchmarks' to: TinyUa.Client.Discovery' from: TinyUa.Benchmarks' to: TinyUa.Testing' from: TinyUa.Benchmarks' to: TinyUa.Client.Services' from: TinyUa.Benchmarks' to: TinyUa.Core.Binary' from: TinyUa.Benchmarks' to: TinyUa.Client.Subscriptions' from: TinyUa.Benchmarks' to: TinyUa.Core.Security.Cryptography' from: OpcUa.Example' to: TinyUa.Core.Security' from: OpcUa.Example' to: TinyUa.Core.Types' from: OpcUa.Example' to: TinyUa.Client' from: OpcUa.Example' to: TinyUa.Client.Services' from: TinyUa.Explorer' to: TinyUa.Explorer.ViewModels' from: TinyUa.Explorer.ViewModels' to: TinyUa.Client.Subscriptions' from: TinyUa.Explorer.ViewModels' to: TinyUa.Core.Security' from: TinyUa.Explorer.ViewModels' to: TinyUa.Core.Types' from: TinyUa.Explorer.ViewModels' to: TinyUa.Client' from: TinyUa.Explorer.ViewModels' to: TinyUa.Client.Services' from: TinyUa.Explorer.ViewModels' to: TinyUa.Explorer.Services' from: TinyUa.Explorer.ViewModels' to: TinyUa.Explorer.Views' from: TinyUa.Explorer.ViewModels' to: TinyUa.Client.Discovery' from: TinyUa.Explorer.Views' to: TinyUa.Explorer.ViewModels' from: TinyUa.Security.Tests' to: TinyUa.Core.Binary' from: TinyUa.Security.Tests' to: TinyUa.Core' from: TinyUa.Security.Tests' to: TinyUa.Core.Logging' from: TinyUa.Security.Tests' to: TinyUa.Core.Security' from: TinyUa.Security.Tests' to: TinyUa.Core.Types' from: TinyUa.Security.Tests' to: TinyUa.Client.Connection' from: TinyUa.Security.Tests' to: TinyUa.Client.Services' from: TinyUa.Security.Tests' to: TinyUa.Client' from: TinyUa.Security.Tests' to: TinyUa.Client.Security' from: TinyUa.Security.Tests' to: TinyUa.Testing' from: TinyUa.Security.Tests' to: TinyUa.Explorer.Services' from: TinyUa.Security.Tests' to: TinyUa.CertGen' from: TinyUa.Security.Tests' to: TinyUa.Core.Security.Certificates' from: TinyUa.Security.Tests' to: TinyUa.Transport' from: TinyUa.Security.Tests' to: TinyUa.Client.Subscriptions.

**Classes:** TinyUa.Core.Binary.NodeIdCodec; TinyUa.Core.Binary.VariantCodec; TinyUa.Core.Binary.ExpandedNodeIdCodec; TinyUa.Core.Binary.QualifiedNameCodec; TinyUa.Core.Binary.LocalizedTextCodec; TinyUa.Core.IDecodable; TinyUa.Core.IEncodable; TinyUa.Core.Security.Certificates.CertificateValidator; TinyUa.Core.Security.Cryptography.AesCryptography; TinyUa.Core.Security.Cryptography.RsaCryptography; TinyUa.Core.Security.Policies.Aes128Sha256RsaOaepPolicy; TinyUa.Core.Security.Policies.Aes256Sha256RsaPssPolicy; TinyUa.Core.Security.Policies.Basic256Sha256Policy; TinyUa.Core.Security.Policies.SecurityPolicyBase; TinyUa.Core.Security.SecurityPolicyFactory; TinyUa.Core.Security.UserIdentityToken; TinyUa.Core.Types.NodeId; TinyUa.Core.Types.Header; TinyUa.Core.Types.Hello; TinyUa.Core.Types.Acknowledge; TinyUa.Core.Types.ErrorMessage; TinyUa.Core.Types.SequenceHeader; TinyUa.Core.Types.ISecurityHeader; TinyUa.Core.Types.SymmetricAlgorithmHeader; TinyUa.Core.Types.AsymmetricAlgorithmHeader; TinyUa.Core.Types.QualifiedName; TinyUa.Core.Types.LocalizedText; TinyUa.Core.Types.DataValue; TinyUa.Core.Types.ExtensionObject; TinyUa.Core.Binary.NodeIdCodec; TinyUa.Core.Binary.VariantCodec; TinyUa.Core.Binary.ExpandedNodeIdCodec; TinyUa.Core.Binary.QualifiedNameCodec; TinyUa.Core.Binary.LocalizedTextCodec; TinyUa.Core.IDecodable; TinyUa.Core.IEncodable; TinyUa.Core.Security.Certificates.CertificateValidator; TinyUa.Core.Security.Cryptography.AesCryptography; TinyUa.Core.Security.Cryptography.RsaCryptography; TinyUa.Core.Security.Policies.Aes128Sha256RsaOaepPolicy; TinyUa.Core.Security.Policies.Aes256Sha256RsaPssPolicy; TinyUa.Core.Security.Policies.Basic256Sha256Policy; TinyUa.Core.Security.Policies.SecurityPolicyBase; TinyUa.Core.Security.SecurityPolicyFactory; TinyUa.Core.Security.UserIdentityToken; TinyUa.Core.Types.NodeId; TinyUa.Core.Types.Header; TinyUa.Core.Types.Hello; TinyUa.Core.Types.Acknowledge; TinyUa.Core.Types.ErrorMessage; TinyUa.Core.Types.SequenceHeader; TinyUa.Core.Types.ISecurityHeader; TinyUa.Core.Types.SymmetricAlgorithmHeader; TinyUa.Core.Types.AsymmetricAlgorithmHeader; TinyUa.Core.Types.QualifiedName; TinyUa.Core.Types.LocalizedText; TinyUa.Core.Types.DataValue; TinyUa.Core.Types.ExtensionObject; TinyUa.Core.Binary.NodeIdCodec; TinyUa.Core.Binary.VariantCodec; TinyUa.Core.Binary.ExpandedNodeIdCodec; TinyUa.Core.Binary.QualifiedNameCodec; TinyUa.Core.Binary.LocalizedTextCodec; TinyUa.Core.IDecodable; TinyUa.Core.IEncodable; TinyUa.Core.Security.Certificates.CertificateValidator; TinyUa.Core.Security.Cryptography.AesCryptography; TinyUa.Core.Security.Cryptography.RsaCryptography; TinyUa.Core.Security.Policies.Aes128Sha256RsaOaepPolicy; TinyUa.Core.Security.Policies.Aes256Sha256RsaPssPolicy; TinyUa.Core.Security.Policies.Basic256Sha256Policy; TinyUa.Core.Security.Policies.SecurityPolicyBase; TinyUa.Core.Security.SecurityPolicyFactory; TinyUa.Core.Security.UserIdentityToken; TinyUa.Core.Types.NodeId; TinyUa.Core.Types.Header; TinyUa.Core.Types.Hello; TinyUa.Core.Types.Acknowledge; TinyUa.Core.Types.ErrorMessage; TinyUa.Core.Types.SequenceHeader; TinyUa.Core.Types.ISecurityHeader; TinyUa.Core.Types.SymmetricAlgorithmHeader; TinyUa.Core.Types.AsymmetricAlgorithmHeader; TinyUa.Core.Types.QualifiedName; TinyUa.Core.Types.LocalizedText; TinyUa.Core.Types.DataValue; TinyUa.Core.Types.ExtensionObject; TinyUa.Core.Binary.NodeIdCodec; TinyUa.Core.Binary.VariantCodec; TinyUa.Core.Binary.ExpandedNodeIdCodec; TinyUa.Core.Binary.QualifiedNameCodec; TinyUa.Core.Binary.LocalizedTextCodec; TinyUa.Core.IDecodable; TinyUa.Core.IEncodable; TinyUa.Core.Security.Certificates.CertificateValidator; TinyUa.Core.Security.Cryptography.AesCryptography; TinyUa.Core.Security.Cryptography.RsaCryptography; TinyUa.Core.Security.Policies.Aes128Sha256RsaOaepPolicy; TinyUa.Core.Security.Policies.Aes256Sha256RsaPssPolicy; TinyUa.Core.Security.Policies.Basic256Sha256Policy; TinyUa.Core.Security.Policies.SecurityPolicyBase; TinyUa.Core.Security.SecurityPolicyFactory; TinyUa.Core.Security.UserIdentityToken; TinyUa.Core.Types.NodeId; TinyUa.Core.Types.Header; TinyUa.Core.Types.Hello; TinyUa.Core.Types.Acknowledge; TinyUa.Core.Types.ErrorMessage; TinyUa.Core.Types.SequenceHeader; TinyUa.Core.Types.ISecurityHeader; TinyUa.Core.Types.SymmetricAlgorithmHeader; TinyUa.Core.Types.AsymmetricAlgorithmHeader; TinyUa.Core.Types.QualifiedName; TinyUa.Core.Types.LocalizedText; TinyUa.Core.Types.DataValue; TinyUa.Core.Types.ExtensionObject; TinyUa.Core.Binary.NodeIdCodec; TinyUa.Core.Binary.VariantCodec; TinyUa.Core.Binary.ExpandedNodeIdCodec; TinyUa.Core.Binary.QualifiedNameCodec; TinyUa.Core.Binary.LocalizedTextCodec; TinyUa.Core.IDecodable; TinyUa.Core.IEncodable; TinyUa.Core.Security.Certificates.CertificateValidator; TinyUa.Core.Security.Cryptography.AesCryptography; TinyUa.Core.Security.Cryptography.RsaCryptography; TinyUa.Core.Security.Policies.Aes128Sha256RsaOaepPolicy; TinyUa.Core.Security.Policies.Aes256Sha256RsaPssPolicy; TinyUa.Core.Security.Policies.Basic256Sha256Policy; TinyUa.Core.Security.Policies.SecurityPolicyBase; TinyUa.Core.Security.SecurityPolicyFactory; TinyUa.Core.Security.UserIdentityToken; TinyUa.Core.Types.NodeId; TinyUa.Core.Types.Header; TinyUa.Core.Types.Hello; TinyUa.Core.Types.Acknowledge; TinyUa.Core.Types.ErrorMessage; TinyUa.Core.Types.SequenceHeader; TinyUa.Core.Types.ISecurityHeader; TinyUa.Core.Types.SymmetricAlgorithmHeader; TinyUa.Core.Types.AsymmetricAlgorithmHeader; TinyUa.Core.Types.QualifiedName; TinyUa.Core.Types.LocalizedText; TinyUa.Core.Types.DataValue; TinyUa.Core.Types.ExtensionObject; TinyUa.Core.Binary.NodeIdCodec; TinyUa.Core.Binary.VariantCodec; TinyUa.Core.Binary.ExpandedNodeIdCodec; TinyUa.Core.Binary.QualifiedNameCodec; TinyUa.Core.Binary.LocalizedTextCodec; TinyUa.Core.IDecodable; TinyUa.Core.IEncodable; TinyUa.Core.Security.Certificates.CertificateValidator; TinyUa.Core.Security.Cryptography.AesCryptography; TinyUa.Core.Security.Cryptography.RsaCryptography; TinyUa.Core.Security.Policies.Aes128Sha256RsaOaepPolicy; TinyUa.Core.Security.Policies.Aes256Sha256RsaPssPolicy; TinyUa.Core.Security.Policies.Basic256Sha256Policy; TinyUa.Core.Security.Policies.SecurityPolicyBase; TinyUa.Core.Security.SecurityPolicyFactory; TinyUa.Core.Security.UserIdentityToken; TinyUa.Core.Types.NodeId; TinyUa.Core.Types.Header; TinyUa.Core.Types.Hello; TinyUa.Core.Types.Acknowledge; TinyUa.Core.Types.ErrorMessage; TinyUa.Core.Types.SequenceHeader; TinyUa.Core.Types.ISecurityHeader; TinyUa.Core.Types.SymmetricAlgorithmHeader; TinyUa.Core.Types.AsymmetricAlgorithmHeader; TinyUa.Core.Types.QualifiedName; TinyUa.Core.Types.LocalizedText; TinyUa.Core.Types.DataValue; TinyUa.Core.Types.ExtensionObject; TinyUa.Core.Binary.NodeIdCodec; TinyUa.Core.Binary.VariantCodec; TinyUa.Core.Binary.ExpandedNodeIdCodec; TinyUa.Core.Binary.QualifiedNameCodec; TinyUa.Core.Binary.LocalizedTextCodec; TinyUa.Core.IDecodable; TinyUa.Core.IEncodable; TinyUa.Core.Security.Certificates.CertificateValidator; TinyUa.Core.Security.Cryptography.AesCryptography; TinyUa.Core.Security.Cryptography.RsaCryptography; TinyUa.Core.Security.Policies.Aes128Sha256RsaOaepPolicy; TinyUa.Core.Security.Policies.Aes256Sha256RsaPssPolicy; TinyUa.Core.Security.Policies.Basic256Sha256Policy; TinyUa.Core.Security.Policies.SecurityPolicyBase; TinyUa.Core.Security.SecurityPolicyFactory; TinyUa.Core.Security.UserIdentityToken; TinyUa.Core.Types.NodeId; TinyUa.Core.Types.Header; TinyUa.Core.Types.Hello; TinyUa.Core.Types.Acknowledge; TinyUa.Core.Types.ErrorMessage; TinyUa.Core.Types.SequenceHeader; TinyUa.Core.Types.ISecurityHeader; TinyUa.Core.Types.SymmetricAlgorithmHeader; TinyUa.Core.Types.AsymmetricAlgorithmHeader; TinyUa.Core.Types.QualifiedName; TinyUa.Core.Types.LocalizedText; TinyUa.Core.Types.DataValue; TinyUa.Core.Types.ExtensionObject; TinyUa.Core.Binary.NodeIdCodec; TinyUa.Core.Binary.VariantCodec; TinyUa.Core.Binary.ExpandedNodeIdCodec; TinyUa.Core.Binary.QualifiedNameCodec; TinyUa.Core.Binary.LocalizedTextCodec; TinyUa.Core.IDecodable; TinyUa.Core.IEncodable; TinyUa.Core.Security.Certificates.CertificateValidator; TinyUa.Core.Security.Cryptography.AesCryptography; TinyUa.Core.Security.Cryptography.RsaCryptography; TinyUa.Core.Security.Policies.Aes128Sha256RsaOaepPolicy; TinyUa.Core.Security.Policies.Aes256Sha256RsaPssPolicy; TinyUa.Core.Security.Policies.Basic256Sha256Policy; TinyUa.Core.Security.Policies.SecurityPolicyBase; TinyUa.Core.Security.SecurityPolicyFactory; TinyUa.Core.Security.UserIdentityToken; TinyUa.Core.Types.NodeId; TinyUa.Core.Types.Header; TinyUa.Core.Types.Hello; TinyUa.Core.Types.Acknowledge; TinyUa.Core.Types.ErrorMessage; TinyUa.Core.Types.SequenceHeader; TinyUa.Core.Types.ISecurityHeader; TinyUa.Core.Types.SymmetricAlgorithmHeader; TinyUa.Core.Types.AsymmetricAlgorithmHeader; TinyUa.Core.Types.QualifiedName; TinyUa.Core.Types.LocalizedText; TinyUa.Core.Types.DataValue; TinyUa.Core.Types.ExtensionObject; TinyUa.Core.Binary.NodeIdCodec; TinyUa.Core.Binary.VariantCodec; TinyUa.Core.Binary.ExpandedNodeIdCodec; TinyUa.Core.Binary.QualifiedNameCodec; TinyUa.Core.Binary.LocalizedTextCodec; TinyUa.Core.IDecodable; TinyUa.Core.IEncodable; TinyUa.Core.Security.Certificates.CertificateValidator; TinyUa.Core.Security.Cryptography.AesCryptography; TinyUa.Core.Security.Cryptography.RsaCryptography; TinyUa.Core.Security.Policies.Aes128Sha256RsaOaepPolicy; TinyUa.Core.Security.Policies.Aes256Sha256RsaPssPolicy; TinyUa.Core.Security.Policies.Basic256Sha256Policy; TinyUa.Core.Security.Policies.SecurityPolicyBase; TinyUa.Core.Security.SecurityPolicyFactory; TinyUa.Core.Security.UserIdentityToken; TinyUa.Core.Types.NodeId; TinyUa.Core.Types.Header; TinyUa.Core.Types.Hello; TinyUa.Core.Types.Acknowledge; TinyUa.Core.Types.ErrorMessage; TinyUa.Core.Types.SequenceHeader; TinyUa.Core.Types.ISecurityHeader; TinyUa.Core.Types.SymmetricAlgorithmHeader; TinyUa.Core.Types.AsymmetricAlgorithmHeader; TinyUa.Core.Types.QualifiedName; TinyUa.Core.Types.LocalizedText; TinyUa.Core.Types.DataValue; TinyUa.Core.Types.ExtensionObject

**Emerged in:** 83a3541d80

**How:** The smell was already there in 83a3541d80 ("initialize repository"). That commit added all the code at once: the Core, Transport, Client, Explorer, Example, Benchmarks and test projects, about 23 namespaces in all. The Client.* namespaces (then named TinyUa.Core.Client.*) and the test, benchmark and Explorer namespaces each reached into many Core namespaces (Binary, Types, Security, Logging, Certificates, Transport) and into one another. By my estimate from the using directives, that comes to roughly 75–80 dependencies among about 23 namespaces, an average degree near 6.5–7, already above 5. This is an approximation from the using lines, not an exact per-type count, so the exact figure is uncertain. The parent commit 4052e14720 had no code at all.

**Timeline:**

- `83a3541d80`: Initial import of all projects and namespaces. Client.Connection, Client.Services, Client.Subscriptions, UaClient, Transport, the Explorer view models and the two test projects each depend on many Core namespaces and on each other, so by my estimate the average degree was already above 5.
- `b4ebba884e`: "fix namespace" renamed TinyUa.Core.Client.* to TinyUa.Client.* and TinyUa.Core.Transport to TinyUa.Transport. The same dense dependencies remained, now between the renamed components.
- `32f512e271`: Added the TinyUa.CertGen project, a new component that later gained an incoming dependency from the security tests.
- `0cd1d59c23`: "refactoring all" added the TinyUa.Client.Security namespace (ClientCertificateProvider, UserIdentityFactory), which depends on Client, Connection, Services, Core.Security, Certificates, Logging and Types. It also added ConnectionOrchestrator, ClientBuilder and PublishEngine, which bring more cross-namespace dependencies, so the structure became denser.
- `0f3ce6451a`: Added TinyUa.Testing (UaFaultProxy) inside the client test project. Client.Tests, and later the benchmarks and security tests, depend on it.
- `e81fe8195b`: Added test files such as AuditToolRegressionTests and AuditLifecycleRegressionTests. They make TinyUa.Security.Tests depend on TinyUa.CertGen, TinyUa.Explorer.Services and TinyUa.Testing, which adds more dependencies.

## 2. Scattered Functionality in TinyUa.Benchmarks (TinyUa.Benchmarks)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Testing

**Classes:** TinyUa.Client.UaClient; TinyUa.Testing.UaFaultProxy; TinyUa.Client.UaClientOptions

**Emerged in:** dd04f61e46

**How:** Commit dd04f61e46 added KepwareSecurityBenchmark. Two of its methods, CheckTrustRemovalAsync and ExerciseAsync, call UaClient methods (RunAsync, RenewChannelNowAsync, ReadAsync, DeleteSubscriptionAsync) and UaFaultProxy.DropConnections from TinyUa.Testing, and ExerciseAsync also calls UaClientOptions.Clone. Before this commit only ConnectionFaultBenchmark.CancelHandshakeAsync called exactly {TinyUa.Client, TinyUa.Testing}, and one method is not enough for the smell.

**Timeline:**

- `0f3ce6451a`: Added UaFaultProxy (namespace TinyUa.Testing) in TinyUa.Client.Tests/Testing and linked it into the benchmark project. Also added ConnectionFaultBenchmark, whose CancelHandshakeAsync calls UaClient methods and UaFaultProxy.DropConnections. That made it the first method with this set of called components.
- `dd04f61e46`: Added KepwareSecurityBenchmark. Its CheckTrustRemovalAsync and ExerciseAsync each call only UaClient/UaClientOptions (Clone) methods and UaFaultProxy.DropConnections, so several methods now share the set {TinyUa.Client, TinyUa.Testing} and the smell appears.

## 3. Scattered Functionality in TinyUa.Benchmarks (TinyUa.Benchmarks)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Client.Subscriptions

**Classes:** TinyUa.Client.ClientBuilder; TinyUa.Client.UaClient; TinyUa.Client.Subscriptions.Subscription

**Emerged in:** 10dc451dc6

**How:** Commit 10dc451dc6 added KepwareTest. Its RunAsync calls UaClient and ClientBuilder methods (ConnectTo, WithSecurity, BuildAndRunAsync, ReadValueAsync, BrowseAsync, SubscribeAsync) and Subscription.Dispose. Program.BenchSubscribeAsync already called UaClient.SubscribeAsync and Subscription.Dispose, so this made a second method calling exactly {TinyUa.Client, TinyUa.Client.Subscriptions}.

**Timeline:**

- `83a3541d80`: Initial import. Program.BenchSubscribeAsync calls client.SubscribeAsync and sub.Dispose (then in the namespaces TinyUa.Core.Client and TinyUa.Core.Client.Subscriptions). It is the only method with this pattern.
- `b4ebba884e`: Renamed the namespaces to TinyUa.Client and TinyUa.Client.Subscriptions, which gave the components their current names.
- `0cd1d59c23`: Added the fluent UaClient.ConnectTo / ClientBuilder API in TinyUa.Client.
- `10dc451dc6`: Added KepwareTest.RunAsync. It calls ClientBuilder and UaClient methods and Subscription.Dispose, making a second method with the set {TinyUa.Client, TinyUa.Client.Subscriptions}. The smell emerges here.
- `a39864c833`: Added SubscriptionStressBenchmark (RunFastCallbackScenarioAsync and RunSlowCallbackScenarioAsync) and NoneKepwareBenchmark.VerifyWaitBackpressureAsync. Each calls UaClient.SubscribeAsync and Subscription.Dispose, which spreads the concern further.

## 4. Scattered Functionality in TinyUa.Benchmarks (TinyUa.Benchmarks)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Types

**Classes:** TinyUa.Client.ClientBuilder; TinyUa.Client.UaClient; TinyUa.Core.Types.StatusCode; TinyUa.Core.Types.NodeId

**Emerged in:** a39864c833

**How:** Commit a39864c833 rewrote LatencyBenchmarks and added NoneKepwareBenchmark and MemoryKepwareBenchmark. Their methods (LatencyBenchmarks.RunAsync with StatusCode.ToString, NoneKepwareBenchmark.VerifyDemoChannelWritesAsync with StatusCode.GetStatusText and NodeId.ToString, MemoryKepwareBenchmark.RunAsync with NodeId.ToString) now call explicit TinyUa.Core.Types methods together with UaClient/ClientBuilder methods. Before this commit, no benchmark method called a Core.Types method explicitly.

**Timeline:**

- `83a3541d80`: Initial import. Program used UaClient and NodeId, but only through constructors and the UaClient API, without calling Core.Types methods.
- `0cd1d59c23`: Added the ClientBuilder fluent API (UaClient.ConnectTo, BuildAndRunAsync) to TinyUa.Client.
- `10dc451dc6`: Added LatencyBenchmarks and KepwareTest. They use ClientBuilder/UaClient methods but no Core.Types methods yet.
- `a39864c833`: LatencyBenchmarks.RunAsync gained wr.StatusCode.ToString(). The new NoneKepwareBenchmark.VerifyDemoChannelWritesAsync calls StatusCode.GetStatusText and NodeId.ToString, and the new MemoryKepwareBenchmark.RunAsync calls NodeId.ToString, each together with UaClient methods. Several methods now call exactly {TinyUa.Client, TinyUa.Core.Types}, so the smell emerges.

## 5. Cyclic Dependency in TinyUa.Client (TinyUa.Client)

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Client' TinyUa.Client.Subscriptions

**Classes:** TinyUa.Client.UaClient; TinyUa.Client.BinaryDecoderExtensions; TinyUa.Client.Subscriptions.PublishEngine; TinyUa.Client.Subscriptions.SubscriptionRouter

**Emerged in:** e81fe8195b

**How:** In e81fe8195b `UaClient.IsConnectionError` went from private to internal static, and `PublishEngine` (TinyUa.Client.Subscriptions) began calling `UaClient.IsConnectionError(ex)`. This added a Subscriptions → Client edge on top of the existing Client → Subscriptions dependency (UaClient uses SubscriptionRouter, SubscriptionRegistry and SubscriptionManager), which closed the two-component cycle. At the parent commit 605a4b2963 no Subscriptions type named any TinyUa.Client type.

**Timeline:**

- `83a3541d80`: Initial import: UaClient creates and uses SubscriptionRouter and SubscriptionManager (namespaces were still TinyUa.Core.Client.*). Nothing pointed back from Subscriptions.
- `b4ebba884e`: 'fix namespace' renamed the namespaces to TinyUa.Client and TinyUa.Client.Subscriptions, creating both components with a one-way Client → Subscriptions dependency.
- `0cd1d59c23`: 'refactoring all' added PublishEngine and SubscriptionRegistry to Subscriptions. UaClient now also uses SubscriptionRegistry.
- `e81fe8195b`: IsConnectionError made internal. PublishEngine calls UaClient.IsConnectionError, so Subscriptions → Client and the cycle appears.
- `1783536852`: SubscriptionManager throws UaConnectionException, adding another back edge to TinyUa.Client.
- `02877cbc3f`: SubscriptionRouter throws UaConnectionException and Subscription.Recovery calls UaClient.IsConnectionError, adding more back edges.

## 6. Cyclic Dependency in TinyUa.Client (TinyUa.Client)

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Client' TinyUa.Client.Subscriptions' TinyUa.Client.Connection

**Classes:** TinyUa.Client.UaClient; TinyUa.Client.BinaryDecoderExtensions; TinyUa.Client.Subscriptions.PublishEngine; TinyUa.Client.Subscriptions.SubscriptionRouter; TinyUa.Client.Connection.ConnectionOrchestrator; TinyUa.Client.Connection.ReconnectEngine; TinyUa.Client.Connection.UaConnection

**Emerged in:** b4ebba884e

**How:** The cycle got its current component names in b4ebba884e ('fix namespace'), which renamed TinyUa.Core.Client.* to TinyUa.Client.*. The edges it needs were already in the code: UaClient → SubscriptionRouter (Client → Subscriptions), SubscriptionRouter → UaConnection (Subscriptions → Connection) and ReconnectEngine → UaClientOptions (Connection → Client). The same cycle had existed under the old namespaces since the initial import.

**Timeline:**

- `83a3541d80`: Initial import with UaClient → SubscriptionRouter, SubscriptionRouter → UaConnection and ReconnectEngine → UaClientOptions, all under TinyUa.Core.Client.* namespaces.
- `b4ebba884e`: Namespace rename to TinyUa.Client, TinyUa.Client.Subscriptions and TinyUa.Client.Connection. The three-component cycle exists under these names from here on.
- `0cd1d59c23`: Added ConnectionOrchestrator, which takes UaClientOptions (another Connection → Client edge), and PublishEngine on the Subscriptions side.
- `e81fe8195b`: PublishEngine calls UaClient.IsConnectionError, tightening the coupling between the cycle's components.

## 7. Cyclic Dependency in TinyUa.Client (TinyUa.Client)

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Client' TinyUa.Client.Subscriptions' TinyUa.Client.Connection' TinyUa.Client.Security

**Classes:** TinyUa.Client.UaClient; TinyUa.Client.BinaryDecoderExtensions; TinyUa.Client.Subscriptions.PublishEngine; TinyUa.Client.Subscriptions.SubscriptionRouter; TinyUa.Client.Connection.ConnectionOrchestrator; TinyUa.Client.Connection.ReconnectEngine; TinyUa.Client.Connection.UaConnection; TinyUa.Client.Security.ClientCertificateProvider; TinyUa.Client.Security.ServerIdentity

**Emerged in:** 0cd1d59c23

**How:** 'refactoring all' (0cd1d59c23) created the TinyUa.Client.Security namespace. Its ClientCertificateProvider.LoadOrGenerate takes `CertificateOptions` (Security → Client), and the new ConnectionOrchestrator calls ClientCertificateProvider and UserIdentityFactory (Connection → Security). Together with the existing Client → Subscriptions → Connection path this closed a four-component cycle. The parent commit had no Security namespace.

**Timeline:**

- `b4ebba884e`: Namespace rename created the Client → Subscriptions (UaClient → SubscriptionRouter) and Subscriptions → Connection (SubscriptionRouter → UaConnection) edges under TinyUa.Client.* names.
- `0cd1d59c23`: Added the Security namespace: ClientCertificateProvider depends on CertificateOptions, and ConnectionOrchestrator depends on ClientCertificateProvider and UserIdentityFactory. The cycle emerges.
- `dd04f61e46`: Added Security.ServerIdentity, which takes SecurityOptions (Client) and is used on the connection side, adding more edges to the cycle.

## 8. Feature Concentration in TinyUa.Client (TinyUa.Client)

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [UaClient' ClientBuilder' ErrorMode' UaClientOptions' SecurityOptions' UserIdentityOptions' CertificateOptions]' [ClientStateMachine' ClientState]' [BinaryDecoderExtensions]' [TaskExtensions]' [UaConnectionException]' [UaOperationException]. LCC (Lack of Component Cohesion) = 0'46

**Classes:** TinyUa.Client.UaClient; TinyUa.Client.ClientBuilder; TinyUa.Client.ClientStateMachine; TinyUa.Client.BinaryDecoderExtensions; TinyUa.Client.TaskExtensions; TinyUa.Client.ClientState; TinyUa.Client.ErrorMode; TinyUa.Client.UaClientOptions; TinyUa.Client.SecurityOptions; TinyUa.Client.UserIdentityOptions; TinyUa.Client.CertificateOptions; TinyUa.Client.UaConnectionException; TinyUa.Client.UaOperationException

**Emerged in:** b4ebba884e

**How:** The TinyUa.Client component first existed in b4ebba884e, which renamed the TinyUa.Core.Client namespace. It held about 12 types (UaClient with its nested ClientBuilder, ClientState, ErrorMode, the options classes, two exceptions, BinaryDecoderExtensions and TaskExtensions). No type of the component uses BinaryDecoderExtensions or TaskExtensions and they use none, so there were at least 3 groups and LCC was at least 0.25. The same types existed under the old namespace since the initial import.

**Timeline:**

- `83a3541d80`: Initial import of UaClient, ClientState, the UaClientOptions family, the exceptions and the two extension classes under TinyUa.Core.Client.
- `b4ebba884e`: Namespace rename makes them the TinyUa.Client component, with the isolated BinaryDecoderExtensions and TaskExtensions groups.
- `0cd1d59c23`: Added ClientStateMachine and moved ClientBuilder into ClientBuilder.cs (a partial UaClient). This produced the separate [ClientStateMachine, ClientState] group the tool reports.

## 9. Scattered Functionality in TinyUa.Client (TinyUa.Client)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Logging' TinyUa.Client.Connection' TinyUa.Client.Subscriptions

**Classes:** TinyUa.Core.Logging.SecurityDebugLogger; TinyUa.Client.Connection.ConnectionOrchestrator; TinyUa.Client.Connection.UaConnection; TinyUa.Core.Logging.LoggerExtensions; TinyUa.Client.Connection.ReconnectEngine; TinyUa.Client.Subscriptions.SubscriptionRegistry; TinyUa.Client.Subscriptions.Subscription

**Emerged in:** b4ebba884e

**How:** In b4ebba884e the namespaces became TinyUa.Client, TinyUa.Client.Connection and TinyUa.Client.Subscriptions, while TinyUa.Core.Logging already existed. At that point UaClient.StopAsyncCore (calls ReconnectEngine/UaConnection, Subscription.Dispose and logger LogDebug) and UaClient.OnConnectionLostAsync (calls LogWarning, Subscription.StopPublishing and ReconnectEngine.ReconnectAsync) each called exactly {Logging, Connection, Subscriptions}. The same orchestration code existed before under TinyUa.Core.Client.

**Timeline:**

- `83a3541d80`: Initial UaClient already combined logging, connection and subscription calls in its stop and connection-lost handlers (old namespaces).
- `b4ebba884e`: Namespace rename. StopAsyncCore and OnConnectionLostAsync now call exactly TinyUa.Core.Logging, TinyUa.Client.Connection and TinyUa.Client.Subscriptions.
- `0cd1d59c23`: Refactor added ConnectionOrchestrator and SubscriptionRegistry. UaClient's stop and connection-lost methods now go through SubscriptionRegistry (DrainForShutdown, Snapshot), ReconnectEngine and the logger, keeping the same set of called components.

## 10. Unstable Dependency in TinyUa.Client (TinyUa.Client)

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Client.Subscriptions' TinyUa.Client.Services

**Classes:** TinyUa.Client.SubscriptionDispatchOptions; TinyUa.Client.ResponseHeader; TinyUa.Client.DiagnosticInfo

**Emerged in:** b4ebba884e

**How:** Uncertain: I estimated the instabilities instead of computing them exactly. b4ebba884e created TinyUa.Client and TinyUa.Client.Subscriptions with UaClient depending on Subscriptions types. My rough counts give Subscriptions (many service types used, few dependents) a higher instability (~0.85) than TinyUa.Client (~0.79), so the smell probably appeared there. Services joined the smell later, as TinyUa.Client gained dependents.

**Timeline:**

- `83a3541d80`: Initial import: UaClient depends on subscription and service types, and BinaryDecoderExtensions uses ResponseHeader (old namespaces).
- `b4ebba884e`: Namespace rename creates TinyUa.Client, TinyUa.Client.Subscriptions and TinyUa.Client.Services with these dependencies (estimated emergence).
- `a39864c833`: Added SubscriptionDispatchOptions, used by UaClientOptions and ClientBuilder (the Subscriptions participant reported).
- `605a4b2963`: BinaryDecoderExtensions.SkipDiagnosticInfos now calls DiagnosticInfo.Decode, adding the DiagnosticInfo dependency on Services.

## 11. Cyclic Dependency in TinyUa.Client.Connection (TinyUa.Client)

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Client.Connection' TinyUa.Client.Security

**Classes:** TinyUa.Client.Connection.ConnectionOrchestrator; TinyUa.Client.Connection.ReconnectEngine; TinyUa.Client.Connection.UaConnection; TinyUa.Client.Security.ClientCertificateProvider; TinyUa.Client.Security.ServerIdentity

**Emerged in:** dd04f61e46

**How:** dd04f61e46 added Security/ServerIdentity.cs, whose CheckSession calls `UaConnection.CheckSessionNonce(...)`. This created the first Security → Connection dependency. Connection had depended on Security since 0cd1d59c23 (ConnectionOrchestrator → ClientCertificateProvider), so the two-component cycle closed. Before this commit no Security type named a Connection type.

**Timeline:**

- `0cd1d59c23`: Security namespace created. ConnectionOrchestrator calls ClientCertificateProvider and UserIdentityFactory (Connection → Security).
- `dd04f61e46`: ServerIdentity added, referencing UaConnection.CheckSessionNonce (Security → Connection). The cycle emerges.

## 12. Scattered Functionality in TinyUa.Client.Connection (TinyUa.Client)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Logging' TinyUa.Client.Subscriptions

**Classes:** TinyUa.Client.UaClient; TinyUa.Core.Logging.LoggerExtensions; TinyUa.Client.Subscriptions.Subscription

**Emerged in:** dd04f61e46

**How:** dd04f61e46 added ReconnectEngine.TransferAsync, which calls UaClient.IsConnectionError, _logger.LogWarning and Subscription.AdoptTransfer. That made it the second Connection method calling exactly {TinyUa.Client, TinyUa.Core.Logging, TinyUa.Client.Subscriptions}, next to RepublishAsync (UaClient.IsConnectionError, logger, Subscription republish methods). At the parent commit only RepublishAsync matched.

**Timeline:**

- `e81fe8195b`: UaClient.IsConnectionError made internal so other components can call it.
- `1783536852`: ReconnectEngine's republish logic starts calling UaClient.IsConnectionError together with the logger and Subscription methods (one method).
- `dd04f61e46`: Added TransferAsync with the same mix of calls, giving a second method and the smell.

## 13. Unstable Dependency in TinyUa.Client.Discovery (TinyUa.Client)

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Transport' TinyUa.Client.Connection

**Classes:** TinyUa.Client.Discovery.SecurityTokenRequestType; TinyUa.Client.Discovery.OpenSecureChannelParameters; TinyUa.Client.Discovery.UaConnection

**Emerged in:** b4ebba884e

**How:** Estimated from type counts. In b4ebba884e Discovery became TinyUa.Client.Discovery, with EndpointDiscoverer using UaConnection, OpenSecureChannelParameters and SecurityTokenRequestType. Discovery had about 8 outgoing type dependencies and 1 dependent (SecuritySelectionViewModel), so I ≈ 0.89. Connection, with dozens of outgoing dependencies and about 4 dependents, came out higher (~0.9+).

**Timeline:**

- `83a3541d80`: Initial EndpointDiscoverer uses UaConnection and the transport channel parameter types (old namespaces).
- `b4ebba884e`: Namespace rename creates TinyUa.Client.Discovery, TinyUa.Client.Connection and TinyUa.Transport (estimated emergence).
- `0f3ce6451a`: ConnectionFaultBenchmark and ConnectionCancellationTests start using EndpointDiscoverer, which lowers Discovery's instability.
- `605a4b2963`: ConnectionDiagnostics adds another dependent of Discovery.
- `dd04f61e46`: KepwareSecurityBenchmark adds another dependent, lowering Discovery's instability further.

## 14. Unstable Dependency in TinyUa.Client.Security (TinyUa.Client)

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Client.Connection

**Classes:** TinyUa.Client.Security.UaConnection

**Emerged in:** dd04f61e46

**How:** dd04f61e46 added ServerIdentity to TinyUa.Client.Security, calling `UaConnection.CheckSessionNonce`. This was the first time Security depended on TinyUa.Client.Connection, a less stable component. Before it (ClientCertificateProvider and UserIdentityFactory only), Security named no Connection type.

**Timeline:**

- `0cd1d59c23`: Security namespace created without any dependency on Connection.
- `dd04f61e46`: ServerIdentity references UaConnection, creating the unstable dependency.

## 15. God Component in TinyUa.Client.Services (TinyUa.Client)

**Designite:** The tool detected the smell in this component because the component contains high number of classes. Number of classes in the component are: 74

**Classes:** TinyUa.Client.Services.BrowseDirection; TinyUa.Client.Services.TimestampsToReturn; TinyUa.Client.Services.ViewDescription; TinyUa.Client.Services.BrowseDescription; TinyUa.Client.Services.BrowseParameters; TinyUa.Client.Services.BrowseRequest; TinyUa.Client.Services.ReferenceDescription; TinyUa.Client.Services.BrowseResult; TinyUa.Client.Services.BrowseResponse; TinyUa.Client.Services.BrowseNextRequest; TinyUa.Client.Services.BrowseNextResponse; TinyUa.Client.Services.CloseSecureChannelRequest; TinyUa.Client.Services.DeleteMonitoredItemsParameters; TinyUa.Client.Services.DeleteMonitoredItemsRequest; TinyUa.Client.Services.DeleteMonitoredItemsResponse; TinyUa.Client.Services.DeleteSubscriptionsParameters; TinyUa.Client.Services.DeleteSubscriptionsRequest; TinyUa.Client.Services.DeleteSubscriptionsResponse; TinyUa.Client.Services.UserTokenPolicy; TinyUa.Client.Services.EndpointDescription; TinyUa.Client.Services.GetEndpointsRequest; TinyUa.Client.Services.GetEndpointsResponse; TinyUa.Client.Services.RequestHeader; TinyUa.Client.Services.ResponseHeader; TinyUa.Client.Services.DiagnosticInfo; TinyUa.Client.Services.OpenSecureChannelRequest; TinyUa.Client.Services.OpenSecureChannelResponse; TinyUa.Client.Services.SubscriptionAcknowledgement; TinyUa.Client.Services.PublishParameters; TinyUa.Client.Services.PublishRequest; TinyUa.Client.Services.MonitoredItemNotification; TinyUa.Client.Services.DataChangeNotificationData; TinyUa.Client.Services.NotificationMessage; TinyUa.Client.Services.PublishResult; TinyUa.Client.Services.PublishResponse; TinyUa.Client.Services.AttributeId; TinyUa.Client.Services.ReadValueId; TinyUa.Client.Services.ReadParameters; TinyUa.Client.Services.ReadRequest; TinyUa.Client.Services.ReadResponse; TinyUa.Client.Services.ReadResult; TinyUa.Client.Services.RepublishParameters; TinyUa.Client.Services.RepublishRequest; TinyUa.Client.Services.RepublishResponse; TinyUa.Client.Services.IServiceRequest; TinyUa.Client.Services.IServiceResponse; TinyUa.Client.Services.ApplicationType; TinyUa.Client.Services.ApplicationDescription; TinyUa.Client.Services.CreateSessionParameters; TinyUa.Client.Services.CreateSessionRequest; TinyUa.Client.Services.CreateSessionResponse; TinyUa.Client.Services.SignatureData; TinyUa.Client.Services.ActivateSessionParameters; TinyUa.Client.Services.ActivateSessionRequest; TinyUa.Client.Services.ActivateSessionResponse; TinyUa.Client.Services.CloseSessionRequest; TinyUa.Client.Services.CloseSessionResponse; TinyUa.Client.Services.MonitoringMode; TinyUa.Client.Services.MonitoringParameters; TinyUa.Client.Services.MonitoredItemCreateRequest; TinyUa.Client.Services.CreateSubscriptionParameters; TinyUa.Client.Services.CreateSubscriptionRequest; TinyUa.Client.Services.CreateSubscriptionResponse; TinyUa.Client.Services.CreateMonitoredItemsParameters; TinyUa.Client.Services.CreateMonitoredItemsRequest; TinyUa.Client.Services.MonitoredItemCreateResult; TinyUa.Client.Services.CreateMonitoredItemsResponse; TinyUa.Client.Services.TransferSubscriptionsRequest; TinyUa.Client.Services.TransferSubscriptionsResponse; TinyUa.Client.Services.WriteValue; TinyUa.Client.Services.WriteParameters; TinyUa.Client.Services.WriteRequest; TinyUa.Client.Services.WriteResponse; TinyUa.Client.Services.WriteResult

**Emerged in:** b4ebba884e

**How:** The ~70 request, response, parameter and enum types of the service layer were already in the initial import under TinyUa.Core.Client.Services. b4ebba884e renamed that namespace to TinyUa.Client.Services, so the component exceeded 30 types from the moment it existed.

**Timeline:**

- `83a3541d80`: Initial import of all service DTO files (about 70 types) under TinyUa.Core.Client.Services.
- `b4ebba884e`: Namespace renamed to TinyUa.Client.Services. God Component from this commit.
- `0cd1d59c23`: Added ServiceInterfaces.cs (IServiceRequest, IServiceResponse).
- `dd04f61e46`: Added TransferSubscriptionsRequest and TransferSubscriptionsResponse, reaching 74 types.

## 16. Scattered Functionality in TinyUa.Client.Services (TinyUa.Client)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Binary

**Classes:** TinyUa.Client.BinaryDecoderExtensions; TinyUa.Core.Binary.BinaryDecoder; TinyUa.Core.Binary.NodeIdCodec

**Emerged in:** b4ebba884e

**How:** In b4ebba884e BinaryDecoderExtensions moved from TinyUa.Core.Client to TinyUa.Client, and the service types became TinyUa.Client.Services. Response decoders such as DeleteSubscriptionsResponse.Decode and DeleteMonitoredItemsResponse.Decode call only CheckServiceFault and SkipDiagnosticInfos (TinyUa.Client) plus BinaryDecoder read methods (TinyUa.Core.Binary), so they call exactly the same two components.

**Timeline:**

- `83a3541d80`: Initial decoders call the BinaryDecoder extension methods and BinaryDecoder reads (old namespaces).
- `b4ebba884e`: Namespace rename puts the extensions in TinyUa.Client and the decoders in TinyUa.Client.Services. The smell appears.
- `605a4b2963`: Decoders switched to ReadArrayLength-style helpers on BinaryDecoder, still calling the same two components.

## 17. Scattered Functionality in TinyUa.Client.Services (TinyUa.Client)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Binary' TinyUa.Core.Types

**Classes:** TinyUa.Core.Binary.NodeIdCodec; TinyUa.Core.Binary.BinaryEncoder; TinyUa.Core.Types.ExtensionObject; TinyUa.Core.Binary.BinaryDecoder; TinyUa.Core.Types.NodeId; TinyUa.Core.Types.DataValue

**Emerged in:** b4ebba884e

**How:** Several Services methods call only TinyUa.Core.Binary and TinyUa.Core.Types: RequestHeader.Encode (NodeIdCodec.Encode, encoder writes, ExtensionObject.Encode), WriteValue.Encode (DataValue.Encode), and the MonitoredItemNotification and NotificationMessage decoders (DataValue.Decode and ExtensionObject.Decode with decoder reads). They first counted for the TinyUa.Client.Services component when b4ebba884e renamed TinyUa.Core.Client.Services.

**Timeline:**

- `83a3541d80`: Initial service encoders and decoders combine Core.Binary codecs with Core.Types Encode/Decode (old namespace).
- `b4ebba884e`: Namespace rename to TinyUa.Client.Services. The smell is reported in this component from here on.

## 18. Scattered Functionality in TinyUa.Client.Services (TinyUa.Client)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Binary' TinyUa.Core.Types

**Classes:** TinyUa.Client.BinaryDecoderExtensions; TinyUa.Core.Binary.BinaryDecoder; TinyUa.Core.Types.DataValue; TinyUa.Core.Types.ExtensionObject

**Emerged in:** b4ebba884e

**How:** After the b4ebba884e namespace rename, ReadResponse.Decode (CheckServiceFault, BinaryDecoder reads, DataValue.Decode) and CreateMonitoredItemsResponse.Decode (CheckServiceFault, reads, ExtensionObject.Decode, SkipDiagnosticInfos) each call exactly TinyUa.Client, TinyUa.Core.Binary and TinyUa.Core.Types.

**Timeline:**

- `83a3541d80`: Initial ReadResponse and CreateMonitoredItemsResponse decoders mix the extension methods, decoder reads and DataValue/ExtensionObject decoding (old namespaces).
- `b4ebba884e`: Namespace rename moves BinaryDecoderExtensions to TinyUa.Client and the decoders to TinyUa.Client.Services. The smell appears.

## 19. Unstable Dependency in TinyUa.Client.Services (TinyUa.Client)

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Transport

**Classes:** TinyUa.Client.Services.OpenSecureChannelParameters; TinyUa.Client.Services.ChannelSecurityToken; TinyUa.Client.Services.OpenSecureChannelResult

**Emerged in:** b4ebba884e

**How:** Estimated from type counts. b4ebba884e created TinyUa.Transport (from TinyUa.Core.Transport) and TinyUa.Client.Services, where OpenSecureChannelRequest and OpenSecureChannelResponse use OpenSecureChannelParameters, OpenSecureChannelResult and ChannelSecurityToken. My counts give Transport about 16 outgoing and 8 incoming type dependencies (I ≈ 0.67), and Services about 25 outgoing and 20 incoming (I ≈ 0.56).

**Timeline:**

- `83a3541d80`: Initial ProtocolTypes.cs already uses the transport channel parameter and result types (old namespaces).
- `b4ebba884e`: Namespace rename creates TinyUa.Transport and TinyUa.Client.Services with this dependency (estimated emergence).

## 20. Feature Concentration in TinyUa.Client.Subscriptions (TinyUa.Client)

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [PublishEngine' Subscription' SubscriptionManager' MonitoredItem' SubscriptionRegistry' Creation' SubscriptionRouter' NotificationOverflowPolicy' SubscriptionDispatchOptions]' [DispatchItem]. LCC (Lack of Component Cohesion) = 0'2

**Classes:** TinyUa.Client.Subscriptions.PublishEngine; TinyUa.Client.Subscriptions.Subscription; TinyUa.Client.Subscriptions.NotificationOverflowPolicy; TinyUa.Client.Subscriptions.SubscriptionDispatchOptions; TinyUa.Client.Subscriptions.SubscriptionManager; TinyUa.Client.Subscriptions.MonitoredItem; TinyUa.Client.Subscriptions.DispatchItem; TinyUa.Client.Subscriptions.SubscriptionRegistry; TinyUa.Client.Subscriptions.Creation; TinyUa.Client.Subscriptions.SubscriptionRouter

**Emerged in:** a39864c833

**How:** a39864c833 ('add subscription backpressure') added SubscriptionDispatchOptions, NotificationOverflowPolicy and the private nested DispatchItem inside Subscription, bringing Subscriptions from 6 to 9 types. The tool puts DispatchItem in a group of its own (per the tool's grouping, although Subscription constructs it), so LCC = 2/9 ≈ 0.22. At the parent commit the 6 types formed one group.

**Timeline:**

- `0cd1d59c23`: Added PublishEngine and SubscriptionRegistry: 6 types, all connected.
- `a39864c833`: Added SubscriptionDispatchOptions, NotificationOverflowPolicy and the nested DispatchItem. DispatchItem forms a separate group and the smell emerges.
- `02877cbc3f`: Added the nested SubscriptionRegistry.Creation class, giving 10 types and LCC 0.2.

## 21. Unstable Dependency in TinyUa.Client.Subscriptions (TinyUa.Client)

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Client.Connection

**Classes:** TinyUa.Client.Subscriptions.UaConnection

**Emerged in:** b4ebba884e

**How:** Estimated from type counts. Since b4ebba884e's rename, SubscriptionRouter in TinyUa.Client.Subscriptions has depended on UaConnection in TinyUa.Client.Connection. My counts give Subscriptions about 35 outgoing and 6 incoming type dependencies (I ≈ 0.85), and Connection more outgoing dependencies with only about 4 dependents (I ≈ 0.9+).

**Timeline:**

- `83a3541d80`: Initial SubscriptionRouter holds a UaConnection (old namespaces).
- `b4ebba884e`: Namespace rename creates TinyUa.Client.Subscriptions and TinyUa.Client.Connection with this dependency (estimated emergence).

## 22. Feature Concentration in TinyUa.Client.Tests (TinyUa.Client.Tests)

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [AuditSubscriptionRegressionTests]' [ConcurrencyTests' LiveServerFactAttribute' OpcUaClientTests]' [ConnectionCancellationTests]' [DataChangeHandlerExTests]' [KeepAliveManagerTests]' [ReliabilityFixTests]' [ServerCompatibilityTests]' [StandardMappingTests]' [SubscriptionDispatchTests' RecoveryRouter]' [SubscriptionRecoveryTests' Router]' [VariantArrayCodecTests]. LCC (Lack of Component Cohesion) = 0'73

**Classes:** TinyUa.Client.Tests.AuditSubscriptionRegressionTests; TinyUa.Client.Tests.ConcurrencyTests; TinyUa.Client.Tests.ConnectionCancellationTests; TinyUa.Client.Tests.DataChangeHandlerExTests; TinyUa.Client.Tests.KeepAliveManagerTests; TinyUa.Client.Tests.LiveServerFactAttribute; TinyUa.Client.Tests.OpcUaClientTests; TinyUa.Client.Tests.ReliabilityFixTests; TinyUa.Client.Tests.ServerCompatibilityTests; TinyUa.Client.Tests.StandardMappingTests; TinyUa.Client.Tests.SubscriptionDispatchTests; TinyUa.Client.Tests.RecoveryRouter; TinyUa.Client.Tests.SubscriptionRecoveryTests; TinyUa.Client.Tests.Router; TinyUa.Client.Tests.VariantArrayCodecTests

**Emerged in:** a39864c833

**How:** Commit a39864c833 added ReliabilityFixTests and SubscriptionDispatchTests. That took the TinyUa.Client.Tests namespace from 5 types to 7 (ConcurrencyTests, OpcUaClientTests, DataChangeHandlerExTests, VariantArrayCodecTests, KeepAliveManagerTests, ReliabilityFixTests, SubscriptionDispatchTests), which passes the more-than-5-types threshold. None of these test classes depends on another, so each is its own group and LCC (groups/types) is far above 0.2.

**Timeline:**

- `83a3541d80`: Initial import adds ConcurrencyTests and OpcUaClientTests (in OpcUaClientRobustnessTests.cs) to the TinyUa.Client.Tests namespace, 2 types.
- `8f1805976d`: Adds DataChangeHandlerExTests and VariantArrayCodecTests, two more independent test classes (4 types).
- `cd899e2261`: Adds KeepAliveManagerTests (5 types, still not above the threshold).
- `a39864c833`: Adds ReliabilityFixTests and SubscriptionDispatchTests, giving 7 unrelated types. The smell emerges here.
- `0f3ce6451a`: Adds ConnectionCancellationTests, another independent group.
- `605a4b2963`: Adds ServerCompatibilityTests, another independent group.
- `e81fe8195b`: Adds AuditSubscriptionRegressionTests (independent) and LiveServerFactAttribute. LiveServerFactAttribute is used by ConcurrencyTests and OpcUaClientTests, which joins those three into one group.
- `02877cbc3f`: Adds SubscriptionRecoveryTests with its nested Router and the nested RecoveryRouter in SubscriptionDispatchTests, which adds a new group and more types.
- `dd04f61e46`: Adds StandardMappingTests, another independent group (11 groups / 15 types, LCC 0.73).

## 23. Scattered Functionality in TinyUa.Client.Tests (TinyUa.Client.Tests)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Binary' TinyUa.Client

**Classes:** TinyUa.Core.Binary.NodeIdCodec; TinyUa.Core.Binary.BinaryEncoder; TinyUa.Client.BinaryDecoderExtensions; TinyUa.Core.Binary.BinaryDecoder

**Emerged in:** 605a4b2963

**How:** Commit 605a4b2963 added ServerCompatibilityTests. In it, ServiceFault_WithDiagnosticStrings_PreservesOriginalStatus and DiagnosticArray_WithNestedDiagnostic_DoesNotConsumeFollowingData both call BinaryEncoder/BinaryDecoder/NodeIdCodec methods (TinyUa.Core.Binary) and the BinaryDecoderExtensions.CheckServiceFault/SkipDiagnosticInfos extensions (TinyUa.Client), and nothing else. So two methods call exactly the same pair of components.

**Timeline:**

- `b4ebba884e`: 'fix namespace' moves BinaryDecoderExtensions from TinyUa.Core.Client into the TinyUa.Client namespace.
- `605a4b2963`: Adds ServerCompatibilityTests, whose two service-fault/diagnostics tests both encode with BinaryEncoder/NodeIdCodec and decode with BinaryDecoder plus the TinyUa.Client BinaryDecoderExtensions. The same commit reworks CheckServiceFault and SkipDiagnosticInfos. The smell emerges here.

## 24. Scattered Functionality in TinyUa.Client.Tests (TinyUa.Client.Tests)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Binary' TinyUa.Core.Types

**Classes:** TinyUa.Core.Binary.BinaryEncoder; TinyUa.Core.Types.DataValue; TinyUa.Core.Binary.BinaryDecoder; TinyUa.Core.Types.NodeId; TinyUa.Core.Binary.NodeIdCodec; TinyUa.Core.Binary.ExpandedNodeIdCodec; TinyUa.Core.Types.LocalizedText; TinyUa.Core.Binary.LocalizedTextCodec

**Emerged in:** 02877cbc3f

**How:** Commit 02877cbc3f added SubscriptionRecoveryTests.Sample and VariantArrayCodecTests.LocalizedTextCodecAndValueAgreeOnEmptyFields. Both call only BinaryEncoder/LocalizedTextCodec (TinyUa.Core.Binary) and DataValue.Encode/LocalizedText.Encode (TinyUa.Core.Types). Together with the existing SubscriptionDispatchTests.CreateDataNotification, at least two test methods now call exactly {Core.Binary, Core.Types}.

**Timeline:**

- `8f1805976d`: Adds VariantArrayCodecTests. Its codec tests call only TinyUa.Core.Binary methods at this point.
- `e81fe8195b`: Adds SubscriptionDispatchTests.CreateDataNotification, which calls BinaryEncoder write methods and DataValue.Encode. This is the first method with the {Core.Binary, Core.Types} call set, but it is the only one.
- `02877cbc3f`: Adds SubscriptionRecoveryTests.Sample (BinaryEncoder + DataValue.Encode) and VariantArrayCodecTests.LocalizedTextCodecAndValueAgreeOnEmptyFields (LocalizedTextCodec/BinaryEncoder + LocalizedText.Encode). The smell emerges here.
- `dd04f61e46`: Adds StandardMappingTests. PicosecondsAreClampedAndAbsentTimestampsIgnoreFields (BinaryEncoder/BinaryDecoder + DataValue.Decode/Encode) and ExpandedNodeIdSupportsServerTableAndLegacyInput (NodeIdCodec/ExpandedNodeIdCodec + NodeId.Parse/ResolveServerUri) bring in more methods and called types.

## 25. Scattered Functionality in TinyUa.Client.Tests (TinyUa.Client.Tests)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client.Subscriptions' TinyUa.Client.Connection

**Classes:** TinyUa.Client.Subscriptions.SubscriptionRegistry; TinyUa.Client.Connection.ReconnectEngine; TinyUa.Client.Subscriptions.Subscription

**Emerged in:** 02877cbc3f

**How:** Commit 02877cbc3f added SubscriptionRecoveryTests. Its tests ReplaysBoundedAcrossSubscriptionsAndSerialWithinEach and RecoveryCancelsAndJoinsOutstandingWork both call SubscriptionRegistry.Add/Snapshot and Subscription.Invalidate (TinyUa.Client.Subscriptions) and ReconnectEngine.RecoverSubscriptionsAsync (TinyUa.Client.Connection), and nothing else. Before this commit no test method called methods of both components.

**Timeline:**

- `02877cbc3f`: Adds SubscriptionRecoveryTests, with two recovery tests that drive ReconnectEngine.RecoverSubscriptionsAsync over a SubscriptionRegistry of Subscriptions. The same commit adds Subscription.Recovery.cs and reworks SubscriptionRegistry/ReconnectEngine. The smell emerges here.
- `dd04f61e46`: Adds ReplayContinuesPastOneThousandUntilTheServerEndsHistory, a third method calling registry.Add, engine.RecoverSubscriptionsAsync and sub.Invalidate.

## 26. Unstable Dependency in TinyUa.Core (TinyUa.Core)

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Core.Binary

**Classes:** TinyUa.Core.BinaryDecoder; TinyUa.Core.BinaryEncoder

**Emerged in:** 83a3541d80

**How:** Already present in 83a3541d80, the initial import that added the whole TinyUa.Core project. That commit added the TinyUa.Core interfaces IEncodable and IDecodable, whose only outside dependencies are BinaryEncoder and BinaryDecoder, while about 60 Client request/response types implement them. That makes TinyUa.Core very stable (I ≈ 2/62). TinyUa.Binary's codecs depend on about 11 Types classes (NodeId, Variant, StatusCode, DataValue, ...), so TinyUa.Core.Binary has a clearly higher instability.

**Timeline:**

- `83a3541d80`: Initial import added IEncodable/IDecodable (namespace TinyUa.Core) with Encode(BinaryEncoder)/Decode(BinaryDecoder) signatures, and added TinyUa.Core.Binary, whose codecs depend on many Types classes. TinyUa.Core depends on the less stable Binary component from this commit on.
- `0cd1d59c23`: 'refactoring all' added BinaryEncoderPool to TinyUa.Core.Binary, so the less stable component grew.
- `a39864c833`: Added BufferLease to TinyUa.Core.Binary.
- `dd04f61e46`: Added ChunkedWriteBuffer to TinyUa.Core.Binary.

## 27. Cyclic Dependency in TinyUa.Core.Binary (TinyUa.Core)

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Core.Binary' TinyUa.Core.Types

**Classes:** TinyUa.Core.Binary.NodeIdCodec; TinyUa.Core.Types.NodeId

**Emerged in:** 83a3541d80

**How:** Already present in 83a3541d80, the initial import. In that commit NodeIdCodec/VariantCodec in TinyUa.Core.Binary use NodeId, NodeIdType, Variant, UaException and other Types classes. Types classes in turn use Binary: Header/Hello/DataValue etc. take BinaryEncoder/BinaryDecoder, ExtensionObject calls NodeIdCodec and DataValue calls VariantCodec. That closes the Binary↔Types cycle. No later commit removed it.

**Timeline:**

- `83a3541d80`: Initial import added Codecs.cs (NodeIdCodec, VariantCodec etc. depending on NodeId/Variant/UaException) and Types classes whose Encode/Decode methods use BinaryEncoder/BinaryDecoder, NodeIdCodec and VariantCodec. This created the cycle.
- `1783536852`: NodeId itself gained a direct dependency on Binary (internal EncodeByteString(BinaryEncoder)), which NodeIdCodec calls. This tightens the cycle between exactly the two listed participants.

## 28. Unstable Dependency in TinyUa.Core.Security (TinyUa.Core)

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Core.Security.Policies

**Classes:** TinyUa.Core.Security.Aes128Sha256RsaOaepPolicy; TinyUa.Core.Security.Aes256Sha256RsaPssPolicy; TinyUa.Core.Security.Basic256Sha256Policy; TinyUa.Core.Security.SecurityPolicyBase

**Emerged in:** 83a3541d80

**How:** Already present in 83a3541d80, the initial import. In that commit the TinyUa.Core.Security.Policies classes depend on SecurityPolicy, MessageSecurityMode, ICryptography, RsaCryptography and AesCryptography, but only SecurityPolicyFactory uses them (I ≈ 5/6). TinyUa.Core.Security is used by many Client types (UserIdentityToken, MessageSecurityMode, SecurityPolicy) and so is much more stable. SecurityPolicyFactory instantiating the policies therefore makes Security depend on a less stable component.

**Timeline:**

- `83a3541d80`: Initial import added SecurityPolicyFactory (Security), which references SecurityPolicyBase and news up Basic256Sha256Policy, Aes128Sha256RsaOaepPolicy and Aes256Sha256RsaPssPolicy. Those internal policy classes have only this one user and several outgoing dependencies.

## 29. Cyclic Dependency in TinyUa.Core.Security.Cryptography (TinyUa.Core)

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Core.Security.Cryptography' TinyUa.Core.Security' TinyUa.Core.Security.Policies

**Classes:** TinyUa.Core.Security.Cryptography.AesCryptography; TinyUa.Core.Security.SecurityPolicyFactory; TinyUa.Core.Security.UserIdentityToken; TinyUa.Core.Security.Policies.Aes128Sha256RsaOaepPolicy; TinyUa.Core.Security.Policies.SecurityPolicyBase

**Emerged in:** 83a3541d80

**How:** Already present in 83a3541d80, the initial import. In that commit AesCryptography (Cryptography) implements ICryptography and takes MessageSecurityMode, both from Security. SecurityPolicyFactory (Security) creates the Policies classes. SecurityPolicyBase and the concrete policies (Policies) hold and create AesCryptography/RsaCryptography. Together this forms the Cryptography→Security→Policies→Cryptography cycle, still present in every later commit checked.

**Timeline:**

- `83a3541d80`: Initial import created all three edges at once: AesCryptography : ICryptography (and its MessageSecurityMode parameter), SecurityPolicyFactory → policy classes, and SecurityPolicyBase/Aes128Sha256RsaOaepPolicy → AesCryptography/RsaCryptography.

## 30. Cyclic Dependency in TinyUa.Core.Security.Policies (TinyUa.Core)

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Core.Security.Policies' TinyUa.Core.Security

**Classes:** TinyUa.Core.Security.Policies.Aes128Sha256RsaOaepPolicy; TinyUa.Core.Security.Policies.SecurityPolicyBase; TinyUa.Core.Security.SecurityPolicyFactory; TinyUa.Core.Security.UserIdentityToken

**Emerged in:** 83a3541d80

**How:** Already present in 83a3541d80, the initial import. SecurityPolicyBase in TinyUa.Core.Security.Policies derives from SecurityPolicy (and uses MessageSecurityMode/ICryptography) in TinyUa.Core.Security. SecurityPolicyFactory in Security names SecurityPolicyBase and instantiates the concrete policies. This gives a two-component cycle that no later commit broke.

**Timeline:**

- `83a3541d80`: Initial import added SecurityPolicyBase : SecurityPolicy and the concrete policies in Policies, and SecurityPolicyFactory in Security, which creates them. This created the Security↔Policies cycle. UserIdentityToken in Security uses SecurityPolicyFactory.

## 31. Feature Concentration in TinyUa.Core.Types (TinyUa.Core)

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [NodeIdType' NodeId' ExpandedNodeId' ExtensionObject' UaException' Variant' Hello' ErrorMessage' StatusCode' DataValue' VariantType' QualifiedName' LocalizedText]' [MessageType' Header' ChunkType]' [Acknowledge]' [SequenceHeader]' [ISecurityHeader' SymmetricAlgorithmHeader' AsymmetricAlgorithmHeader]' [NodeClass]. LCC (Lack of Component Cohesion) = 0'27

**Classes:** TinyUa.Core.Types.NodeIdType; TinyUa.Core.Types.NodeId; TinyUa.Core.Types.ExpandedNodeId; TinyUa.Core.Types.MessageType; TinyUa.Core.Types.ChunkType; TinyUa.Core.Types.Header; TinyUa.Core.Types.Hello; TinyUa.Core.Types.Acknowledge; TinyUa.Core.Types.ErrorMessage; TinyUa.Core.Types.SequenceHeader; TinyUa.Core.Types.ISecurityHeader; TinyUa.Core.Types.SymmetricAlgorithmHeader; TinyUa.Core.Types.AsymmetricAlgorithmHeader; TinyUa.Core.Types.NodeClass; TinyUa.Core.Types.StatusCode; TinyUa.Core.Types.QualifiedName; TinyUa.Core.Types.LocalizedText; TinyUa.Core.Types.DataValue; TinyUa.Core.Types.ExtensionObject; TinyUa.Core.Types.UaException; TinyUa.Core.Types.VariantType; TinyUa.Core.Types.Variant

**Emerged in:** 83a3541d80

**How:** Already present in 83a3541d80, the initial import. That commit put 21 unrelated types into TinyUa.Core.Types: NodeId/Variant/UA data types, transport protocol messages (Header/MessageType/ChunkType, Hello, Acknowledge, ErrorMessage), SequenceHeader, Symmetric/AsymmetricAlgorithmHeader and NodeClass. Many of them do not reference each other, so there were 8–9 disconnected groups (LCC ≈ 0.4 ≥ 0.2).

**Timeline:**

- `83a3541d80`: Initial import created NodeId.cs, ProtocolTypes.cs, UaTypes.cs and Variant.cs in TinyUa.Core.Types. These mix UA data types and transport message headers, with isolated classes such as Hello, Acknowledge, SequenceHeader, the two algorithm headers and NodeClass.
- `0cd1d59c23`: 'refactoring all' added the ISecurityHeader interface, implemented by Symmetric/AsymmetricAlgorithmHeader. This joined those two into one group, but they stay separate from the rest.
- `dd04f61e46`: Hello now throws UaException and so joins the big data-type group. This leaves the 6 groups reported (LCC = 0.27).

## 32. Unstable Dependency in TinyUa.Core.Types (TinyUa.Core)

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Core.Binary

**Classes:** TinyUa.Core.Types.BinaryEncoder; TinyUa.Core.Types.BinaryDecoder; TinyUa.Core.Types.VariantCodec; TinyUa.Core.Types.NodeIdCodec

**Emerged in:** 83a3541d80

**How:** Already present in 83a3541d80, the initial import. In that commit the Types classes depend on just 4 Binary types (BinaryEncoder, BinaryDecoder, VariantCodec in DataValue, NodeIdCodec in ExtensionObject), while many Client, Transport, Explorer and test types depend on Types, so Types is very stable. TinyUa.Core.Binary depends on about 11 Types classes and so has a higher instability.

**Timeline:**

- `83a3541d80`: Initial import added Types classes with Encode(BinaryEncoder)/Decode(BinaryDecoder) methods, DataValue calling VariantCodec and ExtensionObject calling NodeIdCodec. It also added Binary codecs that depend on many Types classes, which makes Binary less stable than Types.
- `0cd1d59c23`: Added BinaryEncoderPool to the Binary component.
- `a39864c833`: Added BufferLease to the Binary component.
- `1783536852`: NodeId gained a direct dependency on BinaryEncoder (EncodeByteString), adding another Types→Binary use.
- `dd04f61e46`: Added ChunkedWriteBuffer to Binary.

## 33. Scattered Functionality in OpcUa.Example (TinyUa.Example)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Client.Subscriptions

**Classes:** TinyUa.Client.ClientBuilder; TinyUa.Client.UaClient; TinyUa.Client.Subscriptions.Subscription

**Emerged in:** 10dc451dc6

**How:** In 10dc451dc6 the Program.cs example was rewritten. The single `Example_SubscriptionSecure` became `Example_Subscription_Single`, and a second method, `Example_Subscription_Multiple`, was added. Both build a client through `UaClient.ConnectTo(...)` and the `ClientBuilder` calls (`WithAppName`, `WithSecurity`, `BuildAndRunAsync`), call `UaClient.SubscribeAsync`, and then call `Subscription.Dispose()`. That makes two methods in OpcUa.Example calling exactly the same pair of components, TinyUa.Client and TinyUa.Client.Subscriptions. Before this commit only one method did so, which is not enough for the smell.

**Timeline:**

- `83a3541d80`: The initial Program.cs (namespace `OpcUa.Example`) already had `Example_SubscriptionSecure`, which builds a client, calls `SubscribeAsync` and disposes the returned `Subscription`. It was the only method calling the subscription component, so the smell was not yet present.
- `b4ebba884e`: 'fix namespace': the `using TinyUa.Core.Client` in Program.cs became `using TinyUa.Client`. Still only one method used subscriptions.
- `10dc451dc6`: Program.cs was restructured into separate examples. `Example_Subscription_Single` and the new `Example_Subscription_Multiple` both call TinyUa.Client (`UaClient.ConnectTo`, the `ClientBuilder` methods, `UaClient.SubscribeAsync`) and TinyUa.Client.Subscriptions (`Subscription.Dispose`). This is where the smell emerged.
- `e81fe8195b`: `Subscription` was split into a partial class: Subscription.Lifecycle.cs was added next to SubscriptionManager.cs, and `UaClient`/`ClientBuilder` were reworked. The two example methods still call the same two components.
- `dd04f61e46`: Both subscription examples gained an extra `WithSecurity(opts => ...)` `ClientBuilder` call. This leaves the same set of called components, so the smell remains at the analyzed version.

## 34. Cyclic Dependency in TinyUa.Explorer.ViewModels (TinyUa.Explorer)

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Explorer.ViewModels' TinyUa.Explorer.Views

**Classes:** TinyUa.Explorer.ViewModels.AttributeRow; TinyUa.Explorer.ViewModels.MainViewModel; TinyUa.Explorer.ViewModels.SecuritySelectionViewModel; TinyUa.Explorer.Views.SecuritySelectionDialog

**Emerged in:** 83a3541d80

**How:** The cycle was already there in the initial import. MainViewModel (ViewModels) calls SecuritySelectionDialog.Show from its Security command, and SecuritySelectionDialog (Views) takes a SecuritySelectionViewModel in its constructor, keeps it in a field and creates one in Show. So ViewModels -> Views -> ViewModels from the very first commit.

**Timeline:**

- `83a3541d80`: Initial import adds MainViewModel (with `using TinyUa.Explorer.Views` and a call to SecuritySelectionDialog.Show), SecuritySelectionViewModel, AttributeRow, and SecuritySelectionDialog, which names SecuritySelectionViewModel in a field, its constructor and nameof calls. The two-way dependency between ViewModels and Views exists from this commit.
- `0d0b06abee`: Adds certificate-path and private-key-password properties to SecuritySelectionViewModel, and the dialog now syncs CertPwdBox into _vm.CertPrivateKeyPassword. This adds more Views-to-ViewModels coupling on top of the existing cycle.

## 35. Scattered Functionality in TinyUa.Explorer.ViewModels (TinyUa.Explorer)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Types

**Classes:** TinyUa.Client.UaClient; TinyUa.Core.Types.NodeId; TinyUa.Core.Types.StatusCode

**Emerged in:** b4ebba884e

**How:** The 'fix namespace' commit moved UaClient from namespace TinyUa.Core.Client to TinyUa.Client. As a result, MainViewModel.SubscribeToNodeAsync (UaClient.SubscribeAsync, NodeId.ToString, StatusCode.ToString) and ChangeIntervalAsync (UaClient.DeleteMonitoredItemsAsync/SubscribeAsync, NodeId.Parse, StatusCode.ToString) now call exactly the component set {TinyUa.Client, TinyUa.Core.Types}. Before this commit the same calls went to {TinyUa.Core.Client, TinyUa.Core.Types}, which is a different set of components, so this instance did not exist.

**Timeline:**

- `83a3541d80`: Initial import adds MainViewModel.SubscribeToNodeAsync and ChangeIntervalAsync, which both call UaClient methods together with NodeId/StatusCode methods. At this point UaClient lives in namespace TinyUa.Core.Client.
- `b4ebba884e`: UaClient's namespace is renamed from TinyUa.Core.Client to TinyUa.Client, and the Explorer view-models switch their usings to match. The two methods now call exactly {TinyUa.Client, TinyUa.Core.Types}, so the smell emerges.
- `0cd1d59c23`: Adds ClientBuilder.cs, which holds part of the partial class UaClient, so the called UaClient type is now spread over two files.
- `e81fe8195b`: TreeNodeViewModel's child-loading method now calls results[0].StatusCode.Check() next to _client.BrowseAsync/BrowseNextAsync and NodeId.ToString. This adds a third method that calls the same {TinyUa.Client, TinyUa.Core.Types} set.

## 36. Unstable Dependency in TinyUa.Explorer.Views (TinyUa.Explorer)

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Explorer.ViewModels

**Classes:** TinyUa.Explorer.Views.SecuritySelectionViewModel

**Emerged in:** 83a3541d80

**How:** This was already present in the initial import. The Views component (SecuritySelectionDialog) has few couplings: it uses SecuritySelectionViewModel and StoredSecuritySettings, and only MainViewModel uses it, so I is about 0.67. It depends on ViewModels, whose types use many client, core-type, service and view types while only a few types (MainWindow, SecuritySelectionDialog) use them, so ViewModels' instability is clearly higher.

**Timeline:**

- `83a3541d80`: Initial import adds SecuritySelectionDialog (Views), which depends on SecuritySelectionViewModel, and adds the ViewModels component with many outgoing dependencies (UaClient, NodeId, AttributeId, VariantType, SecurityOptions, EndpointDiscoverer, SecuritySettingsStore, the dialog, ...) and few incoming ones. Views is therefore more stable than the ViewModels component it depends on.
- `0d0b06abee`: The dialog now also uses SecuritySelectionViewModel.CertPrivateKeyPassword, which strengthens the dependency on the less stable ViewModels component.

## 37. Feature Concentration in TinyUa.Security.Tests (TinyUa.Security.Tests)

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [AuditCodecRegressionTests' ThrowingRequest]' [AuditLifecycleRegressionTests' OpcfSecureServerFixture' TestServer' OpnDecryptionTests' OpnDiagnosticTests' StringWriterTraceListener' SecureServerCollection' SecurityIntegrationTests' StandardSessionTests' CertValidationTests' HandshakeRetryTests' OpcfClientCrossCheckTests]' [AuditToolRegressionTests' WindowsFactAttribute]' [X509ExtensionCollectionExtensions]' [LargeByteStringTests]' [NegotiatedChunkTests]' [PolicyNameNormalizationTests]' [PooledTransportTests]' [TokenRenewalTests]' [UserTokenPolicyTests]. LCC (Lack of Component Cohesion) = 0'43

**Classes:** TinyUa.Security.Tests.AuditCodecRegressionTests; TinyUa.Security.Tests.ThrowingRequest; TinyUa.Security.Tests.AuditLifecycleRegressionTests; TinyUa.Security.Tests.AuditToolRegressionTests; TinyUa.Security.Tests.WindowsFactAttribute; TinyUa.Security.Tests.CertValidationTests; TinyUa.Security.Tests.X509ExtensionCollectionExtensions; TinyUa.Security.Tests.HandshakeRetryTests; TinyUa.Security.Tests.LargeByteStringTests; TinyUa.Security.Tests.NegotiatedChunkTests; TinyUa.Security.Tests.OpcfClientCrossCheckTests; TinyUa.Security.Tests.OpcfSecureServerFixture; TinyUa.Security.Tests.TestServer; TinyUa.Security.Tests.OpnDecryptionTests; TinyUa.Security.Tests.OpnDiagnosticTests; TinyUa.Security.Tests.StringWriterTraceListener; TinyUa.Security.Tests.PolicyNameNormalizationTests; TinyUa.Security.Tests.PooledTransportTests; TinyUa.Security.Tests.SecureServerCollection; TinyUa.Security.Tests.SecurityIntegrationTests; TinyUa.Security.Tests.StandardSessionTests; TinyUa.Security.Tests.TokenRenewalTests; TinyUa.Security.Tests.UserTokenPolicyTests

**Emerged in:** 83a3541d80

**How:** The smell was already there in the initial import 83a3541d80. That commit added 10 types to TinyUa.Security.Tests. Nine of them are linked through OpcfSecureServerFixture: the test classes name it, it uses TestServer, OpnDiagnosticTests uses StringWriterTraceListener, and SecureServerCollection takes it as a generic argument. The extension class X509ExtensionCollectionExtensions is never named, because its methods are called as extensions. That makes 2 groups for 10 types, so LCC = 0.20. No later commit took this away, and new test classes with no tie to the others raised LCC to 0.43.

**Timeline:**

- `83a3541d80`: Initial import: CertValidationTests, X509ExtensionCollectionExtensions, OpcfClientCrossCheckTests, OpcfSecureServerFixture/TestServer, OpnDecryptionTests, OpnDiagnosticTests/StringWriterTraceListener, SecureServerCollection, SecurityIntegrationTests. X509ExtensionCollectionExtensions is never named, so it forms a second group (LCC = 0.20).
- `8f1805976d`: Added PolicyNameNormalizationTests, a group of its own.
- `a39864c833`: Added PooledTransportTests, a group of its own.
- `605a4b2963`: Added NegotiatedChunkTests and UserTokenPolicyTests, each a group of its own.
- `e81fe8195b`: Added AuditCodecRegressionTests (with ThrowingRequest), AuditToolRegressionTests (with WindowsFactAttribute) as two more separate groups. Also added AuditLifecycleRegressionTests, which joins the fixture group.
- `e237b70e09`: Added TokenRenewalTests, a group of its own.
- `dd04f61e46`: Added LargeByteStringTests as another separate group. Also added HandshakeRetryTests and StandardSessionTests, which join the fixture group. Result: 10 groups for 23 types (LCC = 0.43).

## 38. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client.Services' TinyUa.Core.Binary

**Classes:** TinyUa.Client.Services.ReadResponse; TinyUa.Core.Binary.BinaryDecoder; TinyUa.Client.Services.WriteRequest; TinyUa.Core.Binary.BinaryEncoder; TinyUa.Client.Services.MonitoringParameters; TinyUa.Client.Services.PublishResult

**Emerged in:** 1783536852

**How:** Commit 1783536852 added two tests to AuditCodecRegressionTests: ParallelWritesOfSharedDataValueAreByteIdentical, which calls WriteRequest.Encode plus BinaryEncoder.Reset/ToByteArray/GetBuffer, and MonitoringParametersCarryFilterAndQueueSettings, which calls MonitoringParameters.Encode plus BinaryEncoder.Write*/ToByteArray. Both call exactly TinyUa.Client.Services and TinyUa.Core.Binary. MalformedCountsAreRejectedBeforeLargeAllocation (PublishResult.Decode plus BinaryDecoder) already did the same, so from this commit at least two methods share that set of components.

**Timeline:**

- `e81fe8195b`: Added AuditCodecRegressionTests with MalformedCountsAreRejectedBeforeLargeAllocation, which calls PublishResult.Decode (Client.Services) and BinaryDecoder.ReadByteString/Skip (Core.Binary). It was the only such method.
- `1783536852`: Added ParallelWritesOfSharedDataValueAreByteIdentical (WriteRequest.Encode plus BinaryEncoder) and MonitoringParametersCarryFilterAndQueueSettings (MonitoringParameters.Encode plus BinaryEncoder). The smell emerges here.
- `02877cbc3f`: Added ReadResponseRespectsDiagnosticBitsAndConsumesTheEntireResponse (ReadResponse.Decode plus BinaryDecoder.ReadUInt32), a fourth method with the same set.

## 39. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Types' TinyUa.Core.Binary

**Classes:** TinyUa.Core.Types.NodeId; TinyUa.Core.Binary.NodeIdCodec; TinyUa.Core.Binary.BinaryEncoder; TinyUa.Core.Binary.ExpandedNodeIdCodec; TinyUa.Core.Types.ExtensionObject; TinyUa.Core.Binary.BinaryDecoder; TinyUa.Core.Types.DataValue; TinyUa.Core.Binary.VariantCodec

**Emerged in:** 1783536852

**How:** Commit 1783536852 added two tests to AuditCodecRegressionTests: XmlExtensionAndNextFieldRoundTripWithOpcf and NullExtensionBodyPreservesNextField. Each calls ExtensionObject.Decode/Encode (Core.Types) and BinaryDecoder/BinaryEncoder Read/Write methods (Core.Binary). DataValueFieldsMatchStandardOrder already called DataValue.Encode/Decode together with VariantCodec and BinaryEncoder, so from this commit several methods call exactly Core.Types and Core.Binary.

**Timeline:**

- `e81fe8195b`: Added AuditCodecRegressionTests with DataValueFieldsMatchStandardOrder, which calls DataValue.Encode/Decode (Core.Types) and VariantCodec.Encode plus BinaryEncoder writes (Core.Binary). It was the only such method.
- `1783536852`: Added XmlExtensionAndNextFieldRoundTripWithOpcf and NullExtensionBodyPreservesNextField (ExtensionObject.Encode/Decode plus BinaryEncoder/BinaryDecoder). The smell emerges here.
- `02877cbc3f`: Added ExpandedNodeIdWithUriZerosOnlyWireIndex (NodeId.Parse plus NodeIdCodec.Encode and ExpandedNodeIdCodec.Decode), another method with the same set.

## 40. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Types

**Classes:** TinyUa.Client.ClientBuilder; TinyUa.Client.UaClient; TinyUa.Core.Types.StatusCode; TinyUa.Core.Types.NodeId

**Emerged in:** 02877cbc3f

**How:** Commit 02877cbc3f added three tests to AuditLifecycleRegressionTests. BuilderResetsModeAndCheckedWritePreservesServerStatus calls UaClient.ConnectTo, the ClientBuilder methods and UaClient.Write* (TinyUa.Client), plus StatusCode.GetStatusText (Core.Types). CancelledCreatorLeavesOnlyClaimedSubscriptionsOnServer and CancelledDeleteFinishesWithoutReusingDeadSubscription call UaClient methods plus NodeId.ToString on client.SessionId. With SecurityIntegrationTests.TinyUa_CanBrowseAndReadOverSecureChannel, which already called UaClient methods and GetStatusText, several methods now call exactly TinyUa.Client and TinyUa.Core.Types.

**Timeline:**

- `a8533f3994`: Added StatusCode.GetStatusText. TinyUa_CanBrowseAndReadOverSecureChannel now calls it next to the UaClient calls (UaClient was still in namespace TinyUa.Core.Client).
- `b4ebba884e`: 'fix namespace' moved UaClient into namespace TinyUa.Client. From here TinyUa_CanBrowseAndReadOverSecureChannel calls exactly {TinyUa.Client, Core.Types}, but it is the only such method.
- `02877cbc3f`: Added BuilderResetsModeAndCheckedWritePreservesServerStatus (ClientBuilder/UaClient plus GetStatusText), CancelledCreatorLeavesOnlyClaimedSubscriptionsOnServer and CancelledDeleteFinishesWithoutReusingDeadSubscription (UaClient plus NodeId.ToString). The smell emerges here.

## 41. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Testing

**Classes:** TinyUa.Client.UaClient; TinyUa.Testing.UaFaultProxy

**Emerged in:** e81fe8195b

**How:** Commit e81fe8195b added AuditLifecycleRegressionTests. Two of its tests, PublicOperationsCancelWhileServerResponseIsStalled and StopCancelsSilentReconnectAndCannotReturnToConnected, call UaClient methods (RunAsync, Read/Browse/Write/SubscribeAsync, StopAsync) and UaFaultProxy.DropConnections from TinyUa.Testing, and nothing else. That gives two methods calling exactly TinyUa.Client and TinyUa.Testing.

**Timeline:**

- `0f3ce6451a`: Added UaFaultProxy (namespace TinyUa.Testing, in TinyUa.Client.Tests) with DropConnections.
- `e81fe8195b`: Added AuditLifecycleRegressionTests with PublicOperationsCancelWhileServerResponseIsStalled and StopCancelsSilentReconnectAndCannotReturnToConnected (UaClient plus UaFaultProxy.DropConnections). The smell emerges here.
- `1783536852`: Added SlowCallbackAndSessionReactivationDoNotRepeatQueuedSamples, DisconnectDuringRepublishUsesAnotherReconnectAttempt and ManualRestartAfterTerminalDisconnectStartsWithFreshSubscriptions, which follow the same UaClient plus DropConnections pattern.
- `dd04f61e46`: Added HandshakeRetryTests.EncryptedLoginResumesLiveSubscriptionAfterSocketLoss (UaClient plus proxy.DropConnections).

## 42. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Client.Subscriptions

**Classes:** TinyUa.Client.UaClient; TinyUa.Client.Subscriptions.Subscription

**Emerged in:** 1783536852

**How:** Commit 1783536852 added three tests to AuditLifecycleRegressionTests: CancelledBatchKeepsPreviouslyCommittedItems, DeleteWithLostResultCanBeRetriedAfterServerAlreadyDeletedSubscription and DeletedItemReleasesItsCallbackWhileSubscriptionStaysActive. Each calls UaClient methods (RunAsync, CreateSubscriptionAsync, SubscribeAsync, Delete*Async) plus Subscription.StopPublishing/AddMonitoredItemAsync from TinyUa.Client.Subscriptions. These are the first methods that call exactly these two components.

**Timeline:**

- `e81fe8195b`: Added AuditLifecycleRegressionTests. RebuildPreservesPublicHandlesAndDoesNotResurrectDeletedItems already calls UaClient and Subscription methods, but also calls UaConnection and UaFaultProxy, so its set of components is different.
- `1783536852`: Added CancelledBatchKeepsPreviouslyCommittedItems, DeleteWithLostResultCanBeRetriedAfterServerAlreadyDeletedSubscription and DeletedItemReleasesItsCallbackWhileSubscriptionStaysActive (UaClient plus Subscription.StopPublishing/AddMonitoredItemAsync). The smell emerges here.

## 43. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Transport' TinyUa.Core.Types' TinyUa.Core.Binary

**Classes:** TinyUa.Transport.MessageChunk; TinyUa.Core.Types.Header; TinyUa.Core.Binary.BinaryDecoder; TinyUa.Transport.SecureConnection; TinyUa.Core.Types.Acknowledge; TinyUa.Core.Binary.BinaryEncoder

**Emerged in:** e81fe8195b

**How:** Commit e81fe8195b added NegotiatedChunkTests.ConfiguredReceiveMessageLimitRejectsOversizedBody. It calls SecureConnection.SetReceiveLimits/MessageToBinary/ReceiveFromHeaderAndBody (Transport), Header.Decode (Core.Types) and BinaryDecoder.ReadUInt32/GetRemainingBytes (Core.Binary). Ack_UsesPeerReceiveLimitRatherThanPeerSendLimit already called SecureConnection, Acknowledge.Encode and BinaryEncoder.ToByteArray, so this made a second method calling exactly these three components.

**Timeline:**

- `605a4b2963`: Added NegotiatedChunkTests with Ack_UsesPeerReceiveLimitRatherThanPeerSendLimit (SecureConnection plus Acknowledge.Encode plus BinaryEncoder.ToByteArray). It was the only such method.
- `e81fe8195b`: Added ConfiguredReceiveMessageLimitRejectsOversizedBody (SecureConnection plus Header.Decode plus BinaryDecoder). The smell emerges here.
- `e237b70e09`: Added TokenRenewalTests.Deliver (SecureConnection.MessageToBinary/ReceiveFromHeaderAndBody plus Header.Decode plus BinaryDecoder).
- `02877cbc3f`: Added PooledTransportTests.MultiChunkSendBorrowsOnlyTheInputSliceAndReceiveOwnsFinalData (SecureConnection plus MessageChunk.ToBufferLease plus Header.Decode plus BinaryDecoder).
- `dd04f61e46`: Added LargeByteStringTests.Feed and ProtectedChunksRoundTripAndRejectCorruption... no: Feed only, which uses MessageChunk/SecureConnection plus Header.Decode plus BinaryDecoder.

## 44. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client.Connection' TinyUa.Core.Types' TinyUa.Core.Binary

**Classes:** TinyUa.Client.Connection.UaSocketClient; TinyUa.Core.Types.Header; TinyUa.Core.Types.Acknowledge; TinyUa.Core.Binary.BinaryEncoder; TinyUa.Core.Types.ErrorMessage

**Emerged in:** dd04f61e46

**How:** Commit dd04f61e46 added NegotiatedChunkTests.UnsupportedAckProtocolVersionStopsBeforeOpeningChannel. It calls UaSocketClient.ConnectAsync/SendHelloAsync (Client.Connection), Header.Encode and Acknowledge.Encode (Core.Types), and BinaryEncoder.ToByteArray (Core.Binary). The helper CompleteHelloAsync already called exactly these three components, so this made a second such method.

**Timeline:**

- `1783536852`: Moved the Hello/Acknowledge handshake into the helper CompleteHelloAsync (UaSocketClient.SendHelloAsync plus Acknowledge.Encode plus BinaryEncoder.ToByteArray). It was the first and only method with this exact set. The same commit added AbortCompletesOnlyMatchingRequestAndClearsPartialMessage (uses ErrorMessage.Encode), but it also calls Transport.
- `dd04f61e46`: Added UnsupportedAckProtocolVersionStopsBeforeOpeningChannel (UaSocketClient plus Header/Acknowledge.Encode plus BinaryEncoder). The smell emerges here.

## 45. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Transport' TinyUa.Core.Types

**Classes:** TinyUa.Transport.SecureConnection; TinyUa.Core.Types.Header

**Emerged in:** dd04f61e46

**How:** Commit dd04f61e46 added NegotiatedChunkTests.SkippingAChunkIsASequenceErrorEvenForRenew. It calls only SecureConnection.MessageToBinary/ReceiveFromHeaderAndBody (Transport) and Header.Decode (Core.Types); the BinaryDecoder is only constructed, and constructor calls do not count. SenderAndReceiverAgreeOnLegacySequenceRollover already had this exact set, so this made two methods calling exactly Transport and Core.Types.

**Timeline:**

- `1783536852`: Added SenderAndReceiverAgreeOnLegacySequenceRollover (SecureConnection.MessageToBinary/ReceiveFromHeaderAndBody plus Header.Decode). It was the only such method.
- `dd04f61e46`: Added SkippingAChunkIsASequenceErrorEvenForRenew with the same calls. The smell emerges here.

## 46. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client.Connection' TinyUa.Client.Subscriptions' TinyUa.Core.Types

**Classes:** TinyUa.Client.Connection.ConnectionOrchestrator; TinyUa.Client.Subscriptions.SubscriptionManager; TinyUa.Client.Subscriptions.SubscriptionRegistry; TinyUa.Core.Types.NodeId; TinyUa.Client.Connection.UaConnection; TinyUa.Client.Connection.ReconnectEngine; TinyUa.Client.Subscriptions.Subscription; TinyUa.Client.Subscriptions.SubscriptionRouter

**Emerged in:** dd04f61e46

**How:** Commit dd04f61e46 added StandardSessionTests with two transfer tests. TransferPreservesServerSubscriptionAfterClosingSessionWithoutDeletingIt and MixedTransferRebuildsOnlyTheExpiredSubscription each call UaConnection, ConnectionOrchestrator and ReconnectEngine methods (Client.Connection), SubscriptionManager, SubscriptionRegistry, SubscriptionRouter and Subscription methods (Client.Subscriptions), and NodeId.IsNull/ToString (Core.Types). They are the first methods that call exactly these three components.

**Timeline:**

- `dd04f61e46`: Added StandardSessionTests with TransferPreservesServerSubscriptionAfterClosingSessionWithoutDeletingIt and MixedTransferRebuildsOnlyTheExpiredSubscription (Connection plus Subscriptions plus NodeId methods). The smell emerges here.

## 47. Scattered Functionality in TinyUa.Transport (TinyUa.Transport)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Types' TinyUa.Core.Binary

**Classes:** TinyUa.Core.Types.Header; TinyUa.Core.Binary.BinaryDecoder; TinyUa.Core.Binary.BinaryEncoder; TinyUa.Core.Types.ISecurityHeader

**Emerged in:** b4ebba884e

**How:** Commit b4ebba884e ("fix namespace") changed the namespace of MessageChunk.cs and SecureConnection.cs from TinyUa.Core.Transport to TinyUa.Transport. That created the component TinyUa.Transport, which did not exist in the parent commit. It got several methods that already called only TinyUa.Core.Types and TinyUa.Core.Binary: MessageChunk.FromBinary calls Header.Decode and BinaryDecoder.ReadUInt32, EncodeHeaderToBytes calls Header.Encode and BinaryEncoder.ToByteArray, and EncodeSecurityHeaderToBytes calls a security header's Encode and BinaryEncoder.ToByteArray. Because the code was already there, the smell showed up in the new component immediately.

**Timeline:**

- `83a3541d80`: Added TinyUa.Transport/MessageChunk.cs, but in namespace TinyUa.Core.Transport. FromBinary (Header.Decode + decoder.ReadUInt32), EncodeHeaderToBytes (header.Encode + enc.ToByteArray) and EncodeSecurityHeaderToBytes (Symmetric/AsymmetricAlgorithmHeader.Encode + enc.ToByteArray) already mix calls to TinyUa.Core.Types and TinyUa.Core.Binary. So the same pattern already existed under the old component name.
- `b4ebba884e`: Changed the namespace in MessageChunk.cs and SecureConnection.cs to TinyUa.Transport. The component TinyUa.Transport now exists, and at least two of its methods call methods of exactly Types and Binary, so the smell emerges here.
- `0cd1d59c23`: 'refactoring all' added the ISecurityHeader abstraction. EncodeSecurityHeaderToBytes(object) became EncodeSecurityHeaderToBytes(ISecurityHeader) and calls ISecurityHeader.Encode next to BinaryEncoder.ToByteArray. This is how ISecurityHeader became one of the smell's participating types. Later commits up to dd04f61e46 keep FromBinary, EncodeHeaderToBytes and EncodeSecurityHeaderToBytes with the same calls.
