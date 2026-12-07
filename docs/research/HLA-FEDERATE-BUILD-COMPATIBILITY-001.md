# HLA Federate Build and Restore Compatibility

**Date:** 2026-12-07  
**Status:** Research analysis; executable compatibility tests not performed.

## Executive finding

HLA federation restore does not establish binary or semantic compatibility between arbitrary builds. The 1516.1 save/restore model permits a different set of joined federate instances at restore, but requires the same number of federates of each federate type. Federate type is an assertion that a replacement instance can restore the saved state of another instance of that type; it is not a compiler-generated ABI fingerprint or a cryptographic proof.

Consequently, changing a federate build while retaining its HLA federate-type string does not make it safe to restore the old state.

## Compatibility layers

| Layer | Required questions | Evidence to capture |
|---|---|---|
| HLA API | Same HLA edition/API and compatible headers/libraries? | HLA edition, API binding, RTI library, ABI |
| RTI implementation | Is the save created/restored by compatible RTI versions? | Vendor, product, exact build, configuration, checkpoint format version |
| Federate binary | Can this executable parse/restore its saved payload? | Binary digest, build ID, compiler, ABI, architecture |
| Application schema | Are serialized fields, types, units and invariants compatible? | State schema/version, migration identifier, schema digest |
| Model/FOM | Are object/interaction semantics and FOM modules compatible? | FOM module digests, module order, model revision |
| Runtime environment | Are OS, libraries, solver, plugins and dependencies compatible? | OS/kernel/architecture, runtime and dependency lock |
| External state | Are files, databases, devices, sockets, services and credentials recoverable? | Resource identifiers, versions, capture/replay policy |
| Scientific semantics | Does the new build produce equivalent future behavior? | Model semantics version, RNG state, solver policy, validation test |

## What HLA requires and what it does not

The standard's federate-type rule is a roster-level matching constraint: the number of participants of each type must match, and a replacement of that type is asserted to be able to restore the prior participant's saved information. This enables replacement instances; it does not imply arbitrary build interchangeability.

The standard does not define:
- A portable application-state serialization format.
- A semantic-versioning scheme for federate save payloads.
- A standard migration API between federate build versions.
- A compiler/ABI compatibility fingerprint.
- A rule that a modified model or FOM is behaviorally equivalent after restore.
- A guarantee that an RTI's own persisted state is portable across RTI vendors.

The 1516.1-2025 text explicitly says an RTI implementation is not required to restore a save made by another RTI implementation.

## Build-change cases

| Change | Default safe assumption | Required validation |
|---|---|---|
| Same binary, same RTI build/platform | Candidate compatible, not automatically proven | Restore test and continuation comparison |
| Rebuilt binary, same source commit | Not guaranteed: compiler, flags, libraries or build environment may differ | Binary and dependency comparison; restore test |
| New source commit, same federate type | Incompatible until proven | Schema migration plus semantic regression tests |
| Changed state schema | Incompatible unless explicit migration exists | Versioned migration, invariant checks, rollback on failure |
| Changed FOM modules | Do not assume safe | Compare module digests and validate object/interaction interpretation |
| Changed RTI vendor | No standard portability guarantee | RTI-specific conversion/recovery; likely no direct restore |
| Changed OS/architecture | No general portability guarantee | Product-specific evidence and restore tests |
| Changed FMU version within federate | FMI serialized state is not generally portable across FMU versions | FMU-specific documented compatibility and restore test |

## Recommended compatibility identity

For each participant checkpoint, record at least:

- `federateType`, HLA edition and API binding.
- RTI vendor, product, version/build, configuration and state-format identifier if available.
- Federate executable digest, source revision, build ID, compiler and flags.
- State payload schema URI/version/digest.
- FOM module names, versions and content digests.
- OS, architecture, endianness, runtime and dependency manifest.
- FMI FMU identifier, modelDescription digest, FMI version, interface type and state capability flags where applicable.
- Logical-time implementation and resolution.
- Solver/integrator and RNG algorithm/state version.
- External input and side-effect capture policy.
- Restore test result, test environment and post-restore validation digest.

This is a proposed metadata contract, not an HLA standard field set.

## Restore protocol recommendation

1. Resolve the checkpoint manifest and verify all content digests.
2. Compare the requested runtime/build environment with the checkpoint compatibility declaration.
3. Classify each mismatch: exact match, documented compatible, migration available, unsupported, or unknown.
4. Reject unknown/incompatible cases by default; do not silently attempt risky restore.
5. Restore RTI/federation state and each federate's local state using product-specific procedures.
6. Verify logical time, roster/type counts, FOM identity, scheduler queues, message state, FMU state, RNG streams and external inputs.
7. Execute a deterministic continuation probe or domain-specific validation.
8. Only declare restore successful after every participant and the federation coordinator report success.

## Consequences for SOMNIA

The likely useful abstraction is a compatibility declaration plus conformance evidence, not a universal checkpoint binary. A checkpoint is not "portable" in the abstract; it is portable across a declared set of participant builds, RTIs, platforms and dependencies under tested conditions.

## Sources
- IEEE 1516.1-2025: https://standards.ieee.org/ieee/1516.1/6688/
- MAK RTI capabilities: https://www.mak.com/mak-one/tools/mak-rti/capabilities
- FMI 3.0.2: https://fmi-standard.org/docs/3.0.2/
- Portico API status: https://timpokorny.github.io/public/documentation/developer/apistatus/ieee1516e/java.html
- DMTCP checkpoint/restart: https://dmtcp.github.io/quick-start.html

## Review status
Requirements analysis specified. No compatibility tests, schema migration implementation or proofs have been performed.
