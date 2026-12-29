# How the architectural smells of renrouputao/tinyua emerged

## 1. Dense Structure in <All namespaces included> (<All projects included>)

**Designite:** The tool detected the smell because all the analyzed components exhibit excessive and dense dependencies among themselves. Average degree = 6'35  All the dependencies among components: from: TinyUa.Core.Binary' to: TinyUa.Core.Types' from: TinyUa.Core' to: TinyUa.Core.Binary' from: TinyUa.Core.Security.Certificates' to: TinyUa.Core.Types' from: TinyUa.Core.Security.Cryptography' to: TinyUa.Core.Logging' from: TinyUa.Core.Security.Cryptography' to: TinyUa.Core.Security' from: TinyUa.Core.Security.Policies' to: TinyUa.Core.Security.Cryptography' from: TinyUa.Core.Security.Policies' to: TinyUa.Core.Security' from: TinyUa.Core.Security' to: TinyUa.Core.Logging' from: TinyUa.Core.Security' to: TinyUa.Core.Security.Policies' from: TinyUa.Core.Security' to: TinyUa.Core.Binary' from: TinyUa.Core.Security' to: TinyUa.Core.Types' from: TinyUa.Core.Types' to: TinyUa.Core.Binary' from: TinyUa.Transport' to: TinyUa.Core.Binary' from: TinyUa.Transport' to: TinyUa.Core.Logging' from: TinyUa.Transport' to: TinyUa.Core.Security.Cryptography' from: TinyUa.Transport' to: TinyUa.Core.Security' from: TinyUa.Transport' to: TinyUa.Core.Types' from: TinyUa.Client' to: TinyUa.Core.Logging' from: TinyUa.Client' to: TinyUa.Core.Security' from: TinyUa.Client' to: TinyUa.Client.Subscriptions' from: TinyUa.Client' to: TinyUa.Core.Binary' from: TinyUa.Client' to: TinyUa.Core.Types' from: TinyUa.Client' to: TinyUa.Client.Services' from: TinyUa.Client.Connection' to: TinyUa.Core.Logging' from: TinyUa.Client.Connection' to: TinyUa.Core.Security.Certificates' from: TinyUa.Client.Connection' to: TinyUa.Core.Security' from: TinyUa.Client.Connection' to: TinyUa.Core.Types' from: TinyUa.Client.Connection' to: TinyUa.Transport' from: TinyUa.Client.Connection' to: TinyUa.Client' from: TinyUa.Client.Connection' to: TinyUa.Client.Security' from: TinyUa.Client.Connection' to: TinyUa.Client.Services' from: TinyUa.Client.Connection' to: TinyUa.Client.Subscriptions' from: TinyUa.Client.Connection' to: TinyUa.Core.Binary' from: TinyUa.Client.Connection' to: TinyUa.Core' from: TinyUa.Client.Discovery' to: TinyUa.Core.Security' from: TinyUa.Client.Discovery' to: TinyUa.Core.Logging' from: TinyUa.Client.Discovery' to: TinyUa.Transport' from: TinyUa.Client.Discovery' to: TinyUa.Client.Connection' from: TinyUa.Client.Discovery' to: TinyUa.Client.Services' from: TinyUa.Client.Security' to: TinyUa.Core.Logging' from: TinyUa.Client.Security' to: TinyUa.Core.Security.Certificates' from: TinyUa.Client.Security' to: TinyUa.Client' from: TinyUa.Client.Security' to: TinyUa.Core.Security' from: TinyUa.Client.Security' to: TinyUa.Core.Types' from: TinyUa.Client.Security' to: TinyUa.Client.Connection' from: TinyUa.Client.Security' to: TinyUa.Client.Services' from: TinyUa.Client.Services' to: TinyUa.Core.Binary' from: TinyUa.Client.Services' to: TinyUa.Core' from: TinyUa.Client.Services' to: TinyUa.Core.Types' from: TinyUa.Client.Services' to: TinyUa.Core.Security' from: TinyUa.Client.Services' to: TinyUa.Core.Logging' from: TinyUa.Client.Services' to: TinyUa.Transport' from: TinyUa.Client.Subscriptions' to: TinyUa.Core.Binary' from: TinyUa.Client.Subscriptions' to: TinyUa.Core.Logging' from: TinyUa.Client.Subscriptions' to: TinyUa.Core.Types' from: TinyUa.Client.Subscriptions' to: TinyUa.Client' from: TinyUa.Client.Subscriptions' to: TinyUa.Client.Services' from: TinyUa.Client.Subscriptions' to: TinyUa.Client.Connection' from: TinyUa.Client.Tests' to: TinyUa.Core.Types' from: TinyUa.Client.Tests' to: TinyUa.Client' from: TinyUa.Client.Tests' to: TinyUa.Client.Connection' from: TinyUa.Client.Tests' to: TinyUa.Client.Services' from: TinyUa.Client.Tests' to: TinyUa.Client.Subscriptions' from: TinyUa.Client.Tests' to: TinyUa.Core.Logging' from: TinyUa.Client.Tests' to: TinyUa.Client.Discovery' from: TinyUa.Client.Tests' to: TinyUa.Testing' from: TinyUa.Client.Tests' to: TinyUa.Core.Binary' from: TinyUa.Client.Tests' to: TinyUa.Core.Security' from: TinyUa.Client.Tests' to: TinyUa.Client.Security' from: TinyUa.Benchmarks' to: TinyUa.Core.Logging' from: TinyUa.Benchmarks' to: TinyUa.Core.Security' from: TinyUa.Benchmarks' to: TinyUa.Core.Types' from: TinyUa.Benchmarks' to: TinyUa.Client' from: TinyUa.Benchmarks' to: TinyUa.Client.Discovery' from: TinyUa.Benchmarks' to: TinyUa.Testing' from: TinyUa.Benchmarks' to: TinyUa.Client.Services' from: TinyUa.Benchmarks' to: TinyUa.Core.Binary' from: TinyUa.Benchmarks' to: TinyUa.Client.Subscriptions' from: TinyUa.Benchmarks' to: TinyUa.Core.Security.Cryptography' from: OpcUa.Example' to: TinyUa.Core.Security' from: OpcUa.Example' to: TinyUa.Core.Types' from: OpcUa.Example' to: TinyUa.Client' from: OpcUa.Example' to: TinyUa.Client.Services' from: TinyUa.Explorer' to: TinyUa.Explorer.ViewModels' from: TinyUa.Explorer.ViewModels' to: TinyUa.Client.Subscriptions' from: TinyUa.Explorer.ViewModels' to: TinyUa.Core.Security' from: TinyUa.Explorer.ViewModels' to: TinyUa.Core.Types' from: TinyUa.Explorer.ViewModels' to: TinyUa.Client' from: TinyUa.Explorer.ViewModels' to: TinyUa.Client.Services' from: TinyUa.Explorer.ViewModels' to: TinyUa.Explorer.Services' from: TinyUa.Explorer.ViewModels' to: TinyUa.Explorer.Views' from: TinyUa.Explorer.ViewModels' to: TinyUa.Client.Discovery' from: TinyUa.Explorer.Views' to: TinyUa.Explorer.ViewModels' from: TinyUa.Security.Tests' to: TinyUa.Core.Binary' from: TinyUa.Security.Tests' to: TinyUa.Core' from: TinyUa.Security.Tests' to: TinyUa.Core.Logging' from: TinyUa.Security.Tests' to: TinyUa.Core.Security' from: TinyUa.Security.Tests' to: TinyUa.Core.Types' from: TinyUa.Security.Tests' to: TinyUa.Client.Connection' from: TinyUa.Security.Tests' to: TinyUa.Client.Services' from: TinyUa.Security.Tests' to: TinyUa.Client' from: TinyUa.Security.Tests' to: TinyUa.Client.Security' from: TinyUa.Security.Tests' to: TinyUa.Testing' from: TinyUa.Security.Tests' to: TinyUa.Explorer.Services' from: TinyUa.Security.Tests' to: TinyUa.CertGen' from: TinyUa.Security.Tests' to: TinyUa.Core.Security.Certificates' from: TinyUa.Security.Tests' to: TinyUa.Transport' from: TinyUa.Security.Tests' to: TinyUa.Client.Subscriptions.

**Classes:** TinyUa.Core.Binary.NodeIdCodec; TinyUa.Core.Binary.VariantCodec; TinyUa.Core.Binary.ExpandedNodeIdCodec; TinyUa.Core.Binary.QualifiedNameCodec; TinyUa.Core.Binary.LocalizedTextCodec; TinyUa.Core.IDecodable; TinyUa.Core.IEncodable; TinyUa.Core.Security.Certificates.CertificateValidator; TinyUa.Core.Security.Cryptography.AesCryptography; TinyUa.Core.Security.Cryptography.RsaCryptography; TinyUa.Core.Security.Policies.Aes128Sha256RsaOaepPolicy; TinyUa.Core.Security.Policies.Aes256Sha256RsaPssPolicy; TinyUa.Core.Security.Policies.Basic256Sha256Policy; TinyUa.Core.Security.Policies.SecurityPolicyBase; TinyUa.Core.Security.SecurityPolicyFactory; TinyUa.Core.Security.UserIdentityToken; TinyUa.Core.Types.NodeId; TinyUa.Core.Types.Header; TinyUa.Core.Types.Hello; TinyUa.Core.Types.Acknowledge; TinyUa.Core.Types.ErrorMessage; TinyUa.Core.Types.SequenceHeader; TinyUa.Core.Types.ISecurityHeader; TinyUa.Core.Types.SymmetricAlgorithmHeader; TinyUa.Core.Types.AsymmetricAlgorithmHeader; TinyUa.Core.Types.QualifiedName; TinyUa.Core.Types.LocalizedText; TinyUa.Core.Types.DataValue; TinyUa.Core.Types.ExtensionObject; TinyUa.Core.Binary.NodeIdCodec; TinyUa.Core.Binary.VariantCodec; TinyUa.Core.Binary.ExpandedNodeIdCodec; TinyUa.Core.Binary.QualifiedNameCodec; TinyUa.Core.Binary.LocalizedTextCodec; TinyUa.Core.IDecodable; TinyUa.Core.IEncodable; TinyUa.Core.Security.Certificates.CertificateValidator; TinyUa.Core.Security.Cryptography.AesCryptography; TinyUa.Core.Security.Cryptography.RsaCryptography; TinyUa.Core.Security.Policies.Aes128Sha256RsaOaepPolicy; TinyUa.Core.Security.Policies.Aes256Sha256RsaPssPolicy; TinyUa.Core.Security.Policies.Basic256Sha256Policy; TinyUa.Core.Security.Policies.SecurityPolicyBase; TinyUa.Core.Security.SecurityPolicyFactory; TinyUa.Core.Security.UserIdentityToken; TinyUa.Core.Types.NodeId; TinyUa.Core.Types.Header; TinyUa.Core.Types.Hello; TinyUa.Core.Types.Acknowledge; TinyUa.Core.Types.ErrorMessage; TinyUa.Core.Types.SequenceHeader; TinyUa.Core.Types.ISecurityHeader; TinyUa.Core.Types.SymmetricAlgorithmHeader; TinyUa.Core.Types.AsymmetricAlgorithmHeader; TinyUa.Core.Types.QualifiedName; TinyUa.Core.Types.LocalizedText; TinyUa.Core.Types.DataValue; TinyUa.Core.Types.ExtensionObject; TinyUa.Core.Binary.NodeIdCodec; TinyUa.Core.Binary.VariantCodec; TinyUa.Core.Binary.ExpandedNodeIdCodec; TinyUa.Core.Binary.QualifiedNameCodec; TinyUa.Core.Binary.LocalizedTextCodec; TinyUa.Core.IDecodable; TinyUa.Core.IEncodable; TinyUa.Core.Security.Certificates.CertificateValidator; TinyUa.Core.Security.Cryptography.AesCryptography; TinyUa.Core.Security.Cryptography.RsaCryptography; TinyUa.Core.Security.Policies.Aes128Sha256RsaOaepPolicy; TinyUa.Core.Security.Policies.Aes256Sha256RsaPssPolicy; TinyUa.Core.Security.Policies.Basic256Sha256Policy; TinyUa.Core.Security.Policies.SecurityPolicyBase; TinyUa.Core.Security.SecurityPolicyFactory; TinyUa.Core.Security.UserIdentityToken; TinyUa.Core.Types.NodeId; TinyUa.Core.Types.Header; TinyUa.Core.Types.Hello; TinyUa.Core.Types.Acknowledge; TinyUa.Core.Types.ErrorMessage; TinyUa.Core.Types.SequenceHeader; TinyUa.Core.Types.ISecurityHeader; TinyUa.Core.Types.SymmetricAlgorithmHeader; TinyUa.Core.Types.AsymmetricAlgorithmHeader; TinyUa.Core.Types.QualifiedName; TinyUa.Core.Types.LocalizedText; TinyUa.Core.Types.DataValue; TinyUa.Core.Types.ExtensionObject; TinyUa.Core.Binary.NodeIdCodec; TinyUa.Core.Binary.VariantCodec; TinyUa.Core.Binary.ExpandedNodeIdCodec; TinyUa.Core.Binary.QualifiedNameCodec; TinyUa.Core.Binary.LocalizedTextCodec; TinyUa.Core.IDecodable; TinyUa.Core.IEncodable; TinyUa.Core.Security.Certificates.CertificateValidator; TinyUa.Core.Security.Cryptography.AesCryptography; TinyUa.Core.Security.Cryptography.RsaCryptography; TinyUa.Core.Security.Policies.Aes128Sha256RsaOaepPolicy; TinyUa.Core.Security.Policies.Aes256Sha256RsaPssPolicy; TinyUa.Core.Security.Policies.Basic256Sha256Policy; TinyUa.Core.Security.Policies.SecurityPolicyBase; TinyUa.Core.Security.SecurityPolicyFactory; TinyUa.Core.Security.UserIdentityToken; TinyUa.Core.Types.NodeId; TinyUa.Core.Types.Header; TinyUa.Core.Types.Hello; TinyUa.Core.Types.Acknowledge; TinyUa.Core.Types.ErrorMessage; TinyUa.Core.Types.SequenceHeader; TinyUa.Core.Types.ISecurityHeader; TinyUa.Core.Types.SymmetricAlgorithmHeader; TinyUa.Core.Types.AsymmetricAlgorithmHeader; TinyUa.Core.Types.QualifiedName; TinyUa.Core.Types.LocalizedText; TinyUa.Core.Types.DataValue; TinyUa.Core.Types.ExtensionObject; TinyUa.Core.Binary.NodeIdCodec; TinyUa.Core.Binary.VariantCodec; TinyUa.Core.Binary.ExpandedNodeIdCodec; TinyUa.Core.Binary.QualifiedNameCodec; TinyUa.Core.Binary.LocalizedTextCodec; TinyUa.Core.IDecodable; TinyUa.Core.IEncodable; TinyUa.Core.Security.Certificates.CertificateValidator; TinyUa.Core.Security.Cryptography.AesCryptography; TinyUa.Core.Security.Cryptography.RsaCryptography; TinyUa.Core.Security.Policies.Aes128Sha256RsaOaepPolicy; TinyUa.Core.Security.Policies.Aes256Sha256RsaPssPolicy; TinyUa.Core.Security.Policies.Basic256Sha256Policy; TinyUa.Core.Security.Policies.SecurityPolicyBase; TinyUa.Core.Security.SecurityPolicyFactory; TinyUa.Core.Security.UserIdentityToken; TinyUa.Core.Types.NodeId; TinyUa.Core.Types.Header; TinyUa.Core.Types.Hello; TinyUa.Core.Types.Acknowledge; TinyUa.Core.Types.ErrorMessage; TinyUa.Core.Types.SequenceHeader; TinyUa.Core.Types.ISecurityHeader; TinyUa.Core.Types.SymmetricAlgorithmHeader; TinyUa.Core.Types.AsymmetricAlgorithmHeader; TinyUa.Core.Types.QualifiedName; TinyUa.Core.Types.LocalizedText; TinyUa.Core.Types.DataValue; TinyUa.Core.Types.ExtensionObject; TinyUa.Core.Binary.NodeIdCodec; TinyUa.Core.Binary.VariantCodec; TinyUa.Core.Binary.ExpandedNodeIdCodec; TinyUa.Core.Binary.QualifiedNameCodec; TinyUa.Core.Binary.LocalizedTextCodec; TinyUa.Core.IDecodable; TinyUa.Core.IEncodable; TinyUa.Core.Security.Certificates.CertificateValidator; TinyUa.Core.Security.Cryptography.AesCryptography; TinyUa.Core.Security.Cryptography.RsaCryptography; TinyUa.Core.Security.Policies.Aes128Sha256RsaOaepPolicy; TinyUa.Core.Security.Policies.Aes256Sha256RsaPssPolicy; TinyUa.Core.Security.Policies.Basic256Sha256Policy; TinyUa.Core.Security.Policies.SecurityPolicyBase; TinyUa.Core.Security.SecurityPolicyFactory; TinyUa.Core.Security.UserIdentityToken; TinyUa.Core.Types.NodeId; TinyUa.Core.Types.Header; TinyUa.Core.Types.Hello; TinyUa.Core.Types.Acknowledge; TinyUa.Core.Types.ErrorMessage; TinyUa.Core.Types.SequenceHeader; TinyUa.Core.Types.ISecurityHeader; TinyUa.Core.Types.SymmetricAlgorithmHeader; TinyUa.Core.Types.AsymmetricAlgorithmHeader; TinyUa.Core.Types.QualifiedName; TinyUa.Core.Types.LocalizedText; TinyUa.Core.Types.DataValue; TinyUa.Core.Types.ExtensionObject; TinyUa.Core.Binary.NodeIdCodec; TinyUa.Core.Binary.VariantCodec; TinyUa.Core.Binary.ExpandedNodeIdCodec; TinyUa.Core.Binary.QualifiedNameCodec; TinyUa.Core.Binary.LocalizedTextCodec; TinyUa.Core.IDecodable; TinyUa.Core.IEncodable; TinyUa.Core.Security.Certificates.CertificateValidator; TinyUa.Core.Security.Cryptography.AesCryptography; TinyUa.Core.Security.Cryptography.RsaCryptography; TinyUa.Core.Security.Policies.Aes128Sha256RsaOaepPolicy; TinyUa.Core.Security.Policies.Aes256Sha256RsaPssPolicy; TinyUa.Core.Security.Policies.Basic256Sha256Policy; TinyUa.Core.Security.Policies.SecurityPolicyBase; TinyUa.Core.Security.SecurityPolicyFactory; TinyUa.Core.Security.UserIdentityToken; TinyUa.Core.Types.NodeId; TinyUa.Core.Types.Header; TinyUa.Core.Types.Hello; TinyUa.Core.Types.Acknowledge; TinyUa.Core.Types.ErrorMessage; TinyUa.Core.Types.SequenceHeader; TinyUa.Core.Types.ISecurityHeader; TinyUa.Core.Types.SymmetricAlgorithmHeader; TinyUa.Core.Types.AsymmetricAlgorithmHeader; TinyUa.Core.Types.QualifiedName; TinyUa.Core.Types.LocalizedText; TinyUa.Core.Types.DataValue; TinyUa.Core.Types.ExtensionObject; TinyUa.Core.Binary.NodeIdCodec; TinyUa.Core.Binary.VariantCodec; TinyUa.Core.Binary.ExpandedNodeIdCodec; TinyUa.Core.Binary.QualifiedNameCodec; TinyUa.Core.Binary.LocalizedTextCodec; TinyUa.Core.IDecodable; TinyUa.Core.IEncodable; TinyUa.Core.Security.Certificates.CertificateValidator; TinyUa.Core.Security.Cryptography.AesCryptography; TinyUa.Core.Security.Cryptography.RsaCryptography; TinyUa.Core.Security.Policies.Aes128Sha256RsaOaepPolicy; TinyUa.Core.Security.Policies.Aes256Sha256RsaPssPolicy; TinyUa.Core.Security.Policies.Basic256Sha256Policy; TinyUa.Core.Security.Policies.SecurityPolicyBase; TinyUa.Core.Security.SecurityPolicyFactory; TinyUa.Core.Security.UserIdentityToken; TinyUa.Core.Types.NodeId; TinyUa.Core.Types.Header; TinyUa.Core.Types.Hello; TinyUa.Core.Types.Acknowledge; TinyUa.Core.Types.ErrorMessage; TinyUa.Core.Types.SequenceHeader; TinyUa.Core.Types.ISecurityHeader; TinyUa.Core.Types.SymmetricAlgorithmHeader; TinyUa.Core.Types.AsymmetricAlgorithmHeader; TinyUa.Core.Types.QualifiedName; TinyUa.Core.Types.LocalizedText; TinyUa.Core.Types.DataValue; TinyUa.Core.Types.ExtensionObject; TinyUa.Core.Binary.NodeIdCodec; TinyUa.Core.Binary.VariantCodec; TinyUa.Core.Binary.ExpandedNodeIdCodec; TinyUa.Core.Binary.QualifiedNameCodec; TinyUa.Core.Binary.LocalizedTextCodec; TinyUa.Core.IDecodable; TinyUa.Core.IEncodable; TinyUa.Core.Security.Certificates.CertificateValidator; TinyUa.Core.Security.Cryptography.AesCryptography; TinyUa.Core.Security.Cryptography.RsaCryptography; TinyUa.Core.Security.Policies.Aes128Sha256RsaOaepPolicy; TinyUa.Core.Security.Policies.Aes256Sha256RsaPssPolicy; TinyUa.Core.Security.Policies.Basic256Sha256Policy; TinyUa.Core.Security.Policies.SecurityPolicyBase; TinyUa.Core.Security.SecurityPolicyFactory; TinyUa.Core.Security.UserIdentityToken; TinyUa.Core.Types.NodeId; TinyUa.Core.Types.Header; TinyUa.Core.Types.Hello; TinyUa.Core.Types.Acknowledge; TinyUa.Core.Types.ErrorMessage; TinyUa.Core.Types.SequenceHeader; TinyUa.Core.Types.ISecurityHeader; TinyUa.Core.Types.SymmetricAlgorithmHeader; TinyUa.Core.Types.AsymmetricAlgorithmHeader; TinyUa.Core.Types.QualifiedName; TinyUa.Core.Types.LocalizedText; TinyUa.Core.Types.DataValue; TinyUa.Core.Types.ExtensionObject

**Emerged in:** 83a3541d80

**How:** The smell has been present since 83a3541d80 ('initialize repository'), which added the whole solution in one import: Core (Binary/Types/Security/Logging), Transport, Client (Connection/Services/Subscriptions/Discovery), Example, Explorer, Benchmarks and the two test projects. Their using directives already gave about 72 dependencies among 23 namespaces, an average degree of about 6.3 by 2E/N, close to the 6.35 reported now. I could not reproduce Designite's exact node count, so this level is an estimate. Later commits added namespaces and edges but did not remove the density.

**Timeline:**

- `83a3541d80`: Initial import of all projects. The Core sub-namespaces depend on each other in both directions (Binary<->Types, Security<->Policies, Policies->Cryptography, Core->Binary). Client.Connection, Client and Client.Subscriptions each depend on 5-9 namespaces, Transport depends on 4, and Explorer.ViewModels and Security.Tests on 7-8 each. This already makes a dense namespace graph.
- `32f512e271`: Added the TinyUa.CertGen project (cert generator), a new component. Security.Tests depends on it in the analyzed version.
- `b4ebba884e`: Renamed namespaces TinyUa.Core.Client.* to TinyUa.Client.* and TinyUa.Core.Transport to TinyUa.Transport. The dependency structure did not change.
- `0cd1d59c23`: 'refactoring all' added the TinyUa.Client.Security namespace (ClientCertificateProvider, UserIdentityFactory), ConnectionOrchestrator, PublishEngine and SubscriptionRegistry. This added Client.Connection<->Client.Security and Client.Security->Client/Connection/Services/Certificates edges, including new cycles.
- `10dc451dc6`: New benchmarks (KepwareTest, LatencyBenchmarks) made Benchmarks depend on Client.Services and Core.Types as well.
- `a39864c833`: More benchmarks made Benchmarks depend on Core.Binary and Client.Subscriptions.
- `0f3ce6451a`: Added the TinyUa.Testing namespace (UaFaultProxy). Client.Tests and Benchmarks now depend on it.
- `e81fe8195b`: Added Security.Tests regression tests that depend on TinyUa.CertGen, TinyUa.Explorer.Services, TinyUa.Testing and Client.Security. This is the largest spread of test-to-component edges, up to 15 outgoing dependencies from Security.Tests.

## 2. Scattered Functionality in TinyUa.Benchmarks (TinyUa.Benchmarks)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Testing

**Classes:** TinyUa.Client.UaClient; TinyUa.Testing.UaFaultProxy; TinyUa.Client.UaClientOptions

**Emerged in:** 0f3ce6451a

**How:** Commit 0f3ce6451a added the test helper UaFaultProxy (namespace TinyUa.Testing, in TinyUa.Client.Tests/Testing) and linked that file into the Benchmarks project through TinyUa.Benchmarks.csproj. The same commit added ConnectionFaultBenchmark, which builds UaClient instances from a UaClientOptions factory and points them at UaFaultProxy. From then on, the Benchmarks component realizes one concern, client connection and fault behaviour, using both TinyUa.Client (UaClient/UaClientOptions) and TinyUa.Testing (UaFaultProxy). At the parent commit, Benchmarks used only UaClient and UaClientOptions, and UaFaultProxy did not exist.

**Timeline:**

- `0cd1d59c23`: 'refactoring all': UaClientOptions moved into its own file, TinyUa.Client/UaClientOptions.cs. Benchmarks' Program.cs already created UaClient with UaClientOptions.
- `0f3ce6451a`: Added UaFaultProxy (TinyUa.Testing) and linked it into TinyUa.Benchmarks.csproj. Added ConnectionFaultBenchmark, which uses UaFaultProxy together with UaClient and UaClientOptions. The smell emerges here.
- `e81fe8195b`: Changed UaFaultProxy, UaClient and UaClientOptions as part of 'fix some bugs'.
- `dd04f61e46`: Added KepwareSecurityBenchmark, which also creates UaFaultProxy instances to drive UaClient connections. This adds more Benchmarks code that depends on both components.

## 3. Scattered Functionality in TinyUa.Benchmarks (TinyUa.Benchmarks)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Client.Subscriptions

**Classes:** TinyUa.Client.ClientBuilder; TinyUa.Client.UaClient; TinyUa.Client.Subscriptions.Subscription

**Emerged in:** 10dc451dc6

**How:** Commit 10dc451dc6 added KepwareTest.cs and LatencyBenchmarks.cs to Benchmarks. Both connect through the fluent UaClient.ConnectTo(url)...BuildAndRunAsync() chain, which returns TinyUa.Client.ClientBuilder. KepwareTest also subscribes with SubscribeAsync and disposes the returned Subscription (TinyUa.Client.Subscriptions). So Benchmarks now used ClientBuilder/UaClient and Subscription together. Before this commit, Benchmarks' Program.cs used UaClient and SubscribeAsync but never ClientBuilder. Benchmarks never names ClientBuilder explicitly, so this date assumes the tool counts types reached only through method calls.

**Timeline:**

- `83a3541d80`: Initial code: Benchmarks Program.cs uses UaClient and SubscribeAsync, which returns a Subscription.
- `0cd1d59c23`: ClientBuilder pulled out of UaClient into the top-level class TinyUa.Client.ClientBuilder. SubscriptionManager.cs (which holds Subscription) was refactored.
- `10dc451dc6`: Added KepwareTest and LatencyBenchmarks, which use UaClient.ConnectTo() (ClientBuilder) alongside subscriptions (Subscription). The smell emerges here.
- `a39864c833`: Added SubscriptionStressBenchmark, which declares Subscription variables and arrays and reads their counters. NoneKepwareBenchmark also configures SubscriptionDispatchOptions. Both deepen the dependency on TinyUa.Client.Subscriptions.
- `e81fe8195b`: Moved part of Subscription into the partial file Subscription.Lifecycle.cs. Also changed ClientBuilder, UaClient and SubscriptionManager.
- `02877cbc3f`: Split Subscription further, adding Subscription.Recovery.cs. Also changed ClientBuilder.
- `dd04f61e46`: Extended Subscription recovery, SubscriptionManager and UaClient.

## 4. Scattered Functionality in TinyUa.Benchmarks (TinyUa.Benchmarks)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Types

**Classes:** TinyUa.Client.ClientBuilder; TinyUa.Client.UaClient; TinyUa.Core.Types.StatusCode; TinyUa.Core.Types.NodeId

**Emerged in:** 10dc451dc6

**How:** Commit 10dc451dc6 added KepwareTest.cs and LatencyBenchmarks.cs. Both create clients through UaClient.ConnectTo(...) (ClientBuilder) and also work directly with TinyUa.Core.Types values: NodeId arrays and checks on result StatusCode. Benchmarks thus came to realize the same client-access concern through both TinyUa.Client (ClientBuilder/UaClient) and TinyUa.Core.Types (NodeId/StatusCode). Before this commit, only Program.cs used UaClient and NodeId; there was no ClientBuilder use and no StatusCode handling.

**Timeline:**

- `83a3541d80`: Initial code: Benchmarks Program.cs uses UaClient and NodeId.
- `0cd1d59c23`: Created the top-level TinyUa.Client.ClientBuilder in ClientBuilder.cs. Also refactored NodeId.
- `10dc451dc6`: Added KepwareTest and LatencyBenchmarks, which use ClientBuilder via UaClient.ConnectTo together with NodeId[] and StatusCode checks. The smell emerges here.
- `a39864c833`: Expanded LatencyBenchmarks and added MemoryKepwareBenchmark and NoneKepwareBenchmark. All of them use many NodeId and StatusCode.IsGood/GetStatusText calls next to UaClient.ConnectTo.
- `e81fe8195b`: Changed ClientBuilder, UaClient, NodeId and UaTypes (StatusCode).
- `dd04f61e46`: Changed UaClient, NodeId and UaTypes (StatusCode), and added KepwareSecurityBenchmark, which uses the same classes.

## 5. Cyclic Dependency in TinyUa.Client (TinyUa.Client)

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Client' TinyUa.Client.Subscriptions

**Classes:** TinyUa.Client.UaClient; TinyUa.Client.BinaryDecoderExtensions; TinyUa.Client.Subscriptions.PublishEngine; TinyUa.Client.Subscriptions.SubscriptionRouter

**Emerged in:** e81fe8195b

**How:** In e81fe8195b PublishEngine (TinyUa.Client.Subscriptions) started calling the static UaClient.IsConnectionError in OnPublishFaulted and OnPublishResponseAsync. That added a dependency from Subscriptions back to TinyUa.Client, which already depended on Subscriptions through UaClient's use of SubscriptionRouter, Subscription and SubscriptionManager. Before this, Subscriptions reached TinyUa.Client only through the TaskExtensions.Forget extension method, and Designite does not count extension calls (TaskExtensions shows up as an isolated class in smell 4).

**Timeline:**

- `83a3541d80`: Initial import: UaClient depends on SubscriptionRouter/SubscriptionManager/Subscription (namespaces still TinyUa.Core.Client[.Subscriptions]).
- `b4ebba884e`: Namespaces renamed to TinyUa.Client and TinyUa.Client.Subscriptions. Only the TinyUa.Client -> Subscriptions direction exists.
- `0cd1d59c23`: 'refactoring all' adds PublishEngine to Subscriptions and rewires UaClient through SubscriptionRouter/SubscriptionRegistry.
- `e81fe8195b`: PublishEngine calls UaClient.IsConnectionError, which closes the TinyUa.Client <-> Subscriptions cycle.
- `1783536852`: SubscriptionManager throws TinyUa.Client.UaConnectionException, adding a second back-edge.
- `02877cbc3f`: New Subscription.Recovery.cs calls UaClient.IsConnectionError and SubscriptionRouter throws UaConnectionException, so there are more back-edges.

## 6. Cyclic Dependency in TinyUa.Client (TinyUa.Client)

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Client' TinyUa.Client.Subscriptions' TinyUa.Client.Connection

**Classes:** TinyUa.Client.UaClient; TinyUa.Client.BinaryDecoderExtensions; TinyUa.Client.Subscriptions.PublishEngine; TinyUa.Client.Subscriptions.SubscriptionRouter; TinyUa.Client.Connection.ConnectionOrchestrator; TinyUa.Client.Connection.ReconnectEngine; TinyUa.Client.Connection.UaConnection

**Emerged in:** b4ebba884e

**How:** The three-way cycle was already in the initial import under the old namespaces: UaClient -> Subscriptions (SubscriptionRouter), SubscriptionRouter -> Connection (UaConnection field), and ReconnectEngine -> TinyUa.Client (UaClientOptions field). The 'fix namespace' commit b4ebba884e renamed TinyUa.Core.Client.* to TinyUa.Client.*, so from then on the cycle runs through the components named in the smell.

**Timeline:**

- `83a3541d80`: Initial import adds UaClient, SubscriptionRouter (holds UaConnection), ReconnectEngine (holds UaClientOptions) and UaConnection, so the dependency loop exists under the TinyUa.Core.Client.* namespaces.
- `b4ebba884e`: Namespaces renamed to TinyUa.Client / .Subscriptions / .Connection. The cycle now involves the reported components.
- `0cd1d59c23`: Adds ConnectionOrchestrator (field of type UaClientOptions) and PublishEngine, giving the cycle more edges.
- `e81fe8195b`: PublishEngine calls UaClient.IsConnectionError (direct Subscriptions -> Client edge).
- `1783536852`: ReconnectEngine calls UaClient.IsConnectionError and uses Subscription. SubscriptionManager throws UaConnectionException.
- `02877cbc3f`: ReconnectEngine throws UaConnectionException. Subscription.Recovery and SubscriptionRouter add more back-references to TinyUa.Client.

## 7. Cyclic Dependency in TinyUa.Client (TinyUa.Client)

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Client' TinyUa.Client.Subscriptions' TinyUa.Client.Connection' TinyUa.Client.Security

**Classes:** TinyUa.Client.UaClient; TinyUa.Client.BinaryDecoderExtensions; TinyUa.Client.Subscriptions.PublishEngine; TinyUa.Client.Subscriptions.SubscriptionRouter; TinyUa.Client.Connection.ConnectionOrchestrator; TinyUa.Client.Connection.ReconnectEngine; TinyUa.Client.Connection.UaConnection; TinyUa.Client.Security.ClientCertificateProvider; TinyUa.Client.Security.ServerIdentity

**Emerged in:** 0cd1d59c23

**How:** I infer 0cd1d59c23, assuming Designite counts parameter types as dependencies. That commit created the TinyUa.Client.Security component: ConnectionOrchestrator calls ClientCertificateProvider.LoadOrGenerate and UserIdentityFactory.Build, and those take CertificateOptions and UserIdentityOptions from TinyUa.Client as parameters. This closes Client -> Subscriptions -> Connection -> Security -> Client. If parameter types are not counted, the cycle only appeared with ServerIdentity in dd04f61e46.

**Timeline:**

- `b4ebba884e`: Namespace rename creates the Client -> Subscriptions -> Connection -> Client loop (see smell 2).
- `0cd1d59c23`: Adds Security/ClientCertificateProvider (CertificateOptions parameter) and UserIdentityFactory (UserIdentityOptions parameter), called from ConnectionOrchestrator. Security joins the cycle.
- `e81fe8195b`: Subscriptions starts calling UaClient.IsConnectionError, which tightens the Client/Subscriptions part of the loop.
- `dd04f61e46`: Adds ServerIdentity (SecurityOptions, calls UaConnection.CheckSessionNonce), used by ConnectionOrchestrator, ReconnectEngine and UaConnection, so Security now also depends directly on Connection.

## 8. Feature Concentration in TinyUa.Client (TinyUa.Client)

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [UaClient' ClientBuilder' ErrorMode' UaClientOptions' SecurityOptions' UserIdentityOptions' CertificateOptions]' [ClientStateMachine' ClientState]' [BinaryDecoderExtensions]' [TaskExtensions]' [UaConnectionException]' [UaOperationException]. LCC (Lack of Component Cohesion) = 0'46

**Classes:** TinyUa.Client.UaClient; TinyUa.Client.ClientBuilder; TinyUa.Client.ClientStateMachine; TinyUa.Client.BinaryDecoderExtensions; TinyUa.Client.TaskExtensions; TinyUa.Client.ClientState; TinyUa.Client.ErrorMode; TinyUa.Client.UaClientOptions; TinyUa.Client.SecurityOptions; TinyUa.Client.UserIdentityOptions; TinyUa.Client.CertificateOptions; TinyUa.Client.UaConnectionException; TinyUa.Client.UaOperationException

**Emerged in:** b4ebba884e

**How:** The TinyUa.Client namespace came into being in b4ebba884e, when TinyUa.Core.Client was renamed. From the start it held unrelated groups: UaClient with its options, BinaryDecoderExtensions, TaskExtensions, and the two exception classes. That makes about 5 independent sets among 12 classes, an LCC of about 0.42, well above the 0.2 that already triggers the smell elsewhere. The same classes existed since the initial import under TinyUa.Core.Client.

**Timeline:**

- `83a3541d80`: Adds UaClient (with ClientState and a nested ClientBuilder), UaClientOptions/SecurityOptions/UserIdentityOptions/CertificateOptions/ErrorMode, BinaryDecoderExtensions, TaskExtensions, UaConnectionException and UaOperationException in namespace TinyUa.Core.Client.
- `b4ebba884e`: Namespace renamed to TinyUa.Client. The component with its independent class sets exists.
- `0cd1d59c23`: Moves ClientBuilder to its own file and adds ClientStateMachine, a separate [ClientStateMachine, ClientState] set.

## 9. Scattered Functionality in TinyUa.Client (TinyUa.Client)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Logging' TinyUa.Client.Connection' TinyUa.Client.Subscriptions

**Classes:** TinyUa.Core.Logging.SecurityDebugLogger; TinyUa.Client.Connection.ConnectionOrchestrator; TinyUa.Client.Connection.UaConnection; TinyUa.Core.Logging.LoggerExtensions; TinyUa.Client.Connection.ReconnectEngine; TinyUa.Client.Subscriptions.SubscriptionRegistry; TinyUa.Client.Subscriptions.Subscription

**Emerged in:** b4ebba884e

**How:** Already at b4ebba884e, UaClient methods such as ConnectAsync, OnConnectionLostAsync and StopAsyncCore used Core.Logging (SecurityDebugLogger, logger extension methods), Connection (UaConnection, ReconnectEngine) and Subscriptions (Subscription, SubscriptionManager) together. The smell appears once these components carried their TinyUa.Client.* names, which happened in the namespace-rename commit. The usage pattern itself dates from the initial import.

**Timeline:**

- `83a3541d80`: UaClient combines SecurityDebugLogger/logger calls with UaConnection, ReconnectEngine and Subscription in the same methods (old TinyUa.Core.Client namespaces).
- `b4ebba884e`: Namespace rename produces the TinyUa.Client, TinyUa.Client.Connection and TinyUa.Client.Subscriptions components.
- `0cd1d59c23`: Adds ConnectionOrchestrator and SubscriptionRegistry, which UaClient uses together with SecurityDebugLogger.BeginScope. The concern is spread further.

## 10. Unstable Dependency in TinyUa.Client (TinyUa.Client)

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Client.Subscriptions' TinyUa.Client.Services

**Classes:** TinyUa.Client.SubscriptionDispatchOptions; TinyUa.Client.ResponseHeader; TinyUa.Client.DiagnosticInfo

**Emerged in:** b4ebba884e

**How:** From b4ebba884e on, TinyUa.Client depended on Services (BinaryDecoderExtensions decodes ResponseHeader) and on Subscriptions (UaClient). The tool's instability values could not be recomputed exactly, so b4ebba884e (the namespace rename that created these components) is inferred as the point where the dependency on the less stable components first existed. Later commits added the listed participants: SubscriptionDispatchOptions (a39864c833) and DiagnosticInfo usage (605a4b2963).

**Timeline:**

- `83a3541d80`: BinaryDecoderExtensions uses ResponseHeader and UaClient uses the subscription classes (old namespaces).
- `b4ebba884e`: Namespace rename: the TinyUa.Client -> TinyUa.Client.Services / .Subscriptions dependencies exist under the reported names.
- `a39864c833`: Adds Subscriptions/SubscriptionDispatchOptions, referenced from UaClientOptions (and later ClientBuilder.WithSubscriptionDispatch).
- `605a4b2963`: BinaryDecoderExtensions.SkipDiagnosticInfos now calls Services.DiagnosticInfo.Decode.

## 11. Cyclic Dependency in TinyUa.Client.Connection (TinyUa.Client)

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Client.Connection' TinyUa.Client.Security

**Classes:** TinyUa.Client.Connection.ConnectionOrchestrator; TinyUa.Client.Connection.ReconnectEngine; TinyUa.Client.Connection.UaConnection; TinyUa.Client.Security.ClientCertificateProvider; TinyUa.Client.Security.ServerIdentity

**Emerged in:** dd04f61e46

**How:** dd04f61e46 added Security/ServerIdentity, which calls the static UaConnection.CheckSessionNonce. This was the first dependency from TinyUa.Client.Security to TinyUa.Client.Connection. Connection already depended on Security through calls to ClientCertificateProvider and UserIdentityFactory, so the two components now form a cycle.

**Timeline:**

- `0cd1d59c23`: Adds the Security component (ClientCertificateProvider, UserIdentityFactory), used by ConnectionOrchestrator (Connection -> Security).
- `605a4b2963`: Connection keeps using the Security helpers (UaConnection/ConnectionOrchestrator call ClientCertificateProvider/UserIdentityFactory).
- `dd04f61e46`: Adds ServerIdentity, which references UaConnection (Security -> Connection) and is held and used by UaConnection, ConnectionOrchestrator and ReconnectEngine, closing the cycle.

## 12. Scattered Functionality in TinyUa.Client.Connection (TinyUa.Client)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Logging' TinyUa.Client.Subscriptions

**Classes:** TinyUa.Client.UaClient; TinyUa.Core.Logging.LoggerExtensions; TinyUa.Client.Subscriptions.Subscription

**Emerged in:** 1783536852

**How:** In 1783536852, ReconnectEngine.RepublishAsync (Connection) began combining Subscription calls, the static UaClient.IsConnectionError and logger extension calls (LoggerExtensions). From then on Connection uses TinyUa.Client, Core.Logging and Subscriptions together. Before this commit, Connection code did not call into UaClient.

**Timeline:**

- `0cd1d59c23`: Connection classes use logger extensions and Subscription-related types, but nothing from UaClient.
- `1783536852`: ReconnectEngine.RepublishAsync uses Subscription, UaClient.IsConnectionError and _logger.LogWarning/LogDebug together.
- `02877cbc3f`: ReconnectEngine adds more Subscription handling alongside the UaClient and logger calls.
- `dd04f61e46`: ReconnectEngine adds TransferAsync, which uses Subscription and UaClient.IsConnectionError again.

## 13. Unstable Dependency in TinyUa.Client.Discovery (TinyUa.Client)

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Transport' TinyUa.Client.Connection

**Classes:** TinyUa.Client.Discovery.SecurityTokenRequestType; TinyUa.Client.Discovery.OpenSecureChannelParameters; TinyUa.Client.Discovery.UaConnection

**Emerged in:** 0f3ce6451a

**How:** This is inferred and could not be confirmed. EndpointDiscoverer has used UaConnection, OpenSecureChannelParameters and SecurityTokenRequestType (Transport) since the initial import. Until 0f3ce6451a, though, Discovery had a single dependent (Explorer's SecuritySelectionViewModel), which made it very unstable. In 0f3ce6451a ConnectionFaultBenchmark and ConnectionCancellationTests started using EndpointDiscoverer, lowering Discovery's instability below that of Transport/Connection.

**Timeline:**

- `83a3541d80`: EndpointDiscoverer creates UaConnection and uses OpenSecureChannelParameters/SecurityTokenRequestType from the transport (old namespaces).
- `b4ebba884e`: Namespaces renamed to TinyUa.Client.Discovery, TinyUa.Client.Connection and TinyUa.Transport.
- `0f3ce6451a`: New ConnectionFaultBenchmark and ConnectionCancellationTests depend on EndpointDiscoverer, which makes Discovery more stable.
- `605a4b2963`: New ConnectionDiagnostics benchmark also depends on EndpointDiscoverer.
- `dd04f61e46`: New KepwareSecurityBenchmark adds another dependent of Discovery.

## 14. Unstable Dependency in TinyUa.Client.Security (TinyUa.Client)

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Client.Connection

**Classes:** TinyUa.Client.Security.UaConnection

**Emerged in:** dd04f61e46

**How:** Security had no dependency on Connection until dd04f61e46. That commit added ServerIdentity, which calls UaConnection.CheckSessionNonce, making the Security component depend on the less stable Connection component.

**Timeline:**

- `0cd1d59c23`: Security component created (ClientCertificateProvider, UserIdentityFactory) with no dependency on Connection.
- `dd04f61e46`: ServerIdentity added, which uses UaConnection (Security -> Connection).

## 15. God Component in TinyUa.Client.Services (TinyUa.Client)

**Designite:** The tool detected the smell in this component because the component contains high number of classes. Number of classes in the component are: 74

**Classes:** TinyUa.Client.Services.BrowseDirection; TinyUa.Client.Services.TimestampsToReturn; TinyUa.Client.Services.ViewDescription; TinyUa.Client.Services.BrowseDescription; TinyUa.Client.Services.BrowseParameters; TinyUa.Client.Services.BrowseRequest; TinyUa.Client.Services.ReferenceDescription; TinyUa.Client.Services.BrowseResult; TinyUa.Client.Services.BrowseResponse; TinyUa.Client.Services.BrowseNextRequest; TinyUa.Client.Services.BrowseNextResponse; TinyUa.Client.Services.CloseSecureChannelRequest; TinyUa.Client.Services.DeleteMonitoredItemsParameters; TinyUa.Client.Services.DeleteMonitoredItemsRequest; TinyUa.Client.Services.DeleteMonitoredItemsResponse; TinyUa.Client.Services.DeleteSubscriptionsParameters; TinyUa.Client.Services.DeleteSubscriptionsRequest; TinyUa.Client.Services.DeleteSubscriptionsResponse; TinyUa.Client.Services.UserTokenPolicy; TinyUa.Client.Services.EndpointDescription; TinyUa.Client.Services.GetEndpointsRequest; TinyUa.Client.Services.GetEndpointsResponse; TinyUa.Client.Services.RequestHeader; TinyUa.Client.Services.ResponseHeader; TinyUa.Client.Services.DiagnosticInfo; TinyUa.Client.Services.OpenSecureChannelRequest; TinyUa.Client.Services.OpenSecureChannelResponse; TinyUa.Client.Services.SubscriptionAcknowledgement; TinyUa.Client.Services.PublishParameters; TinyUa.Client.Services.PublishRequest; TinyUa.Client.Services.MonitoredItemNotification; TinyUa.Client.Services.DataChangeNotificationData; TinyUa.Client.Services.NotificationMessage; TinyUa.Client.Services.PublishResult; TinyUa.Client.Services.PublishResponse; TinyUa.Client.Services.AttributeId; TinyUa.Client.Services.ReadValueId; TinyUa.Client.Services.ReadParameters; TinyUa.Client.Services.ReadRequest; TinyUa.Client.Services.ReadResponse; TinyUa.Client.Services.ReadResult; TinyUa.Client.Services.RepublishParameters; TinyUa.Client.Services.RepublishRequest; TinyUa.Client.Services.RepublishResponse; TinyUa.Client.Services.IServiceRequest; TinyUa.Client.Services.IServiceResponse; TinyUa.Client.Services.ApplicationType; TinyUa.Client.Services.ApplicationDescription; TinyUa.Client.Services.CreateSessionParameters; TinyUa.Client.Services.CreateSessionRequest; TinyUa.Client.Services.CreateSessionResponse; TinyUa.Client.Services.SignatureData; TinyUa.Client.Services.ActivateSessionParameters; TinyUa.Client.Services.ActivateSessionRequest; TinyUa.Client.Services.ActivateSessionResponse; TinyUa.Client.Services.CloseSessionRequest; TinyUa.Client.Services.CloseSessionResponse; TinyUa.Client.Services.MonitoringMode; TinyUa.Client.Services.MonitoringParameters; TinyUa.Client.Services.MonitoredItemCreateRequest; TinyUa.Client.Services.CreateSubscriptionParameters; TinyUa.Client.Services.CreateSubscriptionRequest; TinyUa.Client.Services.CreateSubscriptionResponse; TinyUa.Client.Services.CreateMonitoredItemsParameters; TinyUa.Client.Services.CreateMonitoredItemsRequest; TinyUa.Client.Services.MonitoredItemCreateResult; TinyUa.Client.Services.CreateMonitoredItemsResponse; TinyUa.Client.Services.TransferSubscriptionsRequest; TinyUa.Client.Services.TransferSubscriptionsResponse; TinyUa.Client.Services.WriteValue; TinyUa.Client.Services.WriteParameters; TinyUa.Client.Services.WriteRequest; TinyUa.Client.Services.WriteResponse; TinyUa.Client.Services.WriteResult

**Emerged in:** b4ebba884e

**How:** Services already had about 69 request/response/DTO classes in the initial import, under namespace TinyUa.Core.Client.Services. The 'fix namespace' commit b4ebba884e renamed it to TinyUa.Client.Services, and the component exceeded the class-count threshold from that point. Later commits only added more classes.

**Timeline:**

- `83a3541d80`: Initial import adds about 69 classes across BrowseService, SessionService, SubscriptionService, PublishService, ReadService, WriteService, ProtocolTypes, etc.
- `b4ebba884e`: Namespace renamed to TinyUa.Client.Services.
- `0cd1d59c23`: Adds ServiceInterfaces.cs (IServiceRequest, IServiceResponse).
- `dd04f61e46`: Adds TransferSubscriptionsService.cs (TransferSubscriptionsRequest/Response), bringing the count to 74.

## 16. Scattered Functionality in TinyUa.Client.Services (TinyUa.Client)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Binary

**Classes:** TinyUa.Client.BinaryDecoderExtensions; TinyUa.Core.Binary.BinaryDecoder; TinyUa.Core.Binary.NodeIdCodec

**Emerged in:** b4ebba884e

**How:** Since the initial import, the Services response decoders have used BinaryDecoderExtensions (CheckServiceFault, SkipDiagnosticInfos) together with Core.Binary's BinaryDecoder and NodeIdCodec. The smell, with components named TinyUa.Client.Services and TinyUa.Client, appears in b4ebba884e, which renamed the TinyUa.Core.Client namespaces.

**Timeline:**

- `83a3541d80`: Services classes decode via BinaryDecoder/NodeIdCodec and call the BinaryDecoderExtensions helpers.
- `b4ebba884e`: Namespace rename to TinyUa.Client / TinyUa.Client.Services.

## 17. Scattered Functionality in TinyUa.Client.Services (TinyUa.Client)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Binary' TinyUa.Core.Types

**Classes:** TinyUa.Core.Binary.NodeIdCodec; TinyUa.Core.Binary.BinaryEncoder; TinyUa.Core.Types.ExtensionObject; TinyUa.Core.Binary.BinaryDecoder; TinyUa.Core.Types.NodeId; TinyUa.Core.Types.DataValue

**Emerged in:** b4ebba884e

**How:** Services classes have encoded and decoded through Core.Binary (BinaryEncoder, BinaryDecoder, NodeIdCodec) together with Core.Types (NodeId, DataValue, ExtensionObject) since the initial import. The smell's component TinyUa.Client.Services got that name in the namespace rename b4ebba884e.

**Timeline:**

- `83a3541d80`: Services request/response classes use NodeIdCodec, BinaryEncoder/Decoder, NodeId, DataValue and ExtensionObject.
- `b4ebba884e`: Namespace rename makes the user component TinyUa.Client.Services.

## 18. Scattered Functionality in TinyUa.Client.Services (TinyUa.Client)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Binary' TinyUa.Core.Types

**Classes:** TinyUa.Client.BinaryDecoderExtensions; TinyUa.Core.Binary.BinaryDecoder; TinyUa.Core.Types.DataValue; TinyUa.Core.Types.ExtensionObject

**Emerged in:** b4ebba884e

**How:** Services decoders (Read, Publish, Subscription responses) have combined BinaryDecoderExtensions, BinaryDecoder, DataValue.Decode and ExtensionObject.Decode since the initial import. The reported components TinyUa.Client and TinyUa.Client.Services exist from the namespace rename b4ebba884e.

**Timeline:**

- `83a3541d80`: Services decoders use BinaryDecoderExtensions together with BinaryDecoder, DataValue and ExtensionObject.
- `b4ebba884e`: Namespace rename to TinyUa.Client / TinyUa.Client.Services.

## 19. Unstable Dependency in TinyUa.Client.Services (TinyUa.Client)

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Transport

**Classes:** TinyUa.Client.Services.OpenSecureChannelParameters; TinyUa.Client.Services.ChannelSecurityToken; TinyUa.Client.Services.OpenSecureChannelResult

**Emerged in:** b4ebba884e

**How:** Services/ProtocolTypes (OpenSecureChannelRequest/Response) has used OpenSecureChannelParameters, OpenSecureChannelResult and ChannelSecurityToken, which are defined in Transport/SecureConnection.cs, since the initial import. The component names TinyUa.Client.Services and TinyUa.Transport date from b4ebba884e, so the smell is inferred to start there. The instability values could not be recomputed exactly.

**Timeline:**

- `83a3541d80`: ProtocolTypes references the OpenSecureChannel transport types (old TinyUa.Core.Transport namespace).
- `b4ebba884e`: Namespaces renamed to TinyUa.Client.Services and TinyUa.Transport.

## 20. Feature Concentration in TinyUa.Client.Subscriptions (TinyUa.Client)

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [PublishEngine' Subscription' SubscriptionManager' MonitoredItem' SubscriptionRegistry' Creation' SubscriptionRouter' NotificationOverflowPolicy' SubscriptionDispatchOptions]' [DispatchItem]. LCC (Lack of Component Cohesion) = 0'2

**Classes:** TinyUa.Client.Subscriptions.PublishEngine; TinyUa.Client.Subscriptions.Subscription; TinyUa.Client.Subscriptions.NotificationOverflowPolicy; TinyUa.Client.Subscriptions.SubscriptionDispatchOptions; TinyUa.Client.Subscriptions.SubscriptionManager; TinyUa.Client.Subscriptions.MonitoredItem; TinyUa.Client.Subscriptions.DispatchItem; TinyUa.Client.Subscriptions.SubscriptionRegistry; TinyUa.Client.Subscriptions.Creation; TinyUa.Client.Subscriptions.SubscriptionRouter

**Emerged in:** a39864c833

**How:** a39864c833 added backpressure: the private nested DispatchItem class inside Subscription, plus SubscriptionDispatchOptions and NotificationOverflowPolicy. DispatchItem only references Services types, and Subscription uses it only as a generic Channel<DispatchItem> argument, so it forms a separate class set. Before this, all Subscriptions classes were connected.

**Timeline:**

- `0cd1d59c23`: Adds PublishEngine and SubscriptionRegistry to the cohesive Subscriptions component.
- `a39864c833`: Adds DispatchItem (isolated), SubscriptionDispatchOptions and NotificationOverflowPolicy: 2 independent sets in 9 classes.
- `e81fe8195b`: Splits Subscription into the partial Subscription.Lifecycle.cs.
- `02877cbc3f`: Adds the nested Creation class in SubscriptionRegistry and Subscription.Recovery.cs (LCC 2/10 = 0.2).

## 21. Unstable Dependency in TinyUa.Client.Subscriptions (TinyUa.Client)

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Client.Connection

**Classes:** TinyUa.Client.Subscriptions.UaConnection

**Emerged in:** b4ebba884e

**How:** Subscriptions has depended on Connection since the initial import (SubscriptionRouter holds a UaConnection, and SubscriptionManager uses it). The components got the reported names in the namespace rename b4ebba884e, so the smell is inferred to start there. Connection has many outgoing dependencies and is the less stable side, but the instability values could not be recomputed exactly.

**Timeline:**

- `83a3541d80`: SubscriptionRouter/SubscriptionManager depend on UaConnection (old namespaces).
- `b4ebba884e`: Namespaces renamed to TinyUa.Client.Subscriptions and TinyUa.Client.Connection.
- `0cd1d59c23`: PublishEngine and the reworked SubscriptionRouter rely on UaConnection for publish/request sending.

## 22. Feature Concentration in TinyUa.Client.Tests (TinyUa.Client.Tests)

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [AuditSubscriptionRegressionTests]' [ConcurrencyTests' LiveServerFactAttribute' OpcUaClientTests]' [ConnectionCancellationTests]' [DataChangeHandlerExTests]' [KeepAliveManagerTests]' [ReliabilityFixTests]' [ServerCompatibilityTests]' [StandardMappingTests]' [SubscriptionDispatchTests' RecoveryRouter]' [SubscriptionRecoveryTests' Router]' [VariantArrayCodecTests]. LCC (Lack of Component Cohesion) = 0'73

**Classes:** TinyUa.Client.Tests.AuditSubscriptionRegressionTests; TinyUa.Client.Tests.ConcurrencyTests; TinyUa.Client.Tests.ConnectionCancellationTests; TinyUa.Client.Tests.DataChangeHandlerExTests; TinyUa.Client.Tests.KeepAliveManagerTests; TinyUa.Client.Tests.LiveServerFactAttribute; TinyUa.Client.Tests.OpcUaClientTests; TinyUa.Client.Tests.ReliabilityFixTests; TinyUa.Client.Tests.ServerCompatibilityTests; TinyUa.Client.Tests.StandardMappingTests; TinyUa.Client.Tests.SubscriptionDispatchTests; TinyUa.Client.Tests.RecoveryRouter; TinyUa.Client.Tests.SubscriptionRecoveryTests; TinyUa.Client.Tests.Router; TinyUa.Client.Tests.VariantArrayCodecTests

**Emerged in:** 83a3541d80

**How:** The smell was already there in the initial import 83a3541d80. The test project started with two test classes, ConcurrencyTests and OpcUaClientTests (in OpcUaClientRobustnessTests.cs), which do not reference each other, so the component already held two separate groups of classes. Later commits kept adding standalone test classes, one per feature, which pushed the number of separate groups up to 11 out of 15 classes.

**Timeline:**

- `83a3541d80`: Initial import adds ConcurrencyTests and OpcUaClientTests, two test classes with no link between them (two separate groups).
- `8f1805976d`: Adds DataChangeHandlerExTests and VariantArrayCodecTests, each its own group.
- `cd899e2261`: Adds KeepAliveManagerTests for the new session keepalive feature.
- `a39864c833`: Adds ReliabilityFixTests and SubscriptionDispatchTests, two more separate groups.
- `0f3ce6451a`: Adds ConnectionCancellationTests.
- `605a4b2963`: Adds ServerCompatibilityTests.
- `e81fe8195b`: Adds AuditSubscriptionRegressionTests. Also adds LiveServerFactAttribute, which both ConcurrencyTests and OpcUaClientTests now use, so those two classes become one group.
- `02877cbc3f`: Adds SubscriptionRecoveryTests with its nested Router, and the nested RecoveryRouter in SubscriptionDispatchTests.
- `dd04f61e46`: Adds StandardMappingTests, one more separate group (LCC = 0.73).

## 23. Scattered Functionality in TinyUa.Client.Tests (TinyUa.Client.Tests)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Binary' TinyUa.Client

**Classes:** TinyUa.Core.Binary.NodeIdCodec; TinyUa.Core.Binary.BinaryEncoder; TinyUa.Client.BinaryDecoderExtensions; TinyUa.Core.Binary.BinaryDecoder

**Emerged in:** b4ebba884e

**How:** Commit b4ebba884e ('fix namespace') moved BinaryDecoderExtensions from namespace TinyUa.Core.Client to TinyUa.Client. Its NodeId type-id reading and diagnostic-info skipping on BinaryDecoder repeat the binary decoding job of TinyUa.Core.Binary (BinaryDecoder, BinaryEncoder, NodeIdCodec), so this concern is now split between TinyUa.Core.Binary and TinyUa.Client. Before that commit the extension class sat in TinyUa.Core.Client, not TinyUa.Client.

**Timeline:**

- `83a3541d80`: Initial import adds BinaryDecoder, BinaryEncoder and NodeIdCodec in TinyUa.Core.Binary. It also adds BinaryDecoderExtensions (in namespace TinyUa.Core.Client), which decodes NodeId encodings by hand with BinaryDecoder.
- `b4ebba884e`: Moves BinaryDecoderExtensions to namespace TinyUa.Client, so the decoding concern is now split between TinyUa.Core.Binary and TinyUa.Client.
- `605a4b2963`: BinaryDecoderExtensions takes on more decoding work: SkipDiagnosticInfos now uses ReadArrayLength and DiagnosticInfo.Decode, and CheckServiceFault decodes the diagnostics and string table.

## 24. Scattered Functionality in TinyUa.Client.Tests (TinyUa.Client.Tests)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Binary' TinyUa.Core.Types

**Classes:** TinyUa.Core.Binary.BinaryEncoder; TinyUa.Core.Types.DataValue; TinyUa.Core.Binary.BinaryDecoder; TinyUa.Core.Types.NodeId; TinyUa.Core.Binary.NodeIdCodec; TinyUa.Core.Binary.ExpandedNodeIdCodec; TinyUa.Core.Types.LocalizedText; TinyUa.Core.Binary.LocalizedTextCodec

**Emerged in:** 83a3541d80

**How:** The smell was already there in the initial import 83a3541d80. TinyUa.Core.Types got types that encode and decode themselves (LocalizedText.Encode/Decode, DataValue.Encode/Decode with BinaryEncoder/BinaryDecoder), while TinyUa.Core.Binary got codecs for the same types (NodeIdCodec, ExpandedNodeIdCodec, LocalizedTextCodec). So binary serialization of the OPC UA types is spread over both namespaces from the start.

**Timeline:**

- `83a3541d80`: Initial import adds BinaryEncoder, BinaryDecoder and Codecs.cs (NodeIdCodec, ExpandedNodeIdCodec, LocalizedTextCodec) in TinyUa.Core.Binary. It also adds NodeId, LocalizedText and DataValue in TinyUa.Core.Types, which have their own Encode/Decode methods built on BinaryEncoder/BinaryDecoder.
- `e81fe8195b`: Changes Codecs.cs, BinaryDecoder, BinaryEncoder, NodeId.cs and UaTypes.cs together, so both namespaces keep changing for the same concern.
- `1783536852`: 'fix decode' changes the codecs and the encode/decode code in UaTypes.cs and NodeId.cs together again.
- `dd04f61e46`: Extends BinaryDecoder/BinaryEncoder and the serialization code in NodeId.cs and UaTypes.cs in the same commit.

## 25. Scattered Functionality in TinyUa.Client.Tests (TinyUa.Client.Tests)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client.Subscriptions' TinyUa.Client.Connection

**Classes:** TinyUa.Client.Subscriptions.SubscriptionRegistry; TinyUa.Client.Connection.ReconnectEngine; TinyUa.Client.Subscriptions.Subscription

**Emerged in:** 1783536852

**How:** In commit 1783536852, ReconnectEngine (TinyUa.Client.Connection) dropped its own SubscriptionTemplate list. It now receives the SubscriptionRegistry from TinyUa.Client.Subscriptions and recovers subscriptions by calling Subscription.RebuildAsync and EnqueueRepublishAsync directly. That puts the subscription recovery concern in both the Connection and Subscriptions namespaces.

**Timeline:**

- `83a3541d80`: Initial import adds ReconnectEngine with its own subscription templates and republish/rebuild logic, plus Subscription in SubscriptionManager.cs.
- `0cd1d59c23`: 'refactoring all' adds SubscriptionRegistry in TinyUa.Client.Subscriptions to track active subscriptions. ReconnectEngine still keeps its own SubscriptionTemplate list.
- `e81fe8195b`: Splits Subscription lifecycle code into the new Subscription.Lifecycle.cs partial.
- `1783536852`: ReconnectEngine replaces SubscriptionTemplate with a SubscriptionRegistry dependency and drives the rebuild and republish of each Subscription. The smell emerges here.
- `02877cbc3f`: Adds the Subscription.Recovery.cs partial and extends SubscriptionRegistry and ReconnectEngine, adding more recovery code on both sides.
- `dd04f61e46`: Adds TransferSubscriptions handling (TransferAsync) to ReconnectEngine and extends Subscription.Recovery.cs, making the split worse.

## 26. Unstable Dependency in TinyUa.Core (TinyUa.Core)

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Core.Binary

**Classes:** TinyUa.Core.BinaryDecoder; TinyUa.Core.BinaryEncoder

**Emerged in:** 83a3541d80

**How:** The smell was already there in the initial import 83a3541d80. In that commit the root namespace TinyUa.Core got IDecodable/IEncodable, whose signatures use BinaryDecoder/BinaryEncoder from TinyUa.Core.Binary. Binary itself depends outward on Types (Codecs.cs), which makes it the less stable side. That edge and the participating classes have existed in every commit since. Caveat: I did not recompute Designite's instability values for each commit.

**Timeline:**

- `83a3541d80`: Initial import adds IDecodable.cs/IEncodable.cs in namespace TinyUa.Core, which reference BinaryDecoder/BinaryEncoder (TinyUa.Core.Binary). It also adds Binary/Codecs.cs, which uses TinyUa.Core.Types, so Binary has outgoing dependencies of its own.

## 27. Cyclic Dependency in TinyUa.Core.Binary (TinyUa.Core)

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Core.Binary' TinyUa.Core.Types

**Classes:** TinyUa.Core.Binary.NodeIdCodec; TinyUa.Core.Types.NodeId

**Emerged in:** 83a3541d80

**How:** The cycle was already there in the initial import 83a3541d80. In that commit Binary/Codecs.cs (NodeIdCodec, VariantCodec) uses Types classes such as NodeId, NodeIdType, Variant and UaException. In the other direction, Types classes (UaTypes.cs, ProtocolTypes.cs) take BinaryEncoder/BinaryDecoder parameters and call NodeIdCodec/VariantCodec, so the two namespaces depend on each other. The direct NodeId -> Binary edge between the listed classes came later, in 1783536852.

**Timeline:**

- `83a3541d80`: Initial import: NodeIdCodec/VariantCodec in TinyUa.Core.Binary encode and decode NodeId/Variant from TinyUa.Core.Types. ExtensionObject/DataValue and the protocol headers in Types depend on BinaryEncoder/Decoder, NodeIdCodec and VariantCodec. That closes the Binary <-> Types cycle.
- `1783536852`: NodeId gains EncodeByteString(BinaryEncoder), so NodeId itself now depends on TinyUa.Core.Binary. This adds a direct NodeId <-> NodeIdCodec edge to the cycle.

## 28. Unstable Dependency in TinyUa.Core.Security (TinyUa.Core)

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Core.Security.Policies

**Classes:** TinyUa.Core.Security.Aes128Sha256RsaOaepPolicy; TinyUa.Core.Security.Aes256Sha256RsaPssPolicy; TinyUa.Core.Security.Basic256Sha256Policy; TinyUa.Core.Security.SecurityPolicyBase

**Emerged in:** 83a3541d80

**How:** The smell was already there in the initial import 83a3541d80. In that commit SecurityPolicyFactory in TinyUa.Core.Security creates Basic256Sha256Policy, Aes128Sha256RsaOaepPolicy and Aes256Sha256RsaPssPolicy and types the result as SecurityPolicyBase. All four classes live in TinyUa.Core.Security.Policies, which also depends outward on Security, Cryptography and Logging. Caveat: I did not recompute Designite's instability values for each commit.

**Timeline:**

- `83a3541d80`: Initial import adds SecurityPolicyFactory (namespace Security, using Security.Policies), which instantiates the three concrete policies and SecurityPolicyBase from the Policies namespace.

## 29. Cyclic Dependency in TinyUa.Core.Security.Cryptography (TinyUa.Core)

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Core.Security.Cryptography' TinyUa.Core.Security' TinyUa.Core.Security.Policies

**Classes:** TinyUa.Core.Security.Cryptography.AesCryptography; TinyUa.Core.Security.SecurityPolicyFactory; TinyUa.Core.Security.UserIdentityToken; TinyUa.Core.Security.Policies.Aes128Sha256RsaOaepPolicy; TinyUa.Core.Security.Policies.SecurityPolicyBase

**Emerged in:** 83a3541d80

**How:** The cycle was already there in the initial import 83a3541d80. AesCryptography (Security.Cryptography) implements ICryptography and takes MessageSecurityMode, both declared in TinyUa.Core.Security (SecurityPolicy.cs). SecurityPolicyFactory and UserIdentityToken in Security use the Policies namespace. SecurityPolicyBase/Aes128Sha256RsaOaepPolicy in Policies extend SecurityPolicy and create AesCryptography, which closes the Cryptography -> Security -> Policies -> Cryptography cycle. I found no commit that removed it.

**Timeline:**

- `83a3541d80`: Initial import adds AesCryptography : ICryptography with a MessageSecurityMode parameter (Cryptography -> Security). It adds SecurityPolicyFactory, which instantiates the policies, and UserIdentityToken with a using for Policies (Security -> Policies). It also adds SecurityPolicyBase : SecurityPolicy, which creates new AesCryptography (Policies -> Security and Policies -> Cryptography).

## 30. Cyclic Dependency in TinyUa.Core.Security.Policies (TinyUa.Core)

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Core.Security.Policies' TinyUa.Core.Security

**Classes:** TinyUa.Core.Security.Policies.Aes128Sha256RsaOaepPolicy; TinyUa.Core.Security.Policies.SecurityPolicyBase; TinyUa.Core.Security.SecurityPolicyFactory; TinyUa.Core.Security.UserIdentityToken

**Emerged in:** 83a3541d80

**How:** The cycle was already there in the initial import 83a3541d80. SecurityPolicyFactory (Security) instantiates Aes128Sha256RsaOaepPolicy and the other policies, and UserIdentityToken then had a using for Security.Policies. Meanwhile SecurityPolicyBase and its subclasses in Policies extend SecurityPolicy and use ICryptography/MessageSecurityMode from Security, so the two namespaces depend on each other. I found no commit that removed it.

**Timeline:**

- `83a3541d80`: Initial import adds SecurityPolicyFactory, which creates the Policies classes, and UserIdentityToken with a using for Policies (Security -> Policies). It also adds SecurityPolicyBase : SecurityPolicy, which uses ICryptography and MessageSecurityMode (Policies -> Security).

## 31. Feature Concentration in TinyUa.Core.Types (TinyUa.Core)

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [NodeIdType' NodeId' ExpandedNodeId' ExtensionObject' UaException' Variant' Hello' ErrorMessage' StatusCode' DataValue' VariantType' QualifiedName' LocalizedText]' [MessageType' Header' ChunkType]' [Acknowledge]' [SequenceHeader]' [ISecurityHeader' SymmetricAlgorithmHeader' AsymmetricAlgorithmHeader]' [NodeClass]. LCC (Lack of Component Cohesion) = 0'27

**Classes:** TinyUa.Core.Types.NodeIdType; TinyUa.Core.Types.NodeId; TinyUa.Core.Types.ExpandedNodeId; TinyUa.Core.Types.MessageType; TinyUa.Core.Types.ChunkType; TinyUa.Core.Types.Header; TinyUa.Core.Types.Hello; TinyUa.Core.Types.Acknowledge; TinyUa.Core.Types.ErrorMessage; TinyUa.Core.Types.SequenceHeader; TinyUa.Core.Types.ISecurityHeader; TinyUa.Core.Types.SymmetricAlgorithmHeader; TinyUa.Core.Types.AsymmetricAlgorithmHeader; TinyUa.Core.Types.NodeClass; TinyUa.Core.Types.StatusCode; TinyUa.Core.Types.QualifiedName; TinyUa.Core.Types.LocalizedText; TinyUa.Core.Types.DataValue; TinyUa.Core.Types.ExtensionObject; TinyUa.Core.Types.UaException; TinyUa.Core.Types.VariantType; TinyUa.Core.Types.Variant

**Emerged in:** 83a3541d80

**How:** The smell was already there in the initial import 83a3541d80. That commit put unrelated groups of types into the single TinyUa.Core.Types namespace: core data types (NodeId, Variant, DataValue, StatusCode, ...), transport framing (MessageType, ChunkType, Header, Hello, Acknowledge, ErrorMessage), security/sequence headers, and an unused NodeClass enum. Several of these groups never reference each other, which gives the low cohesion.

**Timeline:**

- `83a3541d80`: Initial import adds NodeId.cs, ProtocolTypes.cs, UaTypes.cs and Variant.cs in TinyUa.Core.Types, containing every participating class except ISecurityHeader. Isolated classes such as NodeClass and SequenceHeader form independent sets.
- `0cd1d59c23`: 'refactoring all' adds the ISecurityHeader interface to ProtocolTypes.cs, implemented by SymmetricAlgorithmHeader and AsymmetricAlgorithmHeader. This creates another separate cluster in Types.

## 32. Unstable Dependency in TinyUa.Core.Types (TinyUa.Core)

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Core.Binary

**Classes:** TinyUa.Core.Types.BinaryEncoder; TinyUa.Core.Types.BinaryDecoder; TinyUa.Core.Types.VariantCodec; TinyUa.Core.Types.NodeIdCodec

**Emerged in:** 83a3541d80

**How:** The smell was already there in the initial import 83a3541d80. In that commit the Types classes (Header, Hello, QualifiedName, LocalizedText, DataValue, ExtensionObject, ...) take BinaryEncoder/BinaryDecoder parameters and call VariantCodec and NodeIdCodec from TinyUa.Core.Binary, a namespace with outgoing dependencies of its own (Codecs -> Types). Caveat: I did not recompute Designite's instability values for each commit.

**Timeline:**

- `83a3541d80`: Initial import: Types/UaTypes.cs and Types/ProtocolTypes.cs use BinaryEncoder, BinaryDecoder, VariantCodec and NodeIdCodec from TinyUa.Core.Binary.
- `1783536852`: NodeId adds EncodeByteString(BinaryEncoder), adding one more Types -> Binary dependency.

## 33. Scattered Functionality in OpcUa.Example (TinyUa.Example)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Client.Subscriptions

**Classes:** TinyUa.Client.ClientBuilder; TinyUa.Client.UaClient; TinyUa.Client.Subscriptions.Subscription

**Emerged in:** b4ebba884e

**How:** The smell is reported for the OpcUa.Example program. Its Program uses UaClient and its nested ClientBuilder (`UaClient.ConnectTo(url).With...().BuildAndRunAsync()`) from the TinyUa.Client namespace, and the Subscription returned by `client.SubscribeAsync<T>(...)` (then `sub.Dispose()`) from the TinyUa.Client.Subscriptions namespace. This usage dates back to the initial import 83a3541d80, but there the classes lived in the namespaces TinyUa.Core.Client and TinyUa.Core.Client.Subscriptions. The two components named in the smell only came into existence when commit b4ebba884e ("fix namespace") renamed them to TinyUa.Client and TinyUa.Client.Subscriptions, so the smell under these names is present from b4ebba884e onward.

**Timeline:**

- `83a3541d80`: Initial import. Added UaClient with the nested ClientBuilder (UaClient.cs, namespace TinyUa.Core.Client) and Subscription (in SubscriptionManager.cs, namespace TinyUa.Core.Client.Subscriptions). OpcUa.Example's Program already used ConnectTo/With*/BuildAndRunAsync and SubscribeAsync<T> followed by sub.Dispose(). So the same split existed, but under the old namespace names.
- `b4ebba884e`: "fix namespace" renamed TinyUa.Core.Client to TinyUa.Client and TinyUa.Core.Client.Subscriptions to TinyUa.Client.Subscriptions (UaClient.cs, SubscriptionManager.cs) and updated the Example's using to TinyUa.Client. This created the two components named in the smell, so the smell emerged in this form here.
- `0cd1d59c23`: "refactoring all" moved ClientBuilder out of UaClient.cs into its own file, ClientBuilder.cs (still a nested class of the partial UaClient). The Example kept using the builder and the Subscription.
- `a39864c833`: ClientBuilder gained WithSubscriptionDispatch(Action<SubscriptionDispatchOptions>) and a using of TinyUa.Client.Subscriptions. This added subscription settings to the client component and tied the two components more closely.
- `e81fe8195b`: Spread the Subscription class over partial files Subscription.Lifecycle.cs and Subscription.Recovery.cs, next to SubscriptionManager.cs.
- `02877cbc3f`: Subscription.Recovery started calling UaClient.IsConnectionError. Subscription now depends back on the client component, which deepened the overlap between the two components.

## 34. Cyclic Dependency in TinyUa.Explorer.ViewModels (TinyUa.Explorer)

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: TinyUa.Explorer.ViewModels' TinyUa.Explorer.Views

**Classes:** TinyUa.Explorer.ViewModels.AttributeRow; TinyUa.Explorer.ViewModels.MainViewModel; TinyUa.Explorer.ViewModels.SecuritySelectionViewModel; TinyUa.Explorer.Views.SecuritySelectionDialog

**Emerged in:** 83a3541d80

**How:** The cycle was already there in the initial import. MainViewModel (TinyUa.Explorer.ViewModels) imports TinyUa.Explorer.Views and calls the static SecuritySelectionDialog.Show(...). SecuritySelectionDialog (TinyUa.Explorer.Views) imports TinyUa.Explorer.ViewModels: it holds a SecuritySelectionViewModel, creates one inside Show, and returns its SecuritySelectionResult. So a view-model opens a view, and that view depends back on the view-models, which makes ViewModels <-> Views.

**Timeline:**

- `83a3541d80`: Initial import adds MainViewModel (with 'using TinyUa.Explorer.Views' and the SecuritySelectionDialog.Show call), SecuritySelectionViewModel, AttributeRow and SecuritySelectionDialog.xaml.cs (with 'using TinyUa.Explorer.ViewModels', the field _vm and new SecuritySelectionViewModel). The cycle exists from this commit.
- `0d0b06abee`: Adds CertificatePath and CertPrivateKeyPassword to SecuritySelectionViewModel and SecuritySelectionResult. The dialog now syncs CertPwdBox into _vm.CertPrivateKeyPassword, so the view depends on more members of the view-model.
- `b4ebba884e`: Namespace fix: the ViewModels files (AttributeRow, MainViewModel, SecuritySelectionViewModel) switch from TinyUa.Core.Client.* to TinyUa.Client.* usings. The ViewModels <-> Views cycle is unchanged.

## 35. Scattered Functionality in TinyUa.Explorer.ViewModels (TinyUa.Explorer)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Types

**Classes:** TinyUa.Client.UaClient; TinyUa.Core.Types.NodeId; TinyUa.Core.Types.StatusCode

**Emerged in:** b4ebba884e

**How:** The 'fix namespace' commit moved UaClient from namespace TinyUa.Core.Client to TinyUa.Client, which created the TinyUa.Client component. From then on, the ViewModels' combined use of UaClient (TinyUa.Client) with NodeId and StatusCode (TinyUa.Core.Types) shows up as this smell. Before the move, the same usage of UaClient, NodeId and StatusCode had existed since 83a3541d80, but UaClient was in TinyUa.Core.Client, so the component named in this smell did not exist yet.

**Timeline:**

- `83a3541d80`: Initial import adds UaClient (then in namespace TinyUa.Core.Client), NodeId (NodeId.cs) and StatusCode (UaTypes.cs). MainViewModel and TreeNodeViewModel use UaClient, NodeId and StatusCode together.
- `a8533f3994`: Adds GetStatusText to StatusCode and changes the read/write results in UaClient, adding to the status handling split between Client and Core.Types.
- `b4ebba884e`: Changes UaClient's namespace from TinyUa.Core.Client to TinyUa.Client and updates the Explorer view-models to 'using TinyUa.Client'. TinyUa.Client now appears as its own component next to TinyUa.Core.Types, and the smell emerges.
- `0cd1d59c23`: 'refactoring all' adds ClientBuilder.cs, a further partial part of UaClient (nested ClientBuilder), which grows UaClient.
- `e81fe8195b`: TreeNodeViewModel now calls results[0].StatusCode.Check() on browse results, adding a direct use of StatusCode beside UaClient.

## 36. Unstable Dependency in TinyUa.Explorer.Views (TinyUa.Explorer)

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): TinyUa.Explorer.ViewModels

**Classes:** TinyUa.Explorer.Views.SecuritySelectionViewModel

**Emerged in:** 83a3541d80

**How:** Already present in the initial import. Views (only SecuritySelectionDialog) has few outgoing dependencies: TinyUa.Explorer.Services and TinyUa.Explorer.ViewModels. ViewModels depends on many namespaces (the client namespaces, then under TinyUa.Core.Client, plus Core.Security, Core.Types, Explorer.Services and Explorer.Views), so it is less stable than Views. Views still depends on it through SecuritySelectionViewModel. The tool calls the class TinyUa.Explorer.Views.SecuritySelectionViewModel, but in the code it has always been declared in namespace TinyUa.Explorer.ViewModels.

**Timeline:**

- `83a3541d80`: Initial import: SecuritySelectionDialog (Views) depends on SecuritySelectionViewModel (ViewModels), and the ViewModels files import many other namespaces, which makes ViewModels the less stable side.
- `0d0b06abee`: Adds the certificate properties to SecuritySelectionViewModel, which the dialog now uses (CertPrivateKeyPassword). This strengthens the Views -> ViewModels dependency.
- `b4ebba884e`: The ViewModels files are rewired to the new TinyUa.Client.* namespaces (Client, Client.Services, Client.Subscriptions, Client.Discovery), so ViewModels keeps its many outgoing dependencies and stays less stable than Views.

## 37. Feature Concentration in TinyUa.Security.Tests (TinyUa.Security.Tests)

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [AuditCodecRegressionTests' ThrowingRequest]' [AuditLifecycleRegressionTests' OpcfSecureServerFixture' TestServer' OpnDecryptionTests' OpnDiagnosticTests' StringWriterTraceListener' SecureServerCollection' SecurityIntegrationTests' StandardSessionTests' CertValidationTests' HandshakeRetryTests' OpcfClientCrossCheckTests]' [AuditToolRegressionTests' WindowsFactAttribute]' [X509ExtensionCollectionExtensions]' [LargeByteStringTests]' [NegotiatedChunkTests]' [PolicyNameNormalizationTests]' [PooledTransportTests]' [TokenRenewalTests]' [UserTokenPolicyTests]. LCC (Lack of Component Cohesion) = 0'43

**Classes:** TinyUa.Security.Tests.AuditCodecRegressionTests; TinyUa.Security.Tests.ThrowingRequest; TinyUa.Security.Tests.AuditLifecycleRegressionTests; TinyUa.Security.Tests.AuditToolRegressionTests; TinyUa.Security.Tests.WindowsFactAttribute; TinyUa.Security.Tests.CertValidationTests; TinyUa.Security.Tests.X509ExtensionCollectionExtensions; TinyUa.Security.Tests.HandshakeRetryTests; TinyUa.Security.Tests.LargeByteStringTests; TinyUa.Security.Tests.NegotiatedChunkTests; TinyUa.Security.Tests.OpcfClientCrossCheckTests; TinyUa.Security.Tests.OpcfSecureServerFixture; TinyUa.Security.Tests.TestServer; TinyUa.Security.Tests.OpnDecryptionTests; TinyUa.Security.Tests.OpnDiagnosticTests; TinyUa.Security.Tests.StringWriterTraceListener; TinyUa.Security.Tests.PolicyNameNormalizationTests; TinyUa.Security.Tests.PooledTransportTests; TinyUa.Security.Tests.SecureServerCollection; TinyUa.Security.Tests.SecurityIntegrationTests; TinyUa.Security.Tests.StandardSessionTests; TinyUa.Security.Tests.TokenRenewalTests; TinyUa.Security.Tests.UserTokenPolicyTests

**Emerged in:** 83a3541d80

**How:** The component already had two independent class groups in the initial import. One was the fixture-centred group: OpcfSecureServerFixture/TestServer, SecureServerCollection and the five test classes that take the fixture, plus StringWriterTraceListener. The other was the extension class X509ExtensionCollectionExtensions. CertValidationTests calls FindExtension only as an extension method, and that call is still there at the analyzed version while the class is still reported as its own group, so it was a separate group from the start (2 groups / 10 classes). I could not confirm Designite's LCC threshold, so this assumes two groups are enough to trigger the smell. Later commits made it worse by adding standalone test classes that don't share the fixture.

**Timeline:**

- `83a3541d80`: Initial import: the fixture-centred set (OpcfSecureServerFixture, TestServer, SecureServerCollection, CertValidationTests, OpcfClientCrossCheckTests, OpnDecryptionTests, OpnDiagnosticTests+StringWriterTraceListener, SecurityIntegrationTests) plus the unconnected X509ExtensionCollectionExtensions in CertValidationTests.cs
- `8f1805976d`: Added PolicyNameNormalizationTests, which only calls SecurityPolicyFactory (a new isolated set)
- `a39864c833`: Added PooledTransportTests, a standalone transport test with no fixture (new isolated set)
- `605a4b2963`: Added NegotiatedChunkTests and UserTokenPolicyTests, both without the fixture (two more isolated sets)
- `e81fe8195b`: Added AuditCodecRegressionTests+ThrowingRequest and AuditToolRegressionTests+WindowsFactAttribute as two separate sets, and AuditLifecycleRegressionTests, which joins the fixture set
- `e237b70e09`: Added TokenRenewalTests (another isolated set)
- `dd04f61e46`: Added LargeByteStringTests (isolated set) plus HandshakeRetryTests and StandardSessionTests. Result: 10 sets over 23 classes (LCC 0.43)

## 38. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client.Services' TinyUa.Core.Binary

**Classes:** TinyUa.Client.Services.ReadResponse; TinyUa.Core.Binary.BinaryDecoder; TinyUa.Client.Services.WriteRequest; TinyUa.Core.Binary.BinaryEncoder; TinyUa.Client.Services.MonitoringParameters; TinyUa.Client.Services.PublishResult

**Emerged in:** e81fe8195b

**How:** Added AuditCodecRegressionTests, the first Security.Tests class that uses a TinyUa.Client.Services message type (PublishResult.Decode) together with TinyUa.Core.Binary's BinaryDecoder/BinaryEncoder. Encoding/decoding thus shows up as one concern split between Client.Services and Core.Binary. NegotiatedChunkTests has encoded a GetEndpointsRequest with a BinaryEncoder since 605a4b2963, but GetEndpointsRequest is not a participant even at the analyzed version, so I did not count that usage. Later commits added more Services messages tested through the codec.

**Timeline:**

- `e81fe8195b`: AuditCodecRegressionTests created; MalformedCountsAreRejectedBeforeLargeAllocation decodes PublishResult from a BinaryDecoder fed by a BinaryEncoder
- `1783536852`: Added tests that encode WriteRequest (ParallelWritesOfSharedDataValueAreByteIdentical) and MonitoringParameters with BinaryEncoder
- `02877cbc3f`: Added ReadResponseRespectsDiagnosticBits..., which decodes ReadResponse with BinaryDecoder, completing the participant set
- `dd04f61e46`: New LargeByteStringTests also encodes a WriteRequest with BinaryEncoder/BinaryDecoder

## 39. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Types' TinyUa.Core.Binary

**Classes:** TinyUa.Core.Types.NodeId; TinyUa.Core.Binary.NodeIdCodec; TinyUa.Core.Binary.BinaryEncoder; TinyUa.Core.Binary.ExpandedNodeIdCodec; TinyUa.Core.Types.ExtensionObject; TinyUa.Core.Binary.BinaryDecoder; TinyUa.Core.Types.DataValue; TinyUa.Core.Binary.VariantCodec

**Emerged in:** e81fe8195b

**How:** Added AuditCodecRegressionTests, which round-trips TinyUa.Core.Types values (DataValue, NodeId, Variant) through TinyUa.Core.Binary codecs (VariantCodec, BinaryEncoder, BinaryDecoder). This exposes the Types and Binary components as two halves of one serialization concern. Later commits added NodeIdCodec, ExtensionObject and ExpandedNodeIdCodec to the mix.

**Timeline:**

- `e81fe8195b`: AuditCodecRegressionTests created: DataValue.Encode/Decode with BinaryEncoder/BinaryDecoder, VariantCodec round-trips, NodeId parsing
- `1783536852`: Added NodeIdCodec.Encode/Decode of NodeId and ExtensionObject.Encode/Decode tests on BinaryEncoder/BinaryDecoder
- `02877cbc3f`: Added ExpandedNodeIdWithUriZerosOnlyWireIndex, which uses ExpandedNodeIdCodec.Decode next to NodeIdCodec and NodeId
- `dd04f61e46`: StandardSessionTests also decodes ExtensionObject through BinaryEncoder/BinaryDecoder

## 40. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Core.Types

**Classes:** TinyUa.Client.ClientBuilder; TinyUa.Client.UaClient; TinyUa.Core.Types.StatusCode; TinyUa.Core.Types.NodeId

**Emerged in:** b4ebba884e

**How:** The 'fix namespace' commit moved UaClient from namespace TinyUa.Core.Client to TinyUa.Client. SecurityIntegrationTests (and OpnDiagnosticTests) were already driving UaClient with TinyUa.Core.Types values (new NodeId(85), new NodeId(2258), the result's StatusCode). From this commit on, that co-use spans the TinyUa.Client and TinyUa.Core.Types components. ClientBuilder, a class nested in the partial UaClient, came later.

**Timeline:**

- `83a3541d80`: SecurityIntegrationTests calls UaClient.BrowseAsync/ReadAsync with TinyUa.Core.Types NodeId and checks StatusCode, but UaClient still sits in TinyUa.Core.Client
- `b4ebba884e`: UaClient's namespace renamed to TinyUa.Client (Security.Tests usings updated), so the Client + Core.Types co-use appears
- `0cd1d59c23`: Added ClientBuilder.cs, which holds ClientBuilder nested inside the partial UaClient
- `e81fe8195b`: AuditLifecycleRegressionTests adds many UaClient tests using NodeId and StatusCode
- `dd04f61e46`: HandshakeRetryTests and StandardSessionTests add more UaClient + NodeId/StatusCode usage

## 41. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Testing

**Classes:** TinyUa.Client.UaClient; TinyUa.Testing.UaFaultProxy

**Emerged in:** e81fe8195b

**How:** The csproj started compiling TinyUa.Client.Tests/Testing/UaFaultProxy.cs (namespace TinyUa.Testing) into Security.Tests. In the same commit, the new AuditLifecycleRegressionTests wraps every UaClient in a UaFaultProxy, so the TinyUa.Client and TinyUa.Testing components are used together for the same connection-fault concern.

**Timeline:**

- `e81fe8195b`: TinyUa.Security.Tests.csproj links UaFaultProxy.cs; AuditLifecycleRegressionTests creates UaClient(proxy.Url, ...) over UaFaultProxy in several tests; UaFaultProxy extended
- `1783536852`: UaFaultProxy changed and more AuditLifecycleRegressionTests UaClient-over-proxy tests added
- `02877cbc3f`: More UaClient + UaFaultProxy lifecycle tests added to AuditLifecycleRegressionTests
- `dd04f61e46`: New HandshakeRetryTests also run UaClient through UaFaultProxy

## 42. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client' TinyUa.Client.Subscriptions

**Classes:** TinyUa.Client.UaClient; TinyUa.Client.Subscriptions.Subscription

**Emerged in:** e81fe8195b

**How:** Added AuditLifecycleRegressionTests, the first Security.Tests code that uses TinyUa.Client.Subscriptions.Subscription together with UaClient: it subscribes through UaClient, then works on the returned Subscription (StopPublishing, MonitoredItems, Dispose) and names Subscription in a ReconnectEngine callback. Subscription handling is therefore realized across Client and Client.Subscriptions.

**Timeline:**

- `e81fe8195b`: AuditLifecycleRegressionTests added (RebuildPreservesPublicHandles..., SecureReactivation...) using UaClient.SubscribeAsync and Subscription; Subscription.Lifecycle.cs added to Client.Subscriptions
- `1783536852`: More subscription-lifecycle tests (e.g. DeleteWithLostResult..., CancelledDelete...) combining UaClient and Subscription
- `02877cbc3f`: Subscription.Recovery.cs added and further UaClient/Subscription recovery tests in AuditLifecycleRegressionTests

## 43. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Transport' TinyUa.Core.Types' TinyUa.Core.Binary

**Classes:** TinyUa.Transport.MessageChunk; TinyUa.Core.Types.Header; TinyUa.Core.Binary.BinaryDecoder; TinyUa.Transport.SecureConnection; TinyUa.Core.Types.Acknowledge; TinyUa.Core.Binary.BinaryEncoder

**Emerged in:** 605a4b2963

**How:** Added NegotiatedChunkTests. Its Ack_UsesPeerReceiveLimitRatherThanPeerSendLimit test encodes a TinyUa.Core.Types Acknowledge with a TinyUa.Core.Binary BinaryEncoder and feeds it, together with a new Header, into TinyUa.Transport's SecureConnection.ReceiveFromHeaderAndBody. Message framing thus spans Transport, Core.Types and Core.Binary. Later commits added BinaryDecoder and MessageChunk to the same usage.

**Timeline:**

- `605a4b2963`: NegotiatedChunkTests created: SecureConnection + Header + Acknowledge + BinaryEncoder in one test
- `e81fe8195b`: NegotiatedChunkTests adds tests decoding Header from a BinaryDecoder over SecureConnection wire output and calling ApplyAcknowledge
- `1783536852`: More SecureConnection/Header.Decode/BinaryDecoder tests (legacy sequence rollover)
- `02877cbc3f`: PooledTransportTests adds a multi-chunk test combining SecureConnection, Acknowledge, MessageChunk leases, BinaryDecoder and Header.Decode
- `dd04f61e46`: New LargeByteStringTests uses SecureConnection, MessageChunk, Header, Acknowledge, BinaryEncoder and BinaryDecoder together; NegotiatedChunkTests extended

## 44. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client.Connection' TinyUa.Core.Types' TinyUa.Core.Binary

**Classes:** TinyUa.Client.Connection.UaSocketClient; TinyUa.Core.Types.Header; TinyUa.Core.Types.Acknowledge; TinyUa.Core.Binary.BinaryEncoder; TinyUa.Core.Types.ErrorMessage

**Emerged in:** 605a4b2963

**How:** Added NegotiatedChunkTests. Its Hello_SmallerServerReceiveBuffer test drives TinyUa.Client.Connection's UaSocketClient handshake by hand-encoding a TinyUa.Core.Types Acknowledge with a TinyUa.Core.Binary BinaryEncoder. This was the first time the Client.Connection, Core.Types and Core.Binary components were used together, since no earlier Security.Tests class used UaSocketClient. ErrorMessage and Header joined later.

**Timeline:**

- `605a4b2963`: NegotiatedChunkTests created: UaSocketClient + Acknowledge encoded with BinaryEncoder
- `e81fe8195b`: More UaSocketClient tests that build ACK frames with BinaryEncoder/Acknowledge
- `1783536852`: AbortCompletesOnlyMatchingRequest... encodes an ErrorMessage with BinaryEncoder for a UaSocketClient abort; CompleteHelloAsync helper factored out
- `dd04f61e46`: UnsupportedAckProtocolVersionStopsBeforeOpeningChannel encodes a Header and an Acknowledge with BinaryEncoder for UaSocketClient

## 45. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Transport' TinyUa.Core.Types

**Classes:** TinyUa.Transport.SecureConnection; TinyUa.Core.Types.Header

**Emerged in:** 605a4b2963

**How:** Added NegotiatedChunkTests, the first Security.Tests code that hands a TinyUa.Core.Types Header straight to TinyUa.Transport's SecureConnection (connection.ReceiveFromHeaderAndBody(new Header{...}, ...)). Before this commit no Security.Tests class referenced SecureConnection or Header, so the chunk-header concern now appears split between Transport and Core.Types.

**Timeline:**

- `605a4b2963`: NegotiatedChunkTests.Ack_UsesPeerReceiveLimitRatherThanPeerSendLimit passes a Header to SecureConnection.ReceiveFromHeaderAndBody
- `e81fe8195b`: ConfiguredReceiveMessageLimitRejectsOversizedBody decodes a Header and feeds it to SecureConnection
- `e237b70e09`: New TokenRenewalTests routes Header.Decode output into SecureConnection.ReceiveFromHeaderAndBody
- `02877cbc3f`: PooledTransportTests adds the same SecureConnection/Header pattern
- `dd04f61e46`: LargeByteStringTests and new NegotiatedChunkTests cases repeat the pattern

## 46. Scattered Functionality in TinyUa.Security.Tests (TinyUa.Security.Tests)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Client.Connection' TinyUa.Client.Subscriptions' TinyUa.Core.Types

**Classes:** TinyUa.Client.Connection.ConnectionOrchestrator; TinyUa.Client.Subscriptions.SubscriptionManager; TinyUa.Client.Subscriptions.SubscriptionRegistry; TinyUa.Core.Types.NodeId; TinyUa.Client.Connection.UaConnection; TinyUa.Client.Connection.ReconnectEngine; TinyUa.Client.Subscriptions.Subscription; TinyUa.Client.Subscriptions.SubscriptionRouter

**Emerged in:** e81fe8195b

**How:** Added AuditLifecycleRegressionTests. Its SecureReactivationUsesLatestNonceAndOriginalIdentity test wires TinyUa.Client.Connection classes (UaConnection, ConnectionOrchestrator, ReconnectEngine) to a TinyUa.Client.Subscriptions Subscription callback and reads TinyUa.Core.Types NodeIds. Before this commit no Security.Tests code used Client.Subscriptions, so reconnect/subscription recovery now appears split across three components. The other Subscriptions classes came later through StandardSessionTests.

**Timeline:**

- `e81fe8195b`: AuditLifecycleRegressionTests created: UaConnection + ConnectionOrchestrator + ReconnectEngine.ReconnectAsync(..., Subscription callback) + NodeId
- `02877cbc3f`: Subscription.Recovery.cs and SubscriptionRegistry/SubscriptionManager reworked; more reconnect/subscription tests in AuditLifecycleRegressionTests
- `dd04f61e46`: New StandardSessionTests combines UaConnection, ConnectionOrchestrator, ReconnectEngine with SubscriptionRegistry, SubscriptionRouter and SubscriptionManager.CreateSubscriptionAsync

## 47. Scattered Functionality in TinyUa.Transport (TinyUa.Transport)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: TinyUa.Core.Types' TinyUa.Core.Binary

**Classes:** TinyUa.Core.Types.Header; TinyUa.Core.Binary.BinaryDecoder; TinyUa.Core.Binary.BinaryEncoder; TinyUa.Core.Types.ISecurityHeader

**Emerged in:** 0cd1d59c23

**How:** In the "refactoring all" commit, the new public interface ISecurityHeader (its only member is Encode(BinaryEncoder)) was added to TinyUa.Core.Types/ProtocolTypes.cs, and Symmetric/AsymmetricAlgorithmHeader were made to implement it. MessageChunk in TinyUa.Transport was switched to use it. This put a second Types class that encodes itself with BinaryEncoder next to Header, so the wire-encoding concern is now split across TinyUa.Core.Types (Header, ISecurityHeader) and TinyUa.Core.Binary (BinaryEncoder, BinaryDecoder), both used by Transport. ISecurityHeader does not exist in the parent commit.

**Timeline:**

- `83a3541d80`: Initial import added TinyUa.Core.Binary's BinaryEncoder and BinaryDecoder, and added Header to TinyUa.Core.Types/ProtocolTypes.cs with its own Encode(BinaryEncoder) and static Decode(BinaryDecoder) methods. From this point, message-header encoding was split between the Types and Binary namespaces.
- `0cd1d59c23`: Added the ISecurityHeader interface (Encode(BinaryEncoder)) to ProtocolTypes.cs and made SymmetricAlgorithmHeader and AsymmetricAlgorithmHeader implement it. Transport's MessageChunk now uses ISecurityHeader, Header.Decode and BinaryDecoder/BinaryEncoderPool. This is the commit where the smell, with all its participating classes, emerged.
