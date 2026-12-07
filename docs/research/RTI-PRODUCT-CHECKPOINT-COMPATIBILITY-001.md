# HLA RTI Product Checkpoint and Restore Compatibility Audit

**Date:** 2026-12-07  
**Status:** Public-documentation audit; product-version and hands-on validation remain incomplete.

## Executive result

HLA standard services are not synonymous with implemented RTI support. Public evidence shows materially different implementation status.

| RTI/product | HLA/API evidence reviewed | Save/restore evidence | Assessment |
|---|---|---|---|
| MAK RTI 5.0.1 | Vendor lists HLA 1.3, IEEE 1516, HLA Evolved (1516-2010), HLA 4 (1516-2025); claims full support for all services; detailed public capability page describes broad service coverage | Public feature page does not separately expose a save/restore service matrix or persisted-state compatibility contract. Vendor's general "full services" claim is suggestive, not enough to certify checkpoint behavior or cross-version restore | **Likely capability, specific persistence/restore behavior unverified**. Obtain 5.0.1 user/reference manual and run tests |
| Pitch pRTI | Named as an HLA Evolved RTI tested for MAK ONE application interoperability; NASA TrickHLA release notes configure Pitch pRTI environments and HLA 4 support | No primary pRTI save/restore feature table located in this pass | **Unknown**; do not infer from API/wire interoperability |
| Portico | Public API status table lists IEEE 1516-2010 Java/C++ interfaces; detailed Java RTI Ambassador page explicitly marks Request Federation Save, Federate Save Begun/Complete/Not Complete, Abort Save, Request Federation Restore and Federate Restore Complete/Not Complete as Not Supported. Some restore/save callbacks are marked supported, but this does not implement the initiating protocol | Save/restore is **not available as a complete usable federation service in the reviewed Java 1516e interface**. The mixed callback/API status must be handled carefully; exact C++ table and current source branch should be rechecked before generalizing to every Portico build | **Negative direct evidence for the reviewed interface** |
| OpenRTI | Public project README feature matrix | Explicitly says Federation Management Save/Restore is not available | **Not supported in documented implementation** |
| CERTI | Public paper and source/project material identify CERTI as an RTI implementation and describe federation-level services generally | No current version-specific save/restore API support matrix verified in this pass | **Unknown pending source/API audit** |
| NASA TrickHLA | HLA integration framework, not an RTI | Release v3.2.2 adds checkpoint/save-restore virtual hooks to ExecutionControlBase and refactors HLA save/restore into SaveRestoreServices; newer releases support HLA 4 | **Strong evidence of application/federate-level checkpoint integration**, not proof that every RTI has identical checkpoint storage/restore portability |

## Product-specific evidence

### MAK RTI
MAK's current product page identifies MAK RTI 5.0.1 (released 8 December 2025) and lists HLA 1.3, IEEE 1516 with SISO DLC API, HLA Evolved and HLA 4 support. Its capability page says the product implements all HLA interface services, but its detailed feature discussion does not provide an explicit save/restore compatibility matrix. The same page distinguishes API/wire interoperability from implementation internals and discusses RTI-specific behavior. Therefore the correct status is **not yet verified**, not "portable checkpointing supported."

MAK states HLA Evolved and HLA 4 federates can interoperate for most services, while some service semantic changes prevent universal compatibility. This is live federation interoperability, not saved-state interchangeability.

### Portico
The Portico API status page links interface-specific support matrices. For IEEE 1516-2010 Java, its RTI Ambassador table marks the core request/save/restore calls unsupported:
- requestFederationSave (immediate and timed)
- federateSaveBegun
- federateSaveComplete / federateSaveNotComplete
- abortFederationSave / queryFederationSaveStatus
- requestFederationRestore
- federateRestoreComplete / federateRestoreNotComplete
- abortFederationRestore / queryFederationRestoreStatus

The Federate Ambassador table separately lists some save/restore callbacks as supported. Callback support alone does not provide a working RTI-managed save/restore service. This is a useful example of why interface symbol presence or partial API support must not be mistaken for an end-to-end capability.

### OpenRTI
The public README explicitly marks Save/Restore unavailable in Federation Management. This is a clear documented negative.

### NASA TrickHLA
TrickHLA v3.2.2 added generic checkpoint hooks (setup_checkpoint, perform_checkpoint, post_checkpoint, setup_restore, perform_restore, post_restore) to ExecutionControlBase and refactored HLA save/restore into SaveRestoreServices. v3.2.0 added IEEE 1516-2025 support. This shows a practical integration architecture in which application simulation checkpointing is coordinated with HLA services. It is an integration framework, not a standardized checkpoint file format.

## Critical compatibility distinctions

1. **API compatibility:** can a federate binary/source call the RTI API?
2. **Wire interoperability:** can different RTIs/federates exchange HLA messages?
3. **Federation save service availability:** does this RTI implement the save/restore service protocol end to end?
4. **RTI checkpoint compatibility:** can a saved RTI/LRC state be loaded by another version/vendor/platform?
5. **Federate state compatibility:** can a new executable restore the application state written by the old executable?
6. **Semantic compatibility:** does the restored executable preserve the model meaning, FOM interpretation, event ordering and external dependencies?

Passing 1 or 2 says nothing conclusive about 3–6.

## Consequences for SOMNIA

A runtime-neutral capability record cannot simply say `HLA=true`. It needs a per-RTI, per-version, per-interface, per-platform capability declaration, supported-service evidence and explicit unknown/unsupported states. It must distinguish RTI-managed state from federate-managed state.

A test matrix should include: immediate and time-stamped save; save failure; restore with same executable; restore with rebuilt executable; changed federate count/type; same RTI different version; different RTI; same/different OS and architecture; missing external resources; and partial participant failure.

## Limitations and next evidence

- No licensed MAK 5.0.1 reference manual was available for clause-by-clause review.
- No pRTI release-specific save/restore documentation was obtained.
- CERTI support remains unknown.
- Portico Java API matrix is direct evidence for that interface only; do not extrapolate without checking C++ and release source.
- No RTI product was installed or tested.
- Public documentation may lag releases; record exact product build and manual revision in any future conformance result.

## Sources
- MAK RTI specifications/releases: https://www.mak.com/?catid=30&id=56%3Amak-rti-specs&view=article
- MAK RTI capabilities: https://www.mak.com/mak-one/tools/mak-rti/capabilities
- Portico API status: https://timpokorny.github.io/public/documentation/developer/apistatus/index.html
- Portico IEEE 1516-2010 Java service matrix: https://timpokorny.github.io/public/documentation/developer/apistatus/ieee1516e/java.html
- OpenRTI README: https://github.com/onox/OpenRTI
- NASA TrickHLA releases: https://github.com/nasa/TrickHLA/releases
- IEEE 1516.1-2025 catalogue: https://standards.ieee.org/ieee/1516.1/6688/

## Review status
Public-documentation audit completed for MAK, Portico, OpenRTI and TrickHLA; Pitch pRTI and CERTI remain open. No implementation tests were run.
