# Content Addressing, Merkle DAGs and Reproducible Builds

**Date:** 2026-12-07 | **Status:** Initial technical review.

## Content addressing
A content-addressed object is identified by a digest of its bytes or canonical representation. A changed payload should produce a different digest, assuming collision resistance. This establishes identity/integrity under an algorithm; it does not establish authorship, trustworthiness, semantic equivalence, availability or deterministic execution.

Hashing JSON requires canonicalization: key order, number encoding, Unicode normalization, whitespace, file path semantics and referenced resources must be specified.

Recommended SOMNIA manifest: schema/version, canonical encoding, digest algorithm identifier, sorted dependency list with media types and digests, model semantics, and explicit rules for path normalization. Separate content digest from signature/attestation and human-readable release version.

## Merkle DAGs
A Merkle DAG node ID is computed from its content and child identifiers. Nodes are immutable under content-addressed identity; changing a child changes ancestor identifiers. DAGs allow shared dependencies and branches that can re-converge. This supports deduplication and integrity verification but not semantic validity or content availability.

Potential SOMNIA DAG: model -> dependencies; run -> model/config/input/runtime; snapshot -> run/state/event cursor; branch -> parent snapshot/intervention; result -> run; experiment -> run/result/analysis nodes.

## Git
Git's content-addressed object database and commit DAG are established version-control prior art. Reuse Git for source/model package revision where appropriate. Git commits track source changes, not full simulation execution lineage, so a simulation provenance mapping may still be useful.

## IPFS/IPLD
IPFS CIDs are content-derived and self-describing through multihash, multicodec and optionally multibase. Merkle DAG nodes reference child CIDs. IPFS does not guarantee content availability; pinning and replication policies are separate.

## Nix and Bazel
Nix derivations describe build steps with declared inputs and outputs; the Nix store uses content addressing and sandboxed builds. Bazel actions declare inputs, outputs, command and environment, enabling action graph caching and remote artifact reuse. Both offer useful analogies for a simulation run action.

Hermeticity is not sufficient by itself: timestamps, randomness, locale, timezone, file ordering, host paths, environment leakage and nondeterministic tools can still cause non-reproducible outputs. Reproducible Builds documents and SOURCE_DATE_EPOCH address known sources of variance.

## Distinguish three reproducibilities
- Reproducible build: declared build inputs/toolchain/environment produce bit-identical binary output.
- Reproducible simulation: declared model/runtime/initial state/input/scheduler/randomness produce outputs under a declared equivalence profile.
- Reproducible experiment: model, data, protocol, analysis, metrics and provenance can be reconstructed sufficiently to evaluate the scientific claim.

A reproducible build may support reproducible simulation but does not guarantee it.

## SOMNIA recommendations
Reuse Git, OCI/container digests, Nix or equivalent environment lockfiles, RO-Crate and PROV/WRROC. Define simulation-specific run contracts only for missing semantics. Start with SHA-256 and algorithm agility; do not invent a content-addressed storage system.

## Sources
- IPFS Merkle DAG: https://docs.ipfs.tech/concepts/merkle-dag/
- IPFS CIDs: https://docs.ipfs.tech/concepts/content-addressing/
- Nix derivations: https://nix.dev/manual/nix/2.36/store/derivation
- Nix building: https://nix.dev/manual/nix/2.36/store/building
- Bazel hermeticity: https://docs.bazel.build/versions/main/hermeticity.html
- Bazel remote cache: https://bazel.build/remote/caching
- Reproducible Builds: https://reproducible-builds.org/docs/
- SOURCE_DATE_EPOCH: https://reproducible-builds.org/specs/source-date-epoch/
- Git objects: https://git-scm.com/book/en/v2/Git-Internals-Git-Objects

**Limits:** official docs inspected at overview level; no cryptographic audit, canonical encoding spec, or independent rebuild experiment performed.
